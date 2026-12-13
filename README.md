# OpenRewild

An open-source garden and food forest planner to design, grow and restore biodiversity. Rewilding the world, one garden at a time.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5056. The starter plant catalog is copied into a local SQLite database. Personal garden data is excluded from Git. Prototype: no authentication; do not expose directly to the internet.
