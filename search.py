import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from config import SIMILARITY_THRESHOLD

# Import for Semantic Search
from sentence_transformers import SentenceTransformer, util


# ---- MODEL LOADING ----
def load_semantic_model():
    """
    Loads the SentenceTransformer model.
    This is separated so it can be cached by Streamlit.
    """
    print("Loading semantic model...")
    model = SentenceTransformer("all-MiniLM-L6-v2")
    print("Semantic model loaded.")
    return model


# ---- NORMALIZATION ----
def normalize_text(text):
    """Converts text to lowercase and removes punctuation."""
    return text.lower().translate(str.maketrans("", "", string.punctuation))


# ---- COURSE MATCHING (No changes) ----
def find_course_in_query(query, courses_data):
    """
    Finds the best matching course in the user's query.
    Tries an exact match first, then a fuzzy TF-IDF match.
    """
    query_norm = normalize_text(query)
    course_names = [course["name"] for course in courses_data]
    course_names_norm = [normalize_text(name) for name in course_names]

    # Exact substring match (prioritized)
    for idx, name_norm in enumerate(course_names_norm):
        if name_norm in query_norm:
            return courses_data[idx]

    # Fuzzy match by TF-IDF similarity
    vectorizer = TfidfVectorizer(ngram_range=(1, 2)).fit(
        course_names_norm + [query_norm]
    )
    X = vectorizer.transform(course_names_norm)
    user_vec = vectorizer.transform([query_norm])
    sims = cosine_similarity(user_vec, X).flatten()
    best_idx = sims.argmax()

    # Use the configured similarity threshold
    if sims[best_idx] > SIMILARITY_THRESHOLD:
        return courses_data[best_idx]
    return None


# ---- FAQ RETRIEVAL (UPDATED FOR SEMANTIC SEARCH) ----
def get_best_faq_answer(user_question, faq_data, faq_embeddings, model):
    """
    Finds the best matching FAQ answer using Semantic Search.
    
    It encodes the user's question and compares it against the
    pre-computed embeddings of the (question + answer) corpus.
    """
    
    # 1. Encode the user's question
    user_question_norm = normalize_text(user_question)
    user_vec = model.encode(user_question_norm, convert_to_tensor=True)

    # 2. Compute cosine similarity against all FAQ embeddings
    #    util.cos_sim is much faster for tensor operations
    sims = util.cos_sim(user_vec, faq_embeddings)[0] # Get the first (and only) row

    # 3. Find the best match
    best_idx = sims.argmax()
    best_score = sims[best_idx].item() # .item() converts tensor to float
    
    # 4. Return the original, un-normalized question and answer
    answer = faq_data[best_idx]["answer"]
    matched_q = faq_data[best_idx]["question"]
    
    return answer, matched_q, best_score

