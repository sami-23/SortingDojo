# ⚔️ SortingDojo
### *Watch 8 sorting algorithms battle it out — live, side-by-side, in real time.*

---

## 📖 Description

SortingDojo is an interactive web app that races 8 classic sorting algorithms against each other with animated, real-time bar chart visualizations. Each algorithm gets its own panel displaying live comparison and swap counters as it works through your chosen dataset. A persistent leaderboard tracks winners across different input shapes — random, nearly-sorted, reversed, and duplicate-heavy — so you can see which algorithms truly dominate under pressure.

---

## ✨ Features

- ⚡ **Real-time visualization** — animated bar charts update live via WebSockets as each algorithm sorts
- 🏁 **Side-by-side racing** — all 8 algorithms run simultaneously so you can compare them at a glance
- 📊 **Live stats** — per-algorithm comparison and swap counters update on every step
- 🎲 **Multiple dataset modes** — choose from Random, Nearly Sorted, Reversed, or With Duplicates inputs
- 🏆 **Persistent leaderboard** — tracks wins per algorithm across every race you run
- 🔀 **8 algorithms included** — Bubble, Selection, Insertion, Merge, Quick, Heap, Shell, and Radix sort
- 🌐 **Zero-install frontend** — runs entirely in the browser, no client-side setup required

---

## 🚀 Installation & Running

```bash
# 1. Clone the repository
git clone https://github.com/sami-23/SortingDojo.git
cd SortingDojo

# 2. (Recommended) Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the server
python server.py
```

Then open your browser and navigate to **http://localhost:5000**.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | [Flask](https://flask.palletsprojects.com/) |
| **WebSockets** | [Flask-SocketIO](https://flask-socketio.readthedocs.io/) |
| **Async Server** | [Eventlet](https://eventlet.net/) |
| **Language** | Python 3 |
| **Frontend** | HTML · CSS · Vanilla JavaScript · Socket.IO (CDN) |

---

## 📸 Screenshot

![Screenshot](screenshot.png)

---

## 🙌 Credits

Built by **Sami Malik** using **Claude** (Anthropic) + **GPT-4o** (OpenAI) via [Project Factory](https://github.com/sami-23)