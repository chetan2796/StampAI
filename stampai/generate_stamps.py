import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random

# Font paths
FONT_HINDI_REGULAR = "/usr/share/fonts/truetype/Gargi/Gargi.ttf"
FONT_ENG_BOLD = "/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf"
FONT_ENG_REGULAR = "/usr/share/fonts/truetype/freefont/FreeSerif.ttf"

def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

def create_traditional_stamp(filename, denomination_num, denomination_words):
    width, height = 800, 1100
    # Beige paper background
    bg_color = "#f4f1e1"
    image = Image.new('RGB', (width, height), color=bg_color)
    draw = ImageDraw.Draw(image)
    
    # Add some slight noise for paper texture (simulate)
    # We will skip actual pixel manipulation for speed, just a solid beige is fine
    
    # Red serial numbers
    serial_no = f"AA {random.randint(100000, 999999)}"
    font_serial = get_font(FONT_ENG_REGULAR, 32)
    draw.text((750, 40), serial_no, fill="#c92a2a", font=font_serial, anchor="rm")
    draw.text((80, 1050), serial_no, fill="#c92a2a", font=font_serial, anchor="lm")
    
    # Main Ornate Box
    b_color = "#2b3d68"
    x0, y0, x1, y1 = 60, 80, 740, 520
    
    # Draw thicker borders by overlapping
    for offset in range(3):
        draw.rectangle([x0-offset, y0-offset, x1+offset, y1+offset], outline=b_color, width=1)
    for offset in range(5, 8):
        draw.rectangle([x0+offset, y0+offset, x1-offset, y1-offset], outline=b_color, width=1)
    
    # Inner border line
    draw.rectangle([x0+12, y0+12, x1-12, y1-12], outline=b_color, width=1)
    draw.rectangle([x0+15, y0+15, x1-15, y1-15], outline=b_color, width=3)
        
    # Fonts
    font_hindi_large = get_font(FONT_HINDI_REGULAR, 40)
    font_hindi_mid = get_font(FONT_HINDI_REGULAR, 32)
    font_hindi_small = get_font(FONT_HINDI_REGULAR, 26)
    
    font_eng_large = get_font(FONT_ENG_BOLD, 26)
    font_eng_mid = get_font(FONT_ENG_REGULAR, 30)
    font_eng_small = get_font(FONT_ENG_REGULAR, 24)
    font_num_large = get_font(FONT_ENG_BOLD, 40)
    
    # Inside Box:
    center_x = width // 2
    
    # Top Text
    draw.text((center_x, y0 + 35), "भारत सरकार", fill=b_color, font=font_hindi_mid, anchor="mm")
    draw.text((center_x, y0 + 75), "GOVERNMENT OF INDIA", fill=b_color, font=font_eng_mid, anchor="mm")
    
    # Left / Right side texts
    draw.text((x0 + 100, y0 + 140), "न्यायिक", fill=b_color, font=font_hindi_large, anchor="mm")
    draw.text((x1 - 100, y0 + 140), "JUDICIAL", fill=b_color, font=font_eng_large, anchor="mm")
    
    # Try inserting emblem
    emblem_path = "emblem.png"
    emblem_y_pos = y0 + 105
    emblem_size = 140
    if os.path.exists(emblem_path):
        try:
            emblem = Image.open(emblem_path).convert("RGBA")
            # Create a blue tinted version
            r, g, b, alpha = emblem.split()
            # replace rgb with b_color approx (43, 61, 104)
            r = r.point(lambda _: 43)
            g = g.point(lambda _: 61)
            b = b.point(lambda _: 104)
            tinted_emblem = Image.merge("RGBA", (r, g, b, alpha))
            
            # Use original as mask to keep transparent background
            tinted_emblem.putalpha(alpha)
            
            # The downloaded emblem might need cropping or direct resize
            tinted_emblem.thumbnail((emblem_size, emblem_size), Image.Resampling.LANCZOS)
            
            e_w, e_h = tinted_emblem.size
            image.paste(tinted_emblem, (center_x - e_w//2, emblem_y_pos), tinted_emblem)
            
            draw.text((center_x, emblem_y_pos + e_h + 15), "सत्यमेव जयते", fill=b_color, font=get_font(FONT_HINDI_REGULAR, 14), anchor="mm")
        except Exception as e:
            print("Failed embedding emblem:", e)
            
    # Center denomination Band
    band_y = y1 - 150
    draw.rectangle([x0+20, band_y - 25, x1-20, band_y+30], outline=b_color, width=2)
    # Use left-middle and right-middle anchors to distribute text away from center
    draw.text((x0 + 30, band_y), f"{denomination_num} Rs", fill=b_color, font=font_num_large, anchor="lm")
    draw.text((center_x, band_y), f"{denomination_words} RUPEES", fill=b_color, font=font_eng_large, anchor="mm")
    draw.text((x1 - 30, band_y), f"₹ {denomination_num}", fill=b_color, font=font_num_large, anchor="rm")
    
    # Lower texts
    lower_box_y = y1 - 75
    draw.rectangle([x0 + 150, lower_box_y - 25, x1 - 150, lower_box_y + 30], outline=b_color, width=2)
    draw.text((center_x, lower_box_y - 5), "न्यायिक स्टाम्प पेपर", fill=b_color, font=font_hindi_small, anchor="mm")
    draw.text((center_x, lower_box_y + 18), "JUDICIAL STAMP PAPER", fill=b_color, font=font_eng_small, anchor="mm")
    
    # Bottom side texts
    draw.text((x0 + 60, lower_box_y), "भारत", fill=b_color, font=font_hindi_large, anchor="mm")
    draw.text((x1 - 60, lower_box_y), "INDIA", fill=b_color, font=font_eng_large, anchor="mm")
    
    # Outer text (fees)
    outer_y = y1 + 30
    draw.text((x0 + 20, outer_y), "न्यायालयीन शुल्क", fill="black", font=font_hindi_mid, anchor="lm")
    draw.text((x0 + 20, outer_y + 40), f"रुपये {denomination_num}", fill="black", font=font_hindi_mid, anchor="lm")
    
    # Lines for text
    line_y_start = outer_y + 120
    for ly in range(line_y_start, 1000, 35):
        draw.line([(x0+20, ly), (x1-20, ly)], fill="#97aec9", width=2)
        
    os.makedirs('static/stamps', exist_ok=True)
    filepath = os.path.join('static/stamps', filename)
    image.save(filepath)
    print(f"Created specific traditional stamp: {filepath}")

if __name__ == '__main__':
    stamps = [
        ("stamp10.png", 10, "TEN"),
        ("stamp20.png", 20, "TWENTY"),
        ("stamp50.png", 50, "FIFTY"),
        ("stamp100.png", 100, "ONE HUNDRED"),
        ("stamp500.png", 500, "FIVE HUNDRED"),
        ("affidavit.png", 50, "FIFTY"),      # Alias for 50
        ("agreement.png", 100, "ONE HUNDRED") # Alias for 100
    ]
    
    for filename, den_num, den_words in stamps:
        create_traditional_stamp(filename, den_num, den_words)
