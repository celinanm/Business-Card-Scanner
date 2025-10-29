#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

def create_sample_business_card(filename='sample_card.png', output_folder='Picture'):
    """Create a sample business card image for testing"""
    
    # Create output folder if it doesn't exist
    Path(output_folder).mkdir(exist_ok=True)
    
    output_path = Path(output_folder) / filename
    
    # Card dimensions
    width, height = 800, 450
    
    # Create image with white background
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    # Add blue header bar
    draw.rectangle([0, 0, width, 100], fill='#2C5AA0')
    
    # Add text
    y_position = 120
    line_height = 35
    
    texts = [
        ("Sarah Johnson", 45, 'black', True),
        ("Senior Product Manager", 28, 'gray', False),
        ("TechVision Solutions Inc.", 28, 'black', False),
        ("", 20, 'black', False),
        ("📧 sarah.johnson@techvision.com", 24, 'black', False),
        ("📱 +1 (555) 123-4567", 24, 'black', False),
        ("🌐 www.techvision.com", 24, 'black', False),
        ("", 20, 'black', False),
        ("500 Innovation Drive, Suite 200", 20, 'gray', False),
        ("San Francisco, CA 94107", 20, 'gray', False),
    ]
    
    for text, size, color, bold in texts:
        if text:
            draw.text((50, y_position), text, fill=color)
        y_position += line_height
    
    # Add company name in header
    draw.text((50, 35), "TECHVISION", fill='white')
    
    # Save
    img.save(output_path)
    print(f"✅ Sample business card created: {output_path}")
    return str(output_path)

if __name__ == '__main__':
    create_sample_business_card()
