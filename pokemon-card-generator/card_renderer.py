from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

def _rounded_rectangle(draw, xy, radius, fill, outline=None, width=2):
    x0, y0, x1, y1 = xy
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def render_card(base_img, name, ptype, hp, moves, rarity="★", size=(900, 1250)):
    W, H = size
    card = Image.new("RGBA", (W, H), (245, 245, 245, 255))
    d = ImageDraw.Draw(card)

    # Card background
    _rounded_rectangle(d, (20, 20, W-20, H-20), radius=36, fill=(255,255,255,255), outline=(200,200,200,255), width=4)

    # Header bar
    _rounded_rectangle(d, (40, 40, W-40, 140), radius=24, fill=(250, 250, 210, 255), outline=(210,210,180,255), width=3)
    # Name + HP
    d.text((60, 70), f"{name}  |  HP {hp}", fill=(30,30,30))

    # Type + rarity
    d.text((W-260, 70), f"{ptype}  {rarity}", fill=(60,60,60))

    # Art container
    art_x0, art_y0 = 60, 160
    art_x1, art_y1 = W-60, 650
    _rounded_rectangle(d, (art_x0, art_y0, art_x1, art_y1), radius=24, fill=(240,240,240,255), outline=(210,210,210,255), width=2)

    if base_img is not None:
        base_img = base_img.resize((art_x1-art_x0-20, art_y1-art_y0-20))
        card.paste(base_img, (art_x0+10, art_y0+10))

    # Moves area
    y = 690
    for mv in moves[:2]:
        box_h = 150
        _rounded_rectangle(d, (60, y, W-60, y+box_h), radius=20, fill=(250,250,255,255), outline=(210,210,235,255), width=2)
        d.text((80, y+20), f"{mv.get('name','Move')} — {mv.get('damage', 10)}", fill=(20,20,70))
        d.text((80, y+60), f"{mv.get('desc','Description')}"[:80], fill=(40,40,40))
        y += box_h + 20

    # Footer
    d.text((60, H-90), "Custom Pokémon Card • Generated via Python", fill=(120,120,120))

    return card
