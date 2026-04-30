from PIL import Image, ImageFilter, ImageOps, ImageDraw

src = r"C:\Users\Administrator\Pictures\宠物玩具带货\蝴蝶逗猫棒\产品原图\微信图片_20260416111730_42_6.jpg"
out = r"C:\Users\Administrator\Pictures\宠物玩具带货\蝴蝶逗猫棒\产品原图\微信图片_20260416111730_42_6_9x16.jpg"

target_w, target_h = 1080, 1920

img = Image.open(src).convert("RGB")

# Soft blurred background using a cover crop of the original product image.
bg = ImageOps.fit(img, (target_w, target_h), method=Image.Resampling.LANCZOS)
bg = bg.filter(ImageFilter.GaussianBlur(30))
overlay = Image.new("RGBA", (target_w, target_h), (255, 245, 248, 170))
bg = Image.alpha_composite(bg.convert("RGBA"), overlay)

# Main product layer with generous whitespace for ad generation tools.
product = img.copy()
max_w = int(target_w * 0.78)
max_h = int(target_h * 0.72)
product.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)

canvas = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))
draw = ImageDraw.Draw(canvas)

shadow_x = (target_w - product.width) // 2 + 20
shadow_y = (target_h - product.height) // 2 + 120
draw.ellipse(
    (
        shadow_x - 180,
        shadow_y + product.height - 120,
        shadow_x + product.width - 10,
        shadow_y + product.height + 30,
    ),
    fill=(80, 80, 80, 40),
)

card_pad = 36
card_x = (target_w - product.width) // 2 - card_pad
card_y = (target_h - product.height) // 2 + 40 - card_pad
card = Image.new("RGBA", (product.width + card_pad * 2, product.height + card_pad * 2), (255, 255, 255, 230))
card = card.filter(ImageFilter.GaussianBlur(1))
canvas.alpha_composite(card, (card_x, card_y))

product_rgba = product.convert("RGBA")
product_x = (target_w - product.width) // 2
product_y = (target_h - product.height) // 2 + 40
canvas.alpha_composite(product_rgba, (product_x, product_y))

final = Image.alpha_composite(bg, canvas).convert("RGB")
final.save(out, quality=95)
print(out)
