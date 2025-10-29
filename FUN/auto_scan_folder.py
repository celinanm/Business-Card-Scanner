#!/usr/bin/env python3
"""
Auto Folder Scanner
Automatically scans all business card images in the Picture folder
"""
import sys
from pathlib import Path
from business_card_scanner import BusinessCardScanner

def scan_picture_folder(picture_folder='Picture', excel_output='business_cards.xlsx', move_processed=True):
    """Scan all images in the Picture folder"""
    
    picture_path = Path(picture_folder)
    
    # Check if Picture folder exists
    if not picture_path.exists():
        print(f"❌ Error: '{picture_folder}' folder not found!")
        print(f"💡 Please create a '{picture_folder}' folder and add your business card images there.")
        return
    
    # Supported image formats
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp']
    
    # Find all image files
    image_files = []
    for ext in image_extensions:
        image_files.extend(picture_path.glob(f'*{ext}'))
        image_files.extend(picture_path.glob(f'*{ext.upper()}'))
    
    if not image_files:
        print(f"📂 No images found in '{picture_folder}/' folder")
        print(f"💡 Add some business card images (.jpg, .png, etc.) to the folder and run again!")
        return
    
    print(f"🎯 Found {len(image_files)} image(s) in '{picture_folder}/' folder")
    print("=" * 70)
    
    # Create scanner
    scanner = BusinessCardScanner(excel_output)
    
    # Create processed folder if moving files
    processed_folder = picture_path / 'processed'
    if move_processed and not processed_folder.exists():
        processed_folder.mkdir()
    
    successful = 0
    failed = 0
    
    # Scan each image
    for i, image_file in enumerate(image_files, 1):
        print(f"\n[{i}/{len(image_files)}] Processing: {image_file.name}")
        print("-" * 70)
        
        try:
            scanner.scan_card(str(image_file))
            successful += 1
            
            # Move to processed folder if enabled
            if move_processed:
                new_path = processed_folder / image_file.name
                # Handle duplicate names
                counter = 1
                while new_path.exists():
                    new_path = processed_folder / f"{image_file.stem}_{counter}{image_file.suffix}"
                    counter += 1
                image_file.rename(new_path)
                print(f"📦 Moved to: {processed_folder.name}/{new_path.name}")
                
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            failed += 1
    
    print("\n" + "=" * 70)
    print(f"\n✅ Scan complete!")
    print(f"   Successfully processed: {successful} card(s)")
    if failed > 0:
        print(f"   Failed: {failed} card(s)")
    print(f"   📊 All data saved to: {excel_output}")
    if move_processed:
        print(f"   📦 Processed images moved to: {picture_folder}/processed/")

def main():
    picture_folder = 'Picture'
    excel_output = 'business_cards.xlsx'
    
    # Allow custom folder via command line
    if len(sys.argv) > 1:
        picture_folder = sys.argv[1]
    if len(sys.argv) > 2:
        excel_output = sys.argv[2]
    
    scan_picture_folder(picture_folder, excel_output)

if __name__ == '__main__':
    main()
