from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from data import documents, preprocess

app = Flask(__name__)

# Prepare corpus
corpus = [preprocess(doc["content"]) for doc in documents]

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(corpus)

# Boolean filter
def boolean_filter(query, docs):
    query = query.lower()

    if "and" in query:
        terms = query.split("and")
        return [doc for doc in docs if all(t.strip() in doc["content"].lower() for t in terms)]

    elif "or" in query:
        terms = query.split("or")
        return [doc for doc in docs if any(t.strip() in doc["content"].lower() for t in terms)]

    elif "not" in query:
        terms = query.split("not")
        return [doc for doc in docs if terms[0].strip() in doc["content"].lower() and terms[1].strip() not in doc["content"].lower()]

    return docs

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    query = ""

    if request.method == "POST":
        query = request.form["query"]

        filtered_docs = boolean_filter(query, documents)

        if filtered_docs:
            query_vec = vectorizer.transform([preprocess(query)])
            scores = cosine_similarity(query_vec, tfidf_matrix).flatten()

            for i, doc in enumerate(documents):
                if doc in filtered_docs:
                    results.append({
                        "title": doc["title"],
                        "author": doc["author"],
                        "score": round(scores[i] * 100, 2),
                        "snippet": doc["content"][:120] + "...",
                    })

            results = sorted(results, key=lambda x: x["score"], reverse=True)

    return render_template("index.html", results=results, query=query)

if __name__ == "__main__":
    app.run(debug=True)