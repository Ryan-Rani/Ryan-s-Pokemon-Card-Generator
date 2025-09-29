# Custom Pokémon Card Generator (WIP-ready)

**Timeline:** Jan–Mar 2025

A Streamlit web app that generates Pokémon-style cards. It integrates:
- **OpenAI** (images+text) or **placeholder** generation if no API key
- A **Python renderer** that composes name, type, HP, moves, and generated art into a cohesive layout
- **Export** to PNG and PDF

## Features
- Prompt-based character/art generation (falls back to a placeholder when `OPENAI_API_KEY` is not set or equals `a`)
- Metadata inputs: name, type, HP, moves, rarity
- Instant preview and export (PNG/PDF)

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# Optional: set your OpenAI key (recommended for higher quality images/text)
export OPENAI_API_KEY=sk-...  # default placeholder 'a' will generate a dummy image
streamlit run app.py
```

## Notes
- The **server & analytics** references are placeholders for potential future telemetry.
- The UI and layout are intended to be easy to iterate.

## License
MIT
