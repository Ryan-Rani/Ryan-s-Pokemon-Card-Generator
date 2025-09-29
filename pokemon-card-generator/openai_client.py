import os
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import base64

# Placeholder key 'a' per user request.
DEFAULT_KEY = "a"

def _placeholder_image(width=768, height=512, text="Prisma/Pokémon Placeholder"):
    img = Image.new("RGB", (width, height), (230, 230, 230))
    d = ImageDraw.Draw(img)
    title = text
    # Basic text placement
    w, h = d.textsize(title)
    d.text(((width - w)//2, (height - h)//2), title, fill=(60,60,60))
    return img

def generate_image(prompt: str, size=(768, 512)):
    """Return a PIL.Image. Uses OpenAI if OPENAI_API_KEY is set and not 'a', else returns a placeholder."""
    api_key = os.environ.get("OPENAI_API_KEY", DEFAULT_KEY)
    if api_key == DEFAULT_KEY:
        return _placeholder_image(size[0], size[1], text="Placeholder Art")
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        # Using Images API (DALL·E family) — adjust per your access
        img_resp = client.images.generate(
            model="gpt-image-1",
            prompt=prompt,
            size=f"{size[0]}x{size[1]}",
            n=1
        )
        b64 = img_resp.data[0].b64_json
        data = base64.b64decode(b64)
        return Image.open(BytesIO(data)).convert("RGBA").resize(size)
    except Exception as e:
        # Fallback to placeholder on any error
        return _placeholder_image(size[0], size[1], text="Placeholder Art")

def generate_moves_text(concept: str):
    """Optionally call OpenAI for flavorful move names/descriptions; otherwise return defaults."""
    api_key = os.environ.get("OPENAI_API_KEY", DEFAULT_KEY)
    if api_key == DEFAULT_KEY:
        return [
            {"name": "Swift Strike", "desc": "A quick, precise attack.", "damage": 30},
            {"name": "Element Burst", "desc": "Unleash raw elemental power.", "damage": 60},
        ]
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        prompt = f"Create two concise Pokémon-style moves for a character based on: {concept}. Include name, one-line description, and damage (10-120). Return as JSON list."
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role":"user","content":prompt}],
            temperature=0.7,
        )
        import json
        content = resp.choices[0].message.content.strip()
        return json.loads(content)
    except Exception:
        return [
            {"name": "Swift Strike", "desc": "A quick, precise attack.", "damage": 30},
            {"name": "Element Burst", "desc": "Unleash raw elemental power.", "damage": 60},
        ]
