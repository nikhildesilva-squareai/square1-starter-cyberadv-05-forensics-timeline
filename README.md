# Digital Forensics Timeline Reconstructor — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · Advanced Cybersecurity · Project 5.**

✅ **Data included.** The dataset is committed in [`dataset/`](dataset/) and is the **same standardized dataset every learner uses** — so results are comparable. It is 100% synthetic and Square 1-owned (no third-party or personal data). You can also download it as a single file from the project page on Square 1.

🛡️ **Defensive & self-contained.** The core task runs offline on the included synthetic data (or a bundled local app on `127.0.0.1`) — no live targets, cloud, or network needed, and **no answer key ships**. All techniques are for **authorized testing on the provided material only**. The named heavy tool is a **stretch goal**.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# Digital Forensics Timeline Reconstructor — Starter

**Square 1 AI** · Advanced Cybersecurity · Project 5

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Place the dataset CSVs in a `data/` directory at the project root.

## Task

Build a forensics timeline reconstructor that loads multi-source log data (filesystem, network, process, auth), normalises timestamps, correlates events across sources, and generates a unified attack timeline.

Your entry point is `reconstruct.py`. The package skeleton is in `forensics/` — every public function currently raises `NotImplementedError`. Implement them.

## Tests

Three contract tests define the expected interface:

```bash
pytest
```

All three must pass before submission. They use small inline data and never touch the full dataset.

## Structure

```
reconstruct.py           # Entry point — wires the pipeline
forensics/
  __init__.py             # Public API
  loader.py               # load_logs()
  normalizer.py           # normalize_timestamps()
  correlator.py           # correlate_events()
  report.py               # generate_timeline()
tests/
  test_forensics.py       # 3 contract tests
```
