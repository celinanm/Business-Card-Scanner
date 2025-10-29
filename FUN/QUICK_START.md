# 🚀 Quick Start Guide

## Super Fast Setup

### 1. Install Everything (One Time)

```bash
# Install Python packages
pip install -r requirements.txt

# Install Tesseract OCR
# Windows: https://github.com/UB-Mannheim/tesseract/wiki
# Mac: brew install tesseract
# Linux: sudo apt-get install tesseract-ocr
```

### 2. Use It! (The Easy Way)

```bash
# Step 1: Drop your business card photos into Picture/ folder
# Step 2: Run this:
python auto_scan_folder.py

# Done! Check business_cards.xlsx
```

## Three Ways to Use

### 🎯 Auto-Scan (Best for Multiple Cards)
```bash
# Just drop images in Picture/ and run:
python auto_scan_folder.py
```
✅ Scans ALL images in Picture/  
✅ Auto-moves processed cards to Picture/processed/  
✅ Perfect for batch processing after events

### 📄 Single Card
```bash
python business_card_scanner.py card.jpg
```
✅ Scan one specific image  
✅ Quick and direct

### 📚 Batch Specific Files
```bash
python batch_scan.py card1.jpg card2.png card3.jpg
```
✅ Scan multiple specific files  
✅ More control than auto-scan

## Test It Right Now

```bash
# Generate a test card
python create_sample_card.py

# Scan it
python auto_scan_folder.py

# Open business_cards.xlsx to see results!
```

## What You Get

**Input:** Business card photo  
**Output:** Excel spreadsheet with:
- Name, Title, Company
- Email, Phone, Website
- Address
- Date added

## 💡 Pro Tips

1. **After a conference?**
   - Copy all card photos to Picture/
   - Run `python auto_scan_folder.py`
   - All contacts instantly organized!

2. **Need custom output?**
   ```bash
   python auto_scan_folder.py Picture conference2025.xlsx
   ```

3. **Quick single scan?**
   ```bash
   python business_card_scanner.py new_card.jpg
   ```

## Common Issues

❌ **"tesseract not found"**  
→ Install Tesseract OCR (see step 1)

❌ **"Picture folder not found"**  
→ The Picture folder is auto-created, or create it manually

❌ **Poor OCR results**  
→ Better lighting + flat card + straight angle = better results

## That's It!

Drop images → Run script → Get organized Excel file 🎉

---

**Full docs:** See README.md for all features and options
