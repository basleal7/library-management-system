import os
import nltk
import string
import PyPDF2
from nltk.corpus import stopwords

nltk.download('stopwords')

UPLOAD_FOLDER = "uploads"

stop_words = set(stopwords.words('english'))

# ---------------------------------
# Manual documents
# ---------------------------------
manual_documents = [

    {
        "title": "Artificial Intelligence",
        "author": "John Smith",
        "content": "Artificial intelligence enables machines to simulate human intelligence and solve problems automatically."
        
    },
     {
        "title": "information retrival",
        "author": "basleal",
        "content": "information retrival is the searching and indexing method of information."
        
    },

    {
        "title": "Machine Learning Basics",
        "author": "Sara Lee",
        "content": "Machine learning is a branch of AI that allows systems to learn from data and improve performance.",
        
    },

    {
        "title": "Information Retrieval",
        "author": "Michael Brown",
        "content": "Information retrieval systems use TF IDF cosine similarity indexing and ranking algorithms."
        
    }

]

# ---------------------------------
# Extract text from PDF
# ---------------------------------
def extract_text_from_pdf(file_path):

    text = ""

    try:

        with open(file_path, "rb") as file:

            reader = PyPDF2.PdfReader(file)

            for page in reader.pages:
                text += page.extract_text() or ""

    except:
        pass

    return text

# ---------------------------------
# Load all documents
# ---------------------------------
def load_documents():

    documents = []

    # Add manual documents first
    documents.extend(manual_documents)

    # Add PDFs
    for filename in os.listdir(UPLOAD_FOLDER):

        if filename.endswith(".pdf"):

            path = os.path.join(UPLOAD_FOLDER, filename)

            content = extract_text_from_pdf(path)

            documents.append({

                "title": filename,

                "author": "PDF Document",

                "content": content if content else "No text found"

            })

    return documents

# ---------------------------------
# Preprocessing
# ---------------------------------
def preprocess(text):

    text = text.lower()

    text = text.translate(
        str.maketrans('', '', string.punctuation)
    )

    words = text.split()

    words = [
        w for w in words
        if w not in stop_words
    ]

    return " ".join(words)