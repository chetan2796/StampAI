import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics

# Register a unified Unicode font (GNU FreeSerif) that natively supports English + Devanagari/Hindi
font_path = '/usr/share/fonts/truetype/freefont/FreeSerif.ttf'
try:
    pdfmetrics.registerFont(TTFont('UniversalFont', font_path))
    DEFAULT_FONT = 'UniversalFont'
except:
    DEFAULT_FONT = 'Helvetica' # Fallback if font isn't on system

def create_pdf_with_stamp(text, stamp_filename, output_filepath):
    # A4 size is 595 x 842 points
    # 1 point = 1/72 inch
    # A4 size is 595.27 x 841.89 points
    width, height = A4
    c = canvas.Canvas(output_filepath, pagesize=A4)
    
    # Draw Stamp (Full page background style)
    stamp_path = os.path.join('static', 'stamps', stamp_filename)
    if os.path.exists(stamp_path):
        stamp_img = ImageReader(stamp_path)
        img_width, img_height = stamp_img.getSize()
        
        # Scale the image to fit the width of A4
        stamp_width = width
        stamp_height = (img_height / float(img_width)) * stamp_width
        
        # Position image at top of the page
        c.drawImage(stamp_img, 0, height - stamp_height, width=stamp_width, height=stamp_height)
    
    # Draw Text
    c.setFont(DEFAULT_FONT, 12)
    
    # Push text safely below the physical stamp header bounds
    # The real stamp artwork takes up about 40-45% of the page
    text_start_y = height - (height * 0.45)
    text_object = c.beginText(60, text_start_y)
    text_object.setFont(DEFAULT_FONT, 12)
    text_object.setLeading(18)  # Increase vertical spacing between lines
    
    # simple word wrap function
    def wrap_text(line, max_chars=80):
        # Clean up any leftover markdown bold/italic syntax that ruins legibility
        line = line.replace('**', '').replace('*', '')
        # Preserve empty lines for paragraph spacing
        if not line.strip():
            return [""]
        words = line.split()
        wrapped_lines = []
        current_line = ""
        for word in words:
            if len(current_line) + len(word) + 1 <= max_chars:
                current_line += word + " "
            else:
                wrapped_lines.append(current_line)
                current_line = word + " "
        if current_line:
            wrapped_lines.append(current_line)
        return wrapped_lines

    lines = text.split('\n')
    for line in lines:
        wrapped = wrap_text(line, max_chars=80)
        for w in wrapped:
            if text_object.getY() < 50: # Page break logic
                c.drawText(text_object)
                c.showPage()
                text_object = c.beginText(60, height - 50)
                text_object.setFont(DEFAULT_FONT, 12)
                text_object.setLeading(18)
            text_object.textLine(w)

    c.drawText(text_object)
    c.save()
    return output_filepath
