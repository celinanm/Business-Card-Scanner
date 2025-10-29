# 📇 Business Card Scanner - Automatic OCR to Excel

Snap photos of business cards and automatically extract contact information into a structured Excel spreadsheet using OCR (Optical Character Recognition).

Perfect for conferences, networking events, and keeping your contacts organized!

## 🌟 Features

- 📸 **Automatic scanning** - Just drop images in the `Picture/` folder
- 🧠 **Smart parsing** - AI identifies name, title, company, email, phone, website, address
- 📊 **Excel export** - Professional formatted spreadsheet with all contacts
- 🔄 **Batch processing** - Scan multiple cards at once
- 📦 **Auto-organizing** - Processed cards moved to `Picture/processed/`
- ⏱️ **Timestamps** - Track when each contact was added

## 🚀 Quick Start

### 1. Installation

#### Install Python Requirements
```bash
pip install -r requirements.txt
```

#### Install Tesseract OCR

**Windows:**
1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Install (typically to `C:\Program Files\Tesseract-OCR\`)
3. Update path in `business_card_scanner.py` if needed

**macOS:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### 2. Usage

#### Auto-Scan Mode (Recommended! 🎯)

1. **Drop images** into the `Picture/` folder
2. **Run the auto-scanner:**
   ```bash
   python auto_scan_folder.py
   ```
3. **Done!** Check `business_cards.xlsx` for results
4. Processed images are automatically moved to `Picture/processed/`

#### Single Card Mode

```bash
python business_card_scanner.py card.jpg
python business_card_scanner.py card.png my_contacts.xlsx
```

#### Batch Mode

```bash
python batch_scan.py card1.jpg card2.jpg card3.png
python batch_scan.py Picture/*.jpg conference_contacts.xlsx
```

### 3. Test It

Generate a sample business card and test:
```bash
python create_sample_card.py
python auto_scan_folder.py
```

## 📁 Project Structure

```
FUN/
├── Picture/                    # Drop your business card images here!
│   ├── processed/             # Auto-created: processed cards moved here
│   └── [your images]
├── business_card_scanner.py   # Core OCR scanner
├── auto_scan_folder.py        # Auto-scan all images in Picture/
├── batch_scan.py              # Scan multiple specific files
├── create_sample_card.py      # Generate test card
├── requirements.txt           # Python dependencies
├── business_cards.xlsx        # Output (auto-generated)
└── README.md                  # This file
```

## 🎯 What Gets Extracted

- ✅ **Name** - Primary contact name
- ✅ **Job Title** - Position/role
- ✅ **Company** - Organization name
- ✅ **Email** - Email address
- ✅ **Phone** - Office/primary phone
- ✅ **Mobile** - Cell phone (if listed)
- ✅ **Website** - Company website
- ✅ **Address** - Physical address
- ✅ **Date Added** - Automatic timestamp

## 💡 Tips for Best Results

1. 📷 **Good lighting** - Take photos in well-lit areas
2. 📐 **Flat cards** - Avoid wrinkles or curves
3. 📱 **High resolution** - Phone cameras work great!
4. ⬜ **Plain background** - Helps OCR distinguish text
5. 📏 **Straight angle** - Photo from directly above

## 🔧 Configuration

### Windows Users
If Tesseract is installed in a different location, update this line in `business_card_scanner.py`:

```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

### Mac/Linux Users
Comment out or remove the Tesseract path line - it should work automatically.

## 📊 Excel Output

The generated spreadsheet includes:

| Name | Title | Company | Email | Phone | Mobile | Website | Address | Date Added |
|------|-------|---------|-------|-------|--------|---------|---------|------------|
| Sarah Johnson | Senior Product Manager | TechVision Solutions | sarah@tech.com | +1-555-123-4567 | | www.tech.com | 500 Innovation Dr... | 2025-10-29 14:30 |

## 🔄 Workflow Example

```bash
# 1. At a conference - take photos of business cards
# Save them to your phone/computer

# 2. Copy images to Picture/ folder
# Just drag and drop!

# 3. Run auto-scanner
python auto_scan_folder.py

# 4. Check results
# Open business_cards.xlsx - all contacts organized!

# 5. Import to your CRM
# Excel makes it easy to import anywhere
```

## 🐛 Troubleshooting

### "tesseract is not recognized"
- Tesseract OCR not installed or not in PATH
- Install from link above and update path in script

### OCR accuracy issues
- Check image quality and lighting
- Ensure card is flat and straight
- Try enhancing image contrast before scanning

### Missing fields
- Parser uses heuristics for standard card layouts
- Manually edit Excel for unusual formats
- Can customize parsing logic in script

## 🚀 GitHub Usage

### About GitHub
GitHub is for **code storage and sharing** - you'll still run the scripts **locally on your computer**.

### Uploading to GitHub

```bash
# In your FUN folder
git init
git add .
git commit -m "Initial commit - Business Card Scanner"
git remote add origin https://github.com/yourusername/business-card-scanner.git
git push -u origin main
```

### What GitHub Does
- ✅ Backs up your code
- ✅ Share with others
- ✅ Track changes
- ✅ Collaborate with team
- ❌ Does NOT run the script automatically
- ❌ Does NOT store your business card images (they're in .gitignore)

### To Use on Another Computer
```bash
git clone https://github.com/yourusername/business-card-scanner.git
cd business-card-scanner
pip install -r requirements.txt
# Install Tesseract OCR
python auto_scan_folder.py
```

## 🎓 Advanced Features

### Custom Output Location
```bash
python auto_scan_folder.py Picture contacts_2025.xlsx
```

### Process Different Folder
```bash
python auto_scan_folder.py MyCards contacts.xlsx
```

### Keep Original Images (Don't Move)
Edit `auto_scan_folder.py` and change:
```python
scan_picture_folder(picture_folder, excel_output, move_processed=False)
```

## 📝 License

Free to use and modify for personal or commercial projects!

## 🤝 Contributing

Found a bug? Have a feature idea? Feel free to:
1. Open an issue on GitHub
2. Submit a pull request
3. Share your improvements!

## 🙏 Credits

Built with:
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) - Google's OCR engine
- [pytesseract](https://github.com/madmaze/pytesseract) - Python wrapper
- [openpyxl](https://openpyxl.readthedocs.io/) - Excel manipulation
- [Pillow](https://pillow.readthedocs.io/) - Image processing

---

**Happy Networking! 📇✨**

*Made with ❤️ for easier contact management*
