<div align="center">

```
███╗   ███╗ █████╗ ████████╗██╗  ██╗    ██████╗  █████╗  ██████╗ 
████╗ ████║██╔══██╗╚══██╔══╝██║  ██║    ██╔══██╗██╔══██╗██╔════╝ 
██╔████╔██║███████║   ██║   ███████║    ██║  ██║██║  ╚═╝╚█████╗  
██║╚██╔╝██║██╔══██║   ██║   ██╔══██║    ██║  ██║██║  ██╗ ╚═══██╗ 
██║ ╚═╝ ██║██║  ██║   ██║   ██║  ██║    ██████╔╝╚█████╔╝██████╔╝ 
╚═╝     ╚═╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝    ╚═════╝  ╚════╝ ╚═════╝  
```

# The Mathematics Behind Machine Learning

### *Every intelligent system runs on pure mathematics. This project opens the black box.*

<br>

![Python](https://img.shields.io/badge/Python-FF6B35?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-00EEFF?style=for-the-badge&logo=flask&logoColor=black)
![SQLite](https://img.shields.io/badge/SQLite-00FF88?style=for-the-badge&logo=sqlite&logoColor=black)
![JavaScript](https://img.shields.io/badge/JavaScript-FFD700?style=for-the-badge&logo=javascript&logoColor=black)
![Chart.js](https://img.shields.io/badge/Chart.js-9D4EDD?style=for-the-badge&logo=chart.js&logoColor=white)
![MathJax](https://img.shields.io/badge/MathJax-FF2D78?style=for-the-badge)

<br>

> 🏆 **Hackathon Project — TECHNEON 2025**

<br>

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║    Linear Algebra  →  Calculus  →  Probability  →  NNs      ║
║         ↓                ↓             ↓            ↓        ║
║     Matrices        Grad Descent   Bayes Thm    Backprop     ║
║     Dot Products    Chain Rule     Gaussian     Softmax      ║
║     Eigenvalues     Loss Fns       Cross-Entropy  ReLU       ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

</div>

---

## ⚡ What Is This?

Most people use Machine Learning as a **black box** — they call an API, get a prediction, and move on.

**This project opens the box.**

Instead of static notes, every single concept has a **live interactive demo** you can manipulate in real time. Change a matrix value. Adjust the learning rate. Click points on a canvas. Drag the mean of a Gaussian curve. Watch the math respond instantly.

Then test yourself — the built-in **quiz with a live leaderboard** turns understanding ML math into a competition.

---

## 🗂️ Project Structure

```
techneon/
│
├── 🐍 app.py                ← Flask backend — REST API + SQLite database
├── 📦 requirements.txt      ← pip dependencies (just 2 lines)
├── 💾 leaderboard.db        ← auto-created on first run
│
└── 📁 templates/
    ├── 🏠 index.html        ← Interactive Math Explainer (4 sections, 6 demos)
    ├── 🧠 quiz.html         ← ML Math Quiz — Easy / Medium / Hard
    ├── 🏆 leaderboard.html  ← Live real-time rankings
    ├── 📊 analytics.html    ← Score & topic performance dashboard
    └── 🎤 present.html      ← Hackathon presentation guide
```

---

## 🎮 Live Interactive Demos

> *Not a single static image. Every demo is interactive.*

```
┌─────────────────────────────────────────────────────────────────────┐
│  01  MATRIX × VECTOR CALCULATOR                      [Linear Alg]   │
│      Edit any value in the 2×2 matrix or input vector.              │
│      Output updates instantly — this is exactly what a              │
│      neural network layer computes for every data point.            │
├─────────────────────────────────────────────────────────────────────┤
│  02  GRADIENT DESCENT ANIMATION                       [Calculus]    │
│      Watch a model learn. Adjust learning rate α with a slider.     │
│      An orange dot descends the J(θ)=θ² loss curve to the          │
│      minimum. See how α affects convergence speed & stability.      │
├─────────────────────────────────────────────────────────────────────┤
│  03  INTERACTIVE GAUSSIAN DISTRIBUTION             [Probability]    │
│      Drag mean μ and standard deviation σ sliders.                  │
│      The bell curve reshapes live. PDF and derivative               │
│      both plotted. Variance and peak value update in real time.     │
├─────────────────────────────────────────────────────────────────────┤
│  04  ACTIVATION FUNCTION COMPARISON               [Neural Nets]     │
│      Toggle between Sigmoid / ReLU / Tanh / Leaky ReLU.            │
│      Both f(x) and f'(x) plotted. LaTeX formula updates.           │
│      Instantly see why ReLU avoids the vanishing gradient.         │
├─────────────────────────────────────────────────────────────────────┤
│  05  CLICK-TO-FIT LINEAR REGRESSION               [Algorithms]      │
│      Click anywhere on the canvas to drop data points.             │
│      Least squares regression line fits itself in real time.        │
│      Slope θ₁ and intercept θ₀ update with every click.           │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🧠 The Math We Cover

```
LINEAR ALGEBRA                         CALCULUS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
a·b = |a||b|cosθ     (dot product)     J(θ) = (1/2m)Σ(ŷ−y)²  (MSE loss)
Y = XW + b           (layer forward)   θ := θ − α·∂J/∂θ       (GD update)
Av = λv              (eigenvalues)     ∂L/∂w = ∂L/∂a·∂a/∂z·∂z/∂w  (chain)
(AB)ᵀ = BᵀAᵀ        (transpose)       ∇J = [∂J/∂w₁ ... ∂J/∂wₙ]

PROBABILITY & STATISTICS               NEURAL NETWORKS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
P(A|B) = P(B|A)·P(A) / P(B)           σ(x) = 1/(1+e⁻ˣ)     (sigmoid)
f(x) = e^-(x-μ)²/2σ² / σ√2π          ReLU(x) = max(0, x)
H = −Σ yᵢ log(ŷᵢ)   (cross-entropy)  P(yₖ) = eᶻᵏ / Σeᶻʲ  (softmax)
Error = Bias² + Variance + ε           ∂L/∂W = Xᵀ·δ         (backprop)
```

---

## 🎯 Quiz — Three Difficulty Levels

```
  🟢  EASY   ──────────────────────────────────────────────────────
             8 questions · Core concepts only
             Dot products, MSE, sigmoid range, gradient descent basics

  🔵  MEDIUM ──────────────────────────────────────────────────────
             15 questions · Easy + intermediate
             Bayes theorem, chain rule, cross-entropy, activation functions

  🔴  HARD   ──────────────────────────────────────────────────────
             20 questions · Full depth
             KL Divergence, vanishing gradients, L2 regularization,
             tanh derivatives, PCA eigenvalue ordering
```

**Every question includes:**
- ⏱️ Timer — faster completion = higher leaderboard rank
- 💡 Full mathematical explanation after each answer
- 📋 Complete breakdown of correct/wrong at the end
- 🏆 Your live rank shown immediately after submitting

---

## 🏆 Live Leaderboard

```
┌────┬──────────────────┬─────────┬──────────┬────────────────────┐
│ #  │ Name             │ Score   │ Time     │ Progress           │
├────┼──────────────────┼─────────┼──────────┼────────────────────┤
│ 🥇 │ Rahul S.         │ 20/20   │ 04:12    │ ████████████ 100%  │
│ 🥈 │ Priya M.         │ 18/20   │ 05:30    │ ██████████░░  90%  │
│ 🥉 │ Arjun K.         │ 17/20   │ 06:15    │ ██████████░░  85%  │
│  4 │ ...              │  ...    │  ...     │ ...                │
└────┴──────────────────┴─────────┴──────────┴────────────────────┘
       Ranked by score % · Tiebreaker: faster time wins
       Auto-refreshes every 15 seconds
```

---

## 🛠️ Tech Stack

| Layer | Technology | Why |
|-------|-----------|-----|
| **Backend** | Python + Flask | Lightweight, zero config, runs locally instantly |
| **Database** | SQLite3 | Built into Python — no installation, no server |
| **Frontend** | Vanilla HTML/CSS/JS | No frameworks, no build step, runs anywhere |
| **Math Rendering** | MathJax 3 | Beautiful LaTeX formulas rendered in the browser |
| **Charts** | Chart.js 4 | All interactive graphs and real-time visualizations |
| **Fonts** | Syne + Space Mono | Display font + monospace for a technical aesthetic |

> **No React. No npm. No Docker. No `.env` files. No deployment needed.**
> Just Python and a browser.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x → [Download](https://www.python.org/downloads/)
- ⚠️ **Important:** During install, check **"Add Python to PATH"**

### Run in 3 commands

```bash
# Clone
git clone https://github.com/YOUR_USERNAME/techneon-ml-math.git
cd techneon-ml-math/techneon

# Install
pip install flask flask-cors

# Launch
python app.py
```

Then open → **[http://localhost:5000](http://localhost:5000)** 🎉

> **Windows users:** If `python` isn't recognized, use `py app.py` instead.

---

## 📡 API Reference

```
GET   /api/questions?difficulty=easy|medium|hard
      Returns quiz questions filtered by difficulty level

POST  /api/submit
      Body: { "name": "...", "answers": { "1": 1, "2": 0, ... }, "time_sec": 245 }
      Returns: score, percent, rank, per-question explanations

GET   /api/leaderboard
      Returns top 20 scores — sorted by percent DESC, time ASC

GET   /api/analytics
      Returns score distribution + topic stats + question counts
```

<details>
<summary><b>Example: Submit Quiz Response</b></summary>

```json
{
  "name": "Bishal",
  "score": 18,
  "total": 20,
  "percent": 90.0,
  "rank": 2,
  "results": [
    {
      "id": 1,
      "topic": "Linear Algebra",
      "question": "What does the dot product measure?",
      "your_answer": "The angle/similarity between them",
      "correct_ans": "The angle/similarity between them",
      "correct": true,
      "explanation": "The dot product a·b = |a||b|cosθ encodes the cosine of the angle..."
    }
  ]
}
```
</details>

---

## 📸 All Pages

```
  localhost:5000              →   🏠  Math Explainer  (4 topics, 5 demos)
  localhost:5000/quiz         →   🧠  Quiz            (Easy / Medium / Hard)
  localhost:5000/leaderboard  →   🏆  Live Rankings   (auto-refresh 15s)
  localhost:5000/analytics    →   📊  Dashboard       (score & topic stats)
  localhost:5000/present      →   🎤  Demo Guide      (presentation script)
```

---

## 🔭 Future Roadmap

- [ ] Neural network forward-pass visualizer using TensorFlow.js
- [ ] User authentication — track your score history over time
- [ ] Deploy to Render / Railway with persistent database
- [ ] Convolution animation for CNNs
- [ ] Backpropagation step-by-step visualizer
- [ ] Dark / Light theme toggle
- [ ] More Hard difficulty questions

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

<div align="center">

```
╔═══════════════════════════════════════════════╗
║                                               ║
║   "Understanding the math behind ML is what   ║
║    separates good engineers from great ones." ║
║                                               ║
║            Built for  TECHNEON 2026           ║
║                                               ║
╚═══════════════════════════════════════════════╝
```

*Flask · SQLite · Chart.js · MathJax · HTML/CSS/JS*

**[⬆ Back to top](#the-mathematics-behind-machine-learning)**

</div>

