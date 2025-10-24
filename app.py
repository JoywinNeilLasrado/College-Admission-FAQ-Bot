import streamlit as st
from config import (
    COLLEGE_WEBSITE_URL,
    COURSES_PAGE_URL,
    FAQ_FILE,
    COURSES_FILE,
    FAQ_HIGH_CONFIDENCE_THRESHOLD,
    FAQ_LOW_CONFIDENCE_THRESHOLD,
)
from utils import load_json
from search import (
    find_course_in_query,
    get_best_faq_answer,
    load_semantic_model, # Import new model loader
    normalize_text, # Import for creating corpus
)

# ---- PAGE CONFIG ----
st.set_page_config(page_title="Smarter College Admission QA", page_icon="🎓")


# ---- DATA & MODEL LOADING (UPDATED) ----

# Use st.cache_resource for things that shouldn't be re-created, like models
@st.cache_resource
def get_model():
    """Loads and caches the semantic model."""
    return load_semantic_model()

# Use st.cache_data for serializable data (JSON, dataframes, embeddings)
@st.cache_data
def load_data_and_embeddings(_model):
    """
    Loads FAQ/Courses and computes the FAQ embeddings.
    
    Depends on the model, so we pass it in to ensure
    Streamlit's cache runs this *after* the model is loaded.
    """
    # 1. Load raw data
    faq_data = load_json(FAQ_FILE)
    courses_data = load_json(COURSES_FILE)

    # 2. Create the combined search corpus (question + answer)
    print("Creating search corpus...")
    search_corpus = []
    for q in faq_data:
        combined_text = (
            f"{normalize_text(q['question'])} {normalize_text(q['answer'])}"
        )
        search_corpus.append(combined_text)
    
    # 3. Compute embeddings for the corpus
    print("Computing embeddings... (This runs only once)")
    faq_embeddings = _model.encode(search_corpus, convert_to_tensor=True)
    print("Embeddings computed and cached.")

    return faq_data, courses_data, faq_embeddings

# Load all our assets on startup
model = get_model()
faq_data, courses_data, faq_embeddings = load_data_and_embeddings(model)


# ---- STREAMLIT UI ----
st.title("Smarter College Admission FAQ Bot 🎓")
st.write(
    "Ask any question about admissions or a specific course. "
    "The bot finds the closest answer using smart search!"
)

# Redirection buttons
st.markdown("---")
col1, col2 = st.columns(2)
with col1:
    st.link_button("Visit College Website", COLLEGE_WEBSITE_URL)
with col2:
    st.link_button("View Courses Offered", COURSES_PAGE_URL)
st.markdown("---")

query = st.text_input("Enter your question:")

if query:
    # --- UPDATED LOGIC ---
    # 1. Always check for an FAQ match first
    #    Now pass the embeddings and model to the function
    answer, matched_q, score = get_best_faq_answer(
        query, faq_data, faq_embeddings, model
    )

    # 2. Check if it's a high-confidence FAQ match
    if score > FAQ_HIGH_CONFIDENCE_THRESHOLD:
        print(
            f"Query: '{query}' | Best Match: '{matched_q}' | Score: {score:.2f} (High-Confidence FAQ Match)"
        )
        st.markdown(f"**Answer:**\n\n{answer}")
    else:
        # 3. If not a strong FAQ, check if it's a course enquiry
        course = find_course_in_query(query, courses_data)
        if course:
            print(f"Query: '{query}' | Match: '{course['name']}' (Course Match)")
            st.markdown(
                f"**Course:** {course['name']}  \n"
                f"{course['desc']}  \n"
                f"[Click here for more details about {course['name']}]({course['url']})"
            )
        # 4. If no course match, check score thresholds
        elif score < FAQ_LOW_CONFIDENCE_THRESHOLD:
            print(
                f"Query: '{query}' | No match found. Score: {score:.2f} (Low-Confidence Fallback)"
            )
            st.write(
                "I can't answer that question at this moment. Visit the college website for more details:"
            )
            st.link_button("Visit College Website", COLLEGE_WEBSITE_URL)
        else:
            # 5. Score is in the middle (between low and high), show "You might be asking"
            print(
                f"Query: '{query}' | Best Match: '{matched_q}' | Score: {score:.2f} (Medium-Confidence FAQ Fallback)"
            )
            st.write("You might be asking this??")
            st.markdown(f"**{matched_q}**")
            st.markdown(f"**Answer:**\n\n{answer}")
    # --- END OF UPDATED LOGIC ---

st.markdown("---")
st.info(
    "Tip: Expand your FAQ and courses by adding more Q/A pairs to "
    f"`{FAQ_FILE}` and `{COURSES_FILE}`!"
)

