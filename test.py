from PIL import Image, ImageDraw, ImageFont
import textwrap, re

def create_tamil_short_thumbnail(background_path, text, output_path="short_thumbnail.jpg"):
    # Target size for Shorts (9:16)
    target_w, target_h = 1080, 1920
    bg = Image.open(background_path).convert("RGB")

    # Resize + crop to 9:16
    bg_ratio = bg.width / bg.height
    target_ratio = target_w / target_h
    if bg_ratio > target_ratio:
        new_height = target_h
        new_width = int(bg_ratio * new_height)
    else:
        new_width = target_w
        new_height = int(new_width / bg_ratio)
    bg = bg.resize((new_width, new_height), Image.LANCZOS)
    left = (bg.width - target_w) // 2
    top = (bg.height - target_h) // 2
    bg = bg.crop((left, top, left + target_w, top + target_h))

    draw = ImageDraw.Draw(bg)

    # Use Latha font (or a trusted Tamil font)
    font_path = r"C:\Users\User\vinoth\youtube\3_fonts\latha.ttf"
    font = ImageFont.truetype(font_path, 120)

    # Character count wrapping (NOT pixel width)
    wrapped_text = textwrap.fill(text, width=15)
    lines = wrapped_text.split("\n")

    y_start = 100
    for line in lines:
        # Dynamically shrink font if needed
        while draw.textlength(line, font=font) > target_w - 100:
            font = ImageFont.truetype(font_path, font.size - 2)

        w = draw.textlength(line, font=font)
        x = (target_w - w) // 2  # center align
        shadow_offset = 4
        # Shadow
        draw.text((x + shadow_offset, y_start + shadow_offset), line, font=font, fill="black")
        # White text
        draw.text((x, y_start), line, font=font, fill="white")
        y_start += font.size + 20

    bg.save(output_path, "JPEG", quality=95)
    print(f"✅ Tamil Shorts Thumbnail saved: {output_path} ({target_w}x{target_h})")

# Example usage
create_tamil_short_thumbnail(
    r"F:\Projects\AI\scenes\1.png",
    "இந்த பயம் உன் வாழ்க்கையை கெடுத்துடும்!",
    "tamil_short_thumbnail.jpg"
)
