# Custom Pokémon Card Generator & Equities/Commodities Price Predictor (2025)

Two independent, portfolio-ready projects with clean READMEs and runnable code.

- **Custom Pokémon Card Generator** (Jan–Mar 2025): A Streamlit app that creates Pokémon-style cards by combining **OpenAI-generated** (or placeholder) art & text with a Python-based renderer. Exports to **PNG** and **PDF**.
- **Equities & Commodities Price Predictor** (Jun–Sep 2025): A Streamlit app for lightweight time-series forecasting using lag features and regression with quick visualizations.

> Note on API keys: the Pokémon project uses a placeholder key `a` by default. Replace with a real key or set the `OPENAI_API_KEY` environment variable.

## Quick Start

### 1) Pokémon Card Generator
```bash
cd pokemon-card-generator
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
# Optional: export OPENAI_API_KEY=sk-...  (otherwise a placeholder image is used)
streamlit run app.py
```

### 2) Price Predictor
```bash
cd equities-commodities-price-predictor
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run predictor_app.py
```

---

© 2025 Ryan Rani. MIT License.
