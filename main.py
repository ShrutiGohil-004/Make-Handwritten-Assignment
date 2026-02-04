from PIL import Image, ImageDraw, ImageFont

text = """Python is a high-level, easy-to-learn programming language known for its simple syntax and readability.
It is widely used in web development, data science, artificial intelligence, automation, and software development."""

img = Image.new("RGB", (1000, 600), "white")
draw = ImageDraw.Draw(img)

font = ImageFont.load_default()

draw.multiline_text((50, 50), text, fill=(0, 0, 138), font=font, spacing=10)

img.save("handwritten_assignment.png")
print("File Created Successfully")
