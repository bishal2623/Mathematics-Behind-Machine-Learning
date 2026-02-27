# 🚀 TECHNEON — Mathematics Behind Machine Learning
## How to Run (Step by Step)

---

### STEP 1 — Install Python (if you don't have it)
Download Python 3 from: https://www.python.org/downloads/
✅ During install, CHECK the box that says "Add Python to PATH"

---

### STEP 2 — Open your project folder
1. Put the entire `techneon` folder on your Desktop
2. Open VS Code → File → Open Folder → select `techneon`
3. Open the Terminal in VS Code: View → Terminal (or press Ctrl + `)

---

### STEP 3 — Install dependencies
Type this in the terminal and press Enter:

```
pip install flask flask-cors
```

Wait for it to finish (takes ~30 seconds)

---

### STEP 4 — Run the app
Type this and press Enter:

```
python app.py
```

You should see:
```
🚀  Techneon ML Math — running at http://localhost:5000
```

---

### STEP 5 — Open in browser
Go to: http://localhost:5000

Your app is LIVE! 🎉

---

## What your app has:

| Page | URL | Description |
|------|-----|-------------|
| Main | http://localhost:5000 | Interactive Math Explainer |
| Quiz | http://localhost:5000/quiz | 15 Question ML Math Quiz |
| Leaderboard | http://localhost:5000/leaderboard | Live Rankings |

---

## For the Hackathon Presentation:

1. Run `python app.py` before your presentation
2. Open http://localhost:5000 in Chrome
3. Demo the interactive visuals (gradient descent, regression, etc.)
4. Ask a judge to take the quiz → show their score appear on leaderboard
5. Open leaderboard on a second tab — it auto-refreshes every 15 seconds!

**Pro tip:** Open the leaderboard in full screen on one monitor while judges take the quiz on another. Live updates will impress everyone.

---

## Troubleshooting

**"pip is not recognized"** → Try `pip3 install flask flask-cors`

**"python is not recognized"** → Try `python3 app.py`

**Port already in use** → Change `port=5000` to `port=5001` in app.py

---

Built with: Flask · SQLite · Chart.js · MathJax · HTML/CSS/JS
