import os, math
from PIL import Image, ImageDraw, ImageFont

assets_dir = "/Users/davebunn/hermes-agent/assets"
os.makedirs(assets_dir, exist_ok=True)

def get_font(size=20):
    try:
        return ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", size)
    except:
        try:
            return ImageFont.truetype("/System/Library/Fonts/Arial.ttf", size)
        except:
            return ImageFont.load_default()

# 1. YIELD SIGN - downward triangle, red border, white interior
img = Image.new('RGB', (200, 200), 'white')
draw = ImageDraw.Draw(img)
draw.polygon([(100, 15), (190, 175), (10, 175)], outline='#CC0000', width=6)
draw.polygon([(100, 28), (182, 168), (18, 168)], fill='white', outline='#CC0000', width=4)
font = get_font(22)
text = "YIELD"
bbox = draw.textbbox((0, 0), text, font=font)
draw.text((100 - (bbox[2]-bbox[0])//2, 90 - (bbox[3]-bbox[1])//2), text, fill='#CC0000', font=font)
img.save(os.path.join(assets_dir, "yield_sign.png"))
print("Created yield_sign.png")

# 2. SCHOOL ZONE - pentagon, yellow
img = Image.new('RGB', (200, 200), 'white')
draw = ImageDraw.Draw(img)
cx, cy = 100, 100
r = 85
points = [(cx + r * math.cos(math.radians(-90 + i * 72)), cy + r * math.sin(math.radians(-90 + i * 72))) for i in range(5)]
draw.polygon(points, fill='#FFD700', outline='black', width=4)
font_small = get_font(14)
draw.text((45, 45), "SCHOOL", fill='black', font=font_small)
draw.text((55, 70), "ZONE", fill='black', font=font_small)
font_large = get_font(24)
draw.text((53, 110), "SLOW", fill='black', font=font_large)
img.save(os.path.join(assets_dir, "school_zone_sign.png"))
print("Created school_zone_sign.png")

# 3. SOLID WHITE LINE - road with lane marking
img = Image.new('RGB', (200, 200), (60, 60, 60))
draw = ImageDraw.Draw(img)
draw.line([(100, 0), (100, 200)], fill='white', width=5)
font = get_font(14)
draw.text((35, 50), "LANE CHANGE", fill='white', font=font)
draw.text((45, 70), "NOT ADVISED", fill='white', font=font)
img.save(os.path.join(assets_dir, "solid_white_line.png"))
print("Created solid_white_line.png")

# 4. STOP AHEAD / warning - yellow diamond
img = Image.new('RGB', (200, 200), 'white')
draw = ImageDraw.Draw(img)
# Yellow diamond
points = [(100, 10), (190, 100), (100, 190), (10, 100)]
draw.polygon(points, fill='#FFD700', outline='black', width=4)
# Stop sign inside
cx, cy = 100, 95
r = 35
oct_points = [(cx + r * math.cos(math.radians(-90 + i * 45)), cy + r * math.sin(math.radians(-90 + i * 45))) for i in range(8)]
draw.polygon(oct_points, fill='#CC0000', outline='white', width=2)
font = get_font(14)
text = "STOP"
bbox = draw.textbbox((0, 0), text, font=font)
draw.text((int(100 - (bbox[2]-bbox[0])//2), int(90 - (bbox[3]-bbox[1])//2)), text, fill='white', font=font)
font = get_font(16)
draw.text((70, 155), "AHEAD", fill='black', font=font)
img.save(os.path.join(assets_dir, "stop_ahead_sign.png"))
print("Created stop_ahead_sign.png")

# 5. RAILROAD CROSSING - circle, yellow, X
img = Image.new('RGB', (200, 200), 'white')
draw = ImageDraw.Draw(img)
draw.ellipse([(10, 10), (190, 190)], outline='#FFD700', fill='#FFD700', width=5)
draw.ellipse([(10, 10), (190, 190)], outline='black', width=3)
draw.line([(50, 50), (150, 150)], fill='black', width=5)
draw.line([(150, 50), (50, 150)], fill='black', width=5)
font = get_font(16)
draw.text((55, 20), "RR", fill='black', font=font)
img.save(os.path.join(assets_dir, "railroad_sign.png"))
print("Created railroad_sign.png")

print("\nAll signs created successfully!")
