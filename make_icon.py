import os
from PIL import Image, ImageDraw

def make_round_icon(input_path, output_path):
    # Open the input image
    img = Image.open(input_path).convert("RGBA")
    
    # Make sure it's square
    size = min(img.size)
    img = img.crop((
        (img.size[0] - size) // 2,
        (img.size[1] - size) // 2,
        (img.size[0] + size) // 2,
        (img.size[1] + size) // 2
    ))
    
    # Create a mask for the circle
    mask = Image.new('L', img.size, 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0) + img.size, fill=255)
    
    # Apply the mask
    round_img = Image.new('RGBA', img.size, (0, 0, 0, 0))
    round_img.paste(img, (0, 0), mask=mask)
    
    # Save as ICO (resize to typical icon sizes)
    round_img.save(output_path, format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32)])

if __name__ == "__main__":
    input_file = r"h:\KSR\Table clinic\Sterinavinstall\static\img\logo.png"
    output_file = r"h:\KSR\Table clinic\Sterinavinstall\icon.ico"
    make_round_icon(input_file, output_file)
    print(f"Saved rounded icon to {output_file}")
