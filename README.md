# Which customers will order again next month?

A wholesale shop wants to know which past customers will order again next month, so the sales team can call the right people.

<!-- ttrp-story c5efe7919a97 -->

## My story

### Test once and write the model card

At the end, I froze the chosen model and scored it once on the sealed last month. I wrote a model card: what it is for, what data it uses, how well it did, where it can go wrong, and how to run the service.

## What I built

| Backlog | Branch | Commit |
| --- | --- | --- |

## How to run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python .ttrp/make_data.py
make data split baseline train score test
make serve                       # then open http://127.0.0.1:8000/health
```

---
Made during a TTRP Tech Residency. My data came from my own seed (7), so my numbers are my own.
