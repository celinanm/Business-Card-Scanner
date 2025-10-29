#!/usr/bin/env python3
"""
Batch Business Card Scanner
Scan multiple business card images at once
"""
import sys
from pathlib import Path
from business_card_scanner import BusinessCardScanner

def batch_scan(image_paths, excel_path='business_cards.xlsx'):
    """Scan multiple business cards and add them all to Excel"""
    scanner = BusinessCardScanner(excel_path)
    
    successful = 0
    failed = 0
    
    print(f"🚀 Starting batch scan of {len(image_paths)} business cards...\n")
    print("=" * 70)
    
    for i, image_path in enumerate(image_paths, 1):
        print(f"\n[{i}/{len(image_paths)}] Processing: {image_path}")
        print("-" * 70)
        
        if not Path(image_path).exists():
            print(f"❌ Error: File not found - {image_path}")
            failed += 1
            continue
        
        try:
            scanner.scan_card(image_path)
            successful += 1
        except Exception as e:
            print(f"❌ Error processing {image_path}: {str(e)}")
            failed += 1
    
    print("\n" + "=" * 70)
    print(f"\n✅ Batch scan complete!")
    print(f"   Successfully processed: {successful} cards")
    if failed > 0:
        print(f"   Failed: {failed} cards")
    print(f"   All data saved to: {excel_path}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python batch_scan.py <image1> <image2> ... [excel_output]")
        print("\nExamples:")
        print("  python batch_scan.py card1.jpg card2.jpg card3.png")
        print("  python batch_scan.py Picture/*.jpg")
        print("  python batch_scan.py card1.jpg card2.jpg my_contacts.xlsx")
        sys.exit(1)
    
    # Check if last argument is an .xlsx file (output path)
    if sys.argv[-1].endswith('.xlsx'):
        image_paths = sys.argv[1:-1]
        excel_path = sys.argv[-1]
    else:
        image_paths = sys.argv[1:]
        excel_path = 'business_cards.xlsx'
    
    if not image_paths:
        print("❌ Error: No image files specified")
        sys.exit(1)
    
    batch_scan(image_paths, excel_path)

if __name__ == '__main__':
    main()
