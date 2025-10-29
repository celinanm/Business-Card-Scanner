#!/usr/bin/env python3
import re
import sys
from pathlib import Path
from PIL import Image
import pytesseract
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime

# Configure Tesseract path for Windows
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

class BusinessCardScanner:
    def __init__(self, excel_path='business_cards.xlsx'):
        self.excel_path = excel_path
        
    def extract_text_from_image(self, image_path):
        """Extract text from business card image using OCR"""
        image = Image.open(image_path)
        text = pytesseract.image_to_string(image)
        return text
    
    def parse_business_card(self, text):
        """Parse extracted text to identify key fields"""
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        info = {
            'name': '',
            'title': '',
            'company': '',
            'email': '',
            'phone': '',
            'mobile': '',
            'website': '',
            'address': '',
            'date_added': datetime.now().strftime('%Y-%m-%d %H:%M')
        }
        
        # Extract email
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        if emails:
            info['email'] = emails[0]
        
        # Extract phone numbers
        phone_pattern = r'[\+\(]?[1-9][0-9 .\-\(\)]{8,}[0-9]'
        phones = re.findall(phone_pattern, text)
        if phones:
            # Distinguish between mobile and office
            for phone in phones:
                if 'mobile' in text.lower() or 'cell' in text.lower():
                    if not info['mobile']:
                        info['mobile'] = phone.strip()
                else:
                    if not info['phone']:
                        info['phone'] = phone.strip()
            # If no distinction, just add first as phone
            if not info['phone'] and phones:
                info['phone'] = phones[0].strip()
        
        # Extract website
        website_pattern = r'(?:www\.|https?://)[^\s]+'
        websites = re.findall(website_pattern, text.lower())
        if websites:
            info['website'] = websites[0]
        
        # Heuristic parsing for name, title, company
        if len(lines) >= 1:
            # First substantial line is likely the name
            for line in lines:
                if len(line) > 2 and not any(x in line.lower() for x in ['phone', 'tel:', 'email', 'www', '@']):
                    if not info['name']:
                        info['name'] = line
                        break
        
        # Look for common title keywords
        title_keywords = ['manager', 'director', 'ceo', 'cto', 'cfo', 'president', 'vice', 'chief', 
                         'engineer', 'developer', 'designer', 'consultant', 'specialist', 'analyst',
                         'coordinator', 'executive', 'officer', 'head', 'lead']
        for line in lines:
            if any(keyword in line.lower() for keyword in title_keywords):
                if not info['title']:
                    info['title'] = line
                    break
        
        # Company is often after title or has Inc, LLC, Ltd, Corp
        company_keywords = ['inc', 'llc', 'ltd', 'corp', 'company', 'technologies', 'solutions', 'group']
        for line in lines:
            if any(keyword in line.lower() for keyword in company_keywords):
                if line != info['name'] and line != info['title']:
                    info['company'] = line
                    break
        
        # If company not found by keywords, use line after title
        if not info['company'] and info['title']:
            title_idx = None
            for i, line in enumerate(lines):
                if line == info['title']:
                    title_idx = i
                    break
            if title_idx is not None and title_idx + 1 < len(lines):
                potential_company = lines[title_idx + 1]
                if potential_company not in [info['email'], info['phone']]:
                    info['company'] = potential_company
        
        # Extract address
        address_keywords = ['street', 'st', 'avenue', 'ave', 'road', 'rd', 'drive', 'dr', 'suite', 
                           'floor', 'building', 'blvd', 'lane', 'ln']
        address_lines = []
        for line in lines:
            if any(keyword in line.lower() for keyword in address_keywords) or \
               (re.search(r'\d+', line) and len(line) > 10):
                if line not in [info['name'], info['title'], info['company'], info['email']]:
                    address_lines.append(line)
        if address_lines:
            info['address'] = ', '.join(address_lines)
        
        return info
    
    def create_or_update_excel(self, card_info):
        """Create new Excel file or update existing one with business card data"""
        file_exists = Path(self.excel_path).exists()
        
        if file_exists:
            wb = load_workbook(self.excel_path)
            sheet = wb.active
        else:
            wb = Workbook()
            sheet = wb.active
            sheet.title = 'Business Cards'
            
            # Create header row
            headers = ['Name', 'Title', 'Company', 'Email', 'Phone', 'Mobile', 'Website', 'Address', 'Date Added']
            for col, header in enumerate(headers, start=1):
                cell = sheet.cell(row=1, column=col)
                cell.value = header
                cell.font = Font(bold=True, color='FFFFFF')
                cell.fill = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
                cell.alignment = Alignment(horizontal='center', vertical='center')
            
            # Set column widths
            column_widths = [20, 25, 25, 30, 18, 18, 30, 40, 20]
            for col, width in enumerate(column_widths, start=1):
                sheet.column_dimensions[chr(64 + col)].width = width
        
        # Find next empty row
        next_row = sheet.max_row + 1
        
        # Add data
        data = [
            card_info['name'],
            card_info['title'],
            card_info['company'],
            card_info['email'],
            card_info['phone'],
            card_info['mobile'],
            card_info['website'],
            card_info['address'],
            card_info['date_added']
        ]
        
        for col, value in enumerate(data, start=1):
            sheet.cell(row=next_row, column=col, value=value)
        
        wb.save(self.excel_path)
        return next_row - 1
    
    def scan_card(self, image_path):
        """Complete workflow: scan image and update Excel"""
        print(f"📷 Scanning business card: {image_path}")
        
        # Extract text
        raw_text = self.extract_text_from_image(image_path)
        print(f"\n📝 Extracted text:\n{raw_text}\n")
        
        # Parse information
        card_info = self.parse_business_card(raw_text)
        
        # Display parsed info
        print("✅ Parsed information:")
        for key, value in card_info.items():
            if value and key != 'date_added':
                print(f"  {key.capitalize()}: {value}")
        
        # Update Excel
        num_entries = self.create_or_update_excel(card_info)
        print(f"\n💾 Saved to Excel! Total entries: {num_entries}")
        print(f"📊 File location: {self.excel_path}")
        
        return card_info

def main():
    if len(sys.argv) < 2:
        print("Usage: python business_card_scanner.py <image_path> [excel_output_path]")
        print("\nExample:")
        print("  python business_card_scanner.py card.jpg")
        print("  python business_card_scanner.py card.png my_contacts.xlsx")
        sys.exit(1)
    
    image_path = sys.argv[1]
    excel_path = sys.argv[2] if len(sys.argv) > 2 else 'business_cards.xlsx'
    
    if not Path(image_path).exists():
        print(f"❌ Error: Image file not found: {image_path}")
        sys.exit(1)
    
    scanner = BusinessCardScanner(excel_path)
    scanner.scan_card(image_path)

if __name__ == '__main__':
    main()
