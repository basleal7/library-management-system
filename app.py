from flask import Flask, render_template, request, send_from_directory, redirect, url_for, session
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from data import load_documents, preprocess

app = Flask(__name__)
app.secret_key = "mysecretkey"
# -----------------------------
# Load documents
# -----------------------------
documents = load_documents()

# Prepare corpus
corpus = [preprocess(doc["content"]) for doc in documents]

# TF-IDF
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(corpus)

# -----------------------------
# Route to open PDFs
# -----------------------------
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory('uploads', filename)

# -----------------------------
# Boolean filter
# -----------------------------
def boolean_filter(query, docs):

    query = query.lower().strip()

    # AND
    if " and " in query:

        terms = query.split(" and ")

        return [
            doc for doc in docs
            if all(term in doc["content"].lower() for term in terms)
        ]

    # OR
    elif " or " in query:

        terms = query.split(" or ")

        return [
            doc for doc in docs
            if any(term in doc["content"].lower() for term in terms)
        ]

    # NOT
    elif " not " in query:

        terms = query.split(" not ")

        if len(terms) < 2:
            return docs

        return [
            doc for doc in docs
            if terms[0] in doc["content"].lower()
            and terms[1] not in doc["content"].lower()
        ]

    # Normal search
    else:

     return [

        doc for doc in docs

        if query in doc["content"].lower()
        or query in doc["title"].lower()
        or query in doc["author"].lower()

    ]

# -----------------------------
# Main page
# -----------------------------
# -----------------------------
# Login Page
# -----------------------------
@app.route("/login", methods=["GET", "POST"])
def login():

    error = ""

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        # Simple login
        if username == "boss" and password == "1234":

            session["user"] = username

            return redirect(url_for("index"))

        else:
            error = "Invalid Username or Password"

    return render_template("login.html", error=error)

# -----------------------------
# Logout
# -----------------------------
@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect(url_for("login"))
@app.route("/", methods=["GET", "POST"])
def index():

    if "user" not in session:
        return redirect(url_for("login"))

    results = []
    query = ""
    if request.method == "POST":

        query = request.form["query"]

        filtered_docs = boolean_filter(query, documents)

        if filtered_docs:

            query_vec = vectorizer.transform([preprocess(query)])

            scores = cosine_similarity(
                query_vec,
                tfidf_matrix
            ).flatten()

            for i, doc in enumerate(documents):

                if doc in filtered_docs:

                    results.append({

                        "title": doc["title"],

                        "author": doc["author"],

                        "score": round(scores[i] * 100, 2),

                        "snippet": doc["content"][:150] + "...",

                        "file": doc["title"]

                    })

            # Sort results
            results = sorted(
                results,
                key=lambda x: x["score"],
                reverse=True
            )

    return render_template(
        "index.html",
        results=results,
        query=query
    )

# -----------------------------
# Run app
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5001)