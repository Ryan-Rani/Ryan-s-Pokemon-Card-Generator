import streamlit as st
from PIL import Image
from io import BytesIO
from openai_client import generate_image, generate_moves_text
from card_renderer import render_card

st.set_page_config(page_title="Pokémon Card Generator", page_icon="🃏", layout="centered")

st.title("🃏 Custom Pokémon Card Generator (Jan–Mar 2025)")
st.caption("Create Pokémon-style cards with AI-powered (or placeholder) visuals and text. Export as PNG or PDF.")

with st.form("card_form"):
    c1, c2 = st.columns(2)
    with c1:
        name = st.text_input("Name", "Voltadon")
        ptype = st.selectbox("Type", ["Electric", "Fire", "Water", "Grass", "Psychic", "Fighting", "Ice", "Dragon", "Dark", "Fairy"])
        hp = st.number_input("HP", min_value=10, max_value=300, value=120, step=10)
    with c2:
        rarity = st.selectbox("Rarity", ["★", "★★", "★★★"])    
        concept = st.text_area("Image/Text Prompt", "Electric wyvern imbued with storm energy, neon accents, sleek scales")    

    submitted = st.form_submit_button("Generate Card")

if submitted:
    with st.spinner("Generating image & moves..."):
        img = generate_image(concept, size=(768, 512))
        moves = generate_moves_text(concept)
    card = render_card(img, name=name, ptype=ptype, hp=hp, moves=moves, rarity=rarity)

    st.image(card, caption="Preview", use_column_width=True)

    # Export PNG
    png_buf = BytesIO()
    card.convert("RGB").save(png_buf, format="PNG")
    st.download_button("Download PNG", data=png_buf.getvalue(), file_name=f"{name}_card.png", mime="image/png")

    # Export PDF
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.utils import ImageReader
        import tempfile

        pdf_buf = BytesIO()
        c = canvas.Canvas(pdf_buf, pagesize=A4)
        w, h = A4
        # Fit image to A4 width
        im = ImageReader(BytesIO(png_buf.getvalue()))
        img_w, img_h = card.size
        scale = w / img_w * 0.9
        draw_w = img_w * scale
        draw_h = img_h * scale
        c.drawImage(im, (w - draw_w) / 2, (h - draw_h) / 2, width=draw_w, height=draw_h)
        c.showPage()
        c.save()
        st.download_button("Download PDF", data=pdf_buf.getvalue(), file_name=f"{name}_card.pdf", mime="application/pdf")
    except Exception as e:
        st.info("PDF export requires reportlab. If missing, run: pip install reportlab")
else:
    st.info("Fill the form and click **Generate Card** to preview.")
