from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

DB = "leaderboard.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS scores (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            name      TEXT    NOT NULL,
            score     INTEGER NOT NULL,
            total     INTEGER NOT NULL,
            percent   REAL    NOT NULL,
            time_sec  INTEGER NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

init_db()

QUESTIONS = [
    {
        "id": 1, "topic": "Linear Algebra", "difficulty": "Easy",
        "question": "What does the dot product of two vectors measure?",
        "options": ["Their sum", "The angle/similarity between them", "Their cross product", "Their magnitudes only"],
        "answer": 1,
        "explanation": "The dot product a·b = |a||b|cosθ — it encodes the cosine of the angle, measuring similarity. This is used in cosine similarity for recommendation systems."
    },
    {
        "id": 2, "topic": "Linear Algebra", "difficulty": "Easy",
        "question": "In a neural network layer Y = XW + b, what does W represent?",
        "options": ["The loss function", "The weight matrix", "The bias vector", "The activation function"],
        "answer": 1,
        "explanation": "W is the weight matrix. Each neuron connection has a weight. XW applies a linear transformation — rotating and scaling data in feature space."
    },
    {
        "id": 3, "topic": "Linear Algebra", "difficulty": "Medium",
        "question": "Eigenvalues and eigenvectors are primarily used in ML for:",
        "options": ["Gradient computation", "Loss minimization", "PCA dimensionality reduction", "Data normalization"],
        "answer": 2,
        "explanation": "PCA computes eigenvectors of the covariance matrix. These are the directions of maximum variance — the 'principal components' that capture the most information."
    },
    {
        "id": 4, "topic": "Calculus", "difficulty": "Easy",
        "question": "What is the purpose of gradient descent in ML?",
        "options": ["To increase model complexity", "To minimize the loss function", "To normalize input data", "To compute eigenvalues"],
        "answer": 1,
        "explanation": "Gradient descent updates weights as θ := θ - α·∂J/∂θ. Moving opposite to the gradient (downhill on the loss surface) reduces prediction error step by step."
    },
    {
        "id": 5, "topic": "Calculus", "difficulty": "Easy",
        "question": "In gradient descent, what does the learning rate α control?",
        "options": ["Number of layers", "Step size during weight update", "Number of training epochs", "Size of the dataset"],
        "answer": 1,
        "explanation": "α controls how big each step is. Too large → overshoots the minimum. Too small → very slow convergence. It's one of the most critical hyperparameters."
    },
    {
        "id": 6, "topic": "Calculus", "difficulty": "Medium",
        "question": "Backpropagation uses which calculus rule to compute gradients through layers?",
        "options": ["Product Rule", "Quotient Rule", "Chain Rule", "L'Hôpital's Rule"],
        "answer": 2,
        "explanation": "Chain rule: ∂L/∂w = ∂L/∂a · ∂a/∂z · ∂z/∂w. Gradients chain backwards through each layer. Without the chain rule, training deep networks would be impossible."
    },
    {
        "id": 7, "topic": "Probability", "difficulty": "Medium",
        "question": "Bayes' theorem states P(A|B) equals:",
        "options": ["P(A) · P(B)", "P(B|A)·P(A) / P(B)", "P(A) / P(B)", "P(A+B) / P(B)"],
        "answer": 1,
        "explanation": "P(A|B) = P(B|A)·P(A)/P(B). This lets us update our belief in A given new evidence B — the foundation of Bayesian classifiers and probabilistic ML."
    },
    {
        "id": 8, "topic": "Probability", "difficulty": "Easy",
        "question": "Cross-entropy loss is primarily used for which type of ML problem?",
        "options": ["Regression", "Clustering", "Classification", "Dimensionality Reduction"],
        "answer": 2,
        "explanation": "Cross-entropy H = -Σ y·log(ŷ) measures the difference between true labels and predicted probabilities, penalizing confident wrong predictions very heavily."
    },
    {
        "id": 9, "topic": "Probability", "difficulty": "Medium",
        "question": "In a Gaussian distribution N(μ, σ²), what does σ (sigma) represent?",
        "options": ["The mean", "The standard deviation (spread)", "The peak value", "The total area"],
        "answer": 1,
        "explanation": "σ is the standard deviation — it controls the width/spread of the bell curve. Larger σ = flatter curve. Smaller σ = taller, narrower peak around the mean μ."
    },
    {
        "id": 10, "topic": "Activation Functions", "difficulty": "Easy",
        "question": "Why do neural networks need non-linear activation functions?",
        "options": ["To speed up matrix multiplication", "To introduce non-linearity so networks can learn complex patterns", "To reduce overfitting", "To normalize gradients"],
        "answer": 1,
        "explanation": "Without non-linear activations, 100 linear layers = 1 linear layer (just matrix composition). Non-linearity lets networks learn complex, curved decision boundaries."
    },
    {
        "id": 11, "topic": "Activation Functions", "difficulty": "Easy",
        "question": "The sigmoid function σ(x) = 1/(1+e^-x) outputs values in which range?",
        "options": ["(-∞, +∞)", "(-1, 1)", "(0, 1)", "(-1, 0)"],
        "answer": 2,
        "explanation": "Sigmoid squashes any real number to (0,1), making output interpretable as a probability. Used in binary classification output layers and logistic regression."
    },
    {
        "id": 12, "topic": "Activation Functions", "difficulty": "Medium",
        "question": "What is the main advantage of ReLU over Sigmoid in deep networks?",
        "options": ["ReLU outputs probabilities", "ReLU avoids the vanishing gradient problem", "ReLU is differentiable everywhere", "ReLU is always bounded"],
        "answer": 1,
        "explanation": "Sigmoid gradients vanish near 0 and 1 (≈0), killing learning in deep layers. ReLU(x)=max(0,x) has gradient=1 for positive values — gradients flow freely, enabling deep learning."
    },
    {
        "id": 13, "topic": "ML Algorithms", "difficulty": "Easy",
        "question": "The cost function J(θ) = (1/2m)Σ(ŷ-y)² used in linear regression is called:",
        "options": ["Cross-Entropy Loss", "Hinge Loss", "Mean Squared Error", "KL Divergence"],
        "answer": 2,
        "explanation": "MSE averages squared differences between predictions and truth. Squaring penalizes large errors heavily and makes the function smooth and differentiable for gradient descent."
    },
    {
        "id": 14, "topic": "ML Algorithms", "difficulty": "Medium",
        "question": "The softmax function at a neural network's output layer converts raw scores to:",
        "options": ["Binary 0 or 1 values", "Negative numbers only", "A probability distribution summing to 1", "Raw loss values"],
        "answer": 2,
        "explanation": "softmax(zₖ) = e^zₖ / Σe^zⱼ. Each output becomes a probability (0 to 1), all summing to exactly 1. Used for multi-class classification like digit or image recognition."
    },
    {
        "id": 15, "topic": "ML Algorithms", "difficulty": "Hard",
        "question": "The bias-variance tradeoff correctly states:",
        "options": ["High bias means overfitting", "High variance means underfitting", "High bias = underfitting, High variance = overfitting", "Bias and variance are unrelated to model complexity"],
        "answer": 2,
        "explanation": "Error = Bias² + Variance + Noise. Simple models underfit (high bias). Complex models overfit (high variance). The sweet spot generalizes well to unseen data."
    },
    # ── Hard Bonus Questions ──
    {
        "id": 16, "topic": "Linear Algebra", "difficulty": "Hard",
        "question": "In PCA, the principal components are ordered by:",
        "options": ["Alphabetical order of features", "Descending eigenvalue magnitude", "Ascending eigenvalue magnitude", "Random order"],
        "answer": 1,
        "explanation": "Principal components are sorted by their eigenvalues in descending order. The first PC explains the most variance, the second explains the next most, and so on."
    },
    {
        "id": 17, "topic": "Calculus", "difficulty": "Hard",
        "question": "What problem does the vanishing gradient problem cause in deep networks?",
        "options": ["Too fast learning", "Early layers stop learning because gradients become near zero", "Overfitting in output layers", "Loss function becomes negative"],
        "answer": 1,
        "explanation": "As gradients propagate backwards, repeated multiplication of small values (sigmoid derivatives ≈ 0.25) makes them vanishingly small. Early layers receive almost no learning signal."
    },
    {
        "id": 18, "topic": "Probability", "difficulty": "Hard",
        "question": "KL Divergence D_KL(P||Q) measures:",
        "options": ["The mean of two distributions", "How different distribution Q is from reference distribution P", "The variance of P", "The entropy of P alone"],
        "answer": 1,
        "explanation": "KL Divergence = Σ P(x)·log(P(x)/Q(x)). It measures information lost when Q is used to approximate P. Used in VAEs, policy gradients, and information-theoretic ML."
    },
    {
        "id": 19, "topic": "ML Algorithms", "difficulty": "Hard",
        "question": "L2 regularization (Ridge) adds which term to the loss function?",
        "options": ["λ·Σ|wᵢ|", "λ·Σwᵢ²", "λ·max(wᵢ)", "λ·Σlog(wᵢ)"],
        "answer": 1,
        "explanation": "Ridge adds λ·Σwᵢ² to the loss. This penalizes large weights quadratically, shrinking them toward zero but rarely to exactly zero. It prevents overfitting by constraining model complexity."
    },
    {
        "id": 20, "topic": "Activation Functions", "difficulty": "Hard",
        "question": "The derivative of tanh(x) expressed in terms of tanh is:",
        "options": ["1 + tanh²(x)", "tanh(x)·(1-tanh(x))", "1 - tanh²(x)", "2·tanh(x)"],
        "answer": 2,
        "explanation": "d/dx tanh(x) = sech²(x) = 1 - tanh²(x). This elegant form means we can compute the derivative using the already-computed forward pass value — efficient for backpropagation."
    }
]

EASY_IDS   = [q["id"] for q in QUESTIONS if q["difficulty"] == "Easy"]
MEDIUM_IDS = [q["id"] for q in QUESTIONS if q["difficulty"] == "Easy" or q["difficulty"] == "Medium"]
HARD_IDS   = [q["id"] for q in QUESTIONS]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/quiz')
def quiz():
    return render_template('quiz.html')

@app.route('/analytics')
def analytics_page():
    return render_template('analytics.html')

@app.route('/present')
def present_page():
    return render_template('present.html')

@app.route('/leaderboard')
def leaderboard_page():
    return render_template('leaderboard.html')

@app.route('/api/questions')
def get_questions():
    difficulty = request.args.get('difficulty', 'medium').lower()
    if difficulty == 'easy':
        pool = [q for q in QUESTIONS if q["difficulty"] == "Easy"]
    elif difficulty == 'hard':
        pool = QUESTIONS
    else:
        pool = [q for q in QUESTIONS if q["difficulty"] in ("Easy","Medium")]
    result = [{"id":q["id"],"topic":q["topic"],"difficulty":q["difficulty"],"question":q["question"],"options":q["options"]} for q in pool]
    return jsonify(result)

@app.route('/api/analytics')
def get_analytics():
    conn = sqlite3.connect(DB)
    c    = conn.cursor()
    c.execute("SELECT COUNT(*), AVG(percent), AVG(time_sec) FROM scores")
    row = c.fetchone()
    total_attempts = row[0] or 0
    avg_score      = round(row[1] or 0, 1)
    avg_time       = int(row[2] or 0)
    c.execute("""SELECT
        SUM(CASE WHEN percent>=90 THEN 1 ELSE 0 END),
        SUM(CASE WHEN percent>=70 AND percent<90 THEN 1 ELSE 0 END),
        SUM(CASE WHEN percent>=50 AND percent<70 THEN 1 ELSE 0 END),
        SUM(CASE WHEN percent<50 THEN 1 ELSE 0 END) FROM scores""")
    dist = c.fetchone()
    topic_stats = {}
    for q in QUESTIONS:
        t = q["topic"]
        if t not in topic_stats:
            topic_stats[t] = {"topic":t,"total":0,"easy":0,"medium":0,"hard":0}
        topic_stats[t][q["difficulty"].lower()] += 1
        topic_stats[t]["total"] += 1
    return jsonify({
        "total_attempts": total_attempts,
        "avg_score": avg_score,
        "avg_time": avg_time,
        "score_distribution": {"excellent":dist[0] or 0,"good":dist[1] or 0,"average":dist[2] or 0,"needs_work":dist[3] or 0},
        "topics": list(topic_stats.values()),
        "question_count": len(QUESTIONS)
    })

@app.route('/api/submit', methods=['POST'])
def submit_answers():
    data     = request.json
    name     = data.get('name', 'Anonymous').strip()[:30]
    answers  = data.get('answers', {})
    time_sec = int(data.get('time_sec', 0))

    if not name:
        return jsonify({"error": "Name required"}), 400

    score   = 0
    results = []
    for q in QUESTIONS:
        qid     = str(q['id'])
        given   = answers.get(qid, -1)
        correct = (given == q['answer'])
        if correct:
            score += 1
        results.append({
            "id":          q['id'],
            "topic":       q['topic'],
            "question":    q['question'],
            "your_answer": q['options'][given] if 0 <= given < len(q['options']) else "Not answered",
            "correct_ans": q['options'][q['answer']],
            "correct":     correct,
            "explanation": q['explanation']
        })

    total   = len(QUESTIONS)
    percent = round((score / total) * 100, 1)

    conn = sqlite3.connect(DB)
    c    = conn.cursor()
    c.execute("INSERT INTO scores (name, score, total, percent, time_sec) VALUES (?,?,?,?,?)",
              (name, score, total, percent, time_sec))
    conn.commit()
    c.execute("SELECT COUNT(*) FROM scores WHERE percent > ? OR (percent = ? AND time_sec < ?)",
              (percent, percent, time_sec))
    rank = c.fetchone()[0] + 1
    conn.close()

    return jsonify({"name": name, "score": score, "total": total,
                    "percent": percent, "rank": rank, "results": results})

@app.route('/api/leaderboard')
def get_leaderboard():
    conn = sqlite3.connect(DB)
    c    = conn.cursor()
    c.execute("""
        SELECT name, score, total, percent, time_sec,
               strftime('%d %b %Y %H:%M', timestamp) as dt
        FROM scores ORDER BY percent DESC, time_sec ASC LIMIT 20
    """)
    rows  = c.fetchall()
    conn.close()
    board = [{"rank": i+1, "name": r[0], "score": r[1], "total": r[2],
              "percent": r[3], "time_sec": r[4], "date": r[5]}
             for i, r in enumerate(rows)]
    return jsonify(board)

if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    print("\n🚀  Techneon ML Math — running!\n")
    app.run(host="0.0.0.0", port=port)