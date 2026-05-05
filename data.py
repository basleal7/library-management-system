import nltk
import string
from nltk.corpus import stopwords

nltk.download('stopwords')

documents = [
    {
        "title": "AI in Crop Monitoring",
        "author": "bossleal",
        "content": "Artificial intelligence in crop monitoring helps farmers analyze soil health detect diseases and improve productivity using machine learning techniques."
    },
    {
        "title": "Information Retrieval System",
        "author": "bukayo",
        "content": "Information retrieval systems help users find relevant documents using indexing tokenization stopword removal stemming TF IDF and cosine similarity ranking."
    },
    {
        "title": "Machine Learning Basics",
        "author": "John Smith",
        "content": "Machine learning is a subset of artificial intelligence that enables systems to learn from data and improve performance without being explicitly programmed."
    },
    {
        "title": "Deep Learning Applications",
        "author": "Sara Lee",
        "content": "Deep learning uses neural networks with many layers to solve complex problems such as image recognition speech processing and natural language understanding."
    },
    {
        "title": "Natural Language Processing",
        "author": "Michael Brown",
        "content": "Natural language processing allows computers to understand interpret and generate human language using techniques such as tokenization parsing and sentiment analysis."
    },
    {
        "title": "Database Management Systems",
        "author": "David Kim",
        "content": "Database systems store organize and manage data efficiently using SQL queries indexing and transaction management."
    },
    {
        "title": "Cloud Computing Overview",
        "author": "Anna White",
        "content": "Cloud computing provides on demand access to computing resources such as servers storage and applications over the internet."
    },
    {
        "title": "Big Data Analytics",
        "author": "James Wilson",
        "content": "Big data analytics involves processing and analyzing large datasets to discover patterns trends and useful information."
    },
    {
        "title": "Cybersecurity Fundamentals",
        "author": "Chris Evans",
        "content": "Cybersecurity protects systems networks and data from cyber attacks using encryption authentication and firewalls."
    },
    {
        "title": "Data Mining Techniques",
        "author": "Emily Davis",
        "content": "Data mining extracts useful information from large datasets using classification clustering and association rules."
    },
    {
        "title": "Web Development Basics",
        "author": "Robert King",
        "content": "Web development involves building websites using HTML CSS JavaScript and backend technologies like Python and databases."
    },
    {
        "title": "Mobile App Development",
        "author": "Linda Green",
        "content": "Mobile applications are developed for smartphones using frameworks such as Flutter Android and iOS technologies."
    },
    {
        "title": "Artificial Intelligence Overview",
        "author": "Daniel Scott",
        "content": "Artificial intelligence simulates human intelligence in machines enabling them to perform tasks like decision making and problem solving."
    },
    {
        "title": "Computer Vision",
        "author": "Sophia Turner",
        "content": "Computer vision enables machines to interpret visual data from images and videos using deep learning and image processing techniques."
    },
    {
        "title": "Neural Networks Explained",
        "author": "Kevin Harris",
        "content": "Neural networks are computational models inspired by the human brain used in deep learning for classification and prediction tasks."
    },
    {
        "title": "Search Engine Architecture",
        "author": "Laura Adams",
        "content": "Search engines use crawling indexing and ranking algorithms to retrieve relevant documents from large collections."
    },
    {
        "title": "TF IDF Explained",
        "author": "Brian Clark",
        "content": "TF IDF measures the importance of words in documents by combining term frequency and inverse document frequency."
    },
    {
        "title": "Cosine Similarity",
        "author": "Nancy Hall",
        "content": "Cosine similarity measures similarity between vectors by calculating the cosine of the angle between them."
    },
    {
        "title": "Data Structures",
        "author": "Mark Allen",
        "content": "Data structures such as arrays linked lists stacks and trees are used to store and organize data efficiently."
    },
    {
        "title": "Algorithms Basics",
        "author": "Steven Young",
        "content": "Algorithms are step by step procedures for solving problems efficiently in computer science."
    },
    {
        "title": "Operating Systems",
        "author": "George Hill",
        "content": "Operating systems manage hardware resources provide services for programs and ensure system stability and security."
    },
    {
        "title": "Software Engineering",
        "author": "Paul Walker",
        "content": "Software engineering involves designing developing testing and maintaining software systems using structured methodologies."
    },
    {
        "title": "Human Computer Interaction",
        "author": "Olivia Moore",
        "content": "Human computer interaction studies how users interact with computers to design user friendly interfaces."
    },
    {
        "title": "Distributed Systems",
        "author": "Henry Baker",
        "content": "Distributed systems consist of multiple computers working together to achieve a common goal."
    },
    {
        "title": "Parallel Computing",
        "author": "Jason Lee",
        "content": "Parallel computing uses multiple processors to perform computations faster and solve complex problems."
    },
    {
        "title": "Blockchain Technology",
        "author": "Ethan Wright",
        "content": "Blockchain is a decentralized technology that ensures secure and transparent transactions using cryptography."
    },
    {
        "title": "Internet of Things",
        "author": "Grace Hall",
        "content": "IoT connects physical devices to the internet enabling them to collect and exchange data."
    },
    {
        "title": "Smart Agriculture",
        "author": "Abel Tesfaye",
        "content": "Smart agriculture uses sensors drones and AI to optimize farming processes and increase crop yield."
    },
    {
        "title": "E Learning Systems",
        "author": "Martha Jones",
        "content": "E learning systems provide online education platforms with interactive content and remote accessibility."
    },
    {
        "title": "Recommendation Systems",
        "author": "Peter Scott",
        "content": "Recommendation systems suggest products or content to users based on their preferences and behavior."
    }
]

stop_words = set(stopwords.words('english'))

def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)