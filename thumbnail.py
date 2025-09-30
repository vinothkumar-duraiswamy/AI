from PIL import Image, ImageDraw, ImageFont

def smart_wrap_text(draw, text, font, max_width):
    """
    Smart wrapping algorithm for Tamil text: tries to keep lines balanced.
    """
    words = text.split(" ")
    lines = []
    current_line = words[0]

    for word in words[1:]:
        test_line = current_line + " " + word
        bbox = draw.textbbox((0, 0), test_line, font=font)
        line_width = bbox[2] - bbox[0]

        if line_width <= max_width:
            current_line = test_line
        else:
            # If current line has very few words (1 or 2), still add word
            if len(current_line.split(" ")) < 3:
                current_line = test_line  # force longer line
            else:
                lines.append(current_line)
                current_line = word

    lines.append(current_line)
    return lines


def generate_thumbnail(
    input_image_path,
    output_image_path,
    text,
    font_path=r"F:\Projects\AI\font\NotoSansTamil-VariableFont_wdth,wght.ttf",
    font_size=120,
    max_width_ratio=0.9,
):
    # --- Step 1: Open & Crop to 9:16 ---
    image = Image.open(input_image_path).convert("RGBA")
    width, height = image.size
    target_aspect = 9 / 16
    current_aspect = width / height

    if current_aspect > target_aspect:
        new_width = int(height * target_aspect)
        x_offset = (width - new_width) // 2
        image = image.crop((x_offset, 0, x_offset + new_width, height))
    else:
        new_height = int(width / target_aspect)
        y_offset = (height - new_height) // 2
        image = image.crop((0, y_offset, width, y_offset + new_height))

    image = image.resize((1080, 1920), Image.LANCZOS)
    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype(font_path, font_size)
    except:
        print("⚠ Font not found, using default font")
        font = ImageFont.load_default()

    max_text_width = image.width * max_width_ratio
    lines = smart_wrap_text(draw, text, font, max_text_width)

    # --- Step 4: Calculate Vertical Start Position ---
    line_heights = [draw.textbbox((0, 0), line, font=font)[3] for line in lines]
    total_height = sum(line_heights) + (len(lines) - 1) * 15
    y_start = image.height * 0.07  # keep top margin

    for line, h in zip(lines, line_heights):
        bbox = draw.textbbox((0, 0), line, font=font)
        line_width = bbox[2] - bbox[0]
        x = (image.width - line_width) / 2

        shadow_offset = 3
        draw.text((x + shadow_offset, y_start + shadow_offset), line, font=font, fill="black")
        draw.text((x, y_start), line, font=font, fill="white")
        y_start += h + 15  # spacing

    image.save(output_image_path)
    print(f"✅ Thumbnail saved at: {output_image_path}")


if __name__ == "__main__":
    input_path = r"F:\Projects\AI\scenes\1.png"
    output_path = "thumbnail_output.png"
    overlay_text = "இந்த பயம் உன் வாழ்க்கையை கெடுத்துடும்!"

    generate_thumbnail(input_path, output_path, overlay_text)
