# 🎓 Smarter College Admission FAQ Bot

This is a Streamlit web application that serves as an intelligent, semantic-search-powered chatbot for a college's admission and course-related questions.

Unlike simple keyword matching, this bot uses sentence-transformers to understand the meaning (semantics) behind a user's question, allowing it to find relevant answers even if the wording is completely different.

## ✨ Features

* **Semantic FAQ Search**: Understands the intent behind a user's question (e.g., "are there buses for travel?") and matches it to the best answer (e.g., "transportation is available..."), even without matching keywords.
* **Course Information Retrieval**: If a question isn't a strong FAQ match but contains a course name, it provides specific information about that course (description, link).
* **Configurable Thresholds**: Easily adjust the "confidence" needed to provide a direct answer, a "you might be asking..." suggestion, or a fallback message.
* **Modular Codebase**: The project is split into logical modules, making it easy to maintain and extend.
* **Caching for Performance**: Uses Streamlit's caching to load the large semantic model and compute data embeddings only once, ensuring the app is fast and responsive after the initial startup.

## 🚀 Project Structure

The application is modularized to separate concerns:
```
├──  app.py                # The main Streamlit application (UI and logic flow)
├── search.py             # Handles all search logic (semantic FAQ, TF-IDF course)
├── utils.py              # Utility functions (e.g., loading JSON data)
├── config.py             # All configuration (file paths, URLs, thresholds)
├── requirements.txt      # Python dependencies
├── data/
│   ├── faq.json          # Database of FAQ questions and answers
│   └── courses.json      # Database of course information
└── README.md             # This file
```



## 📦 Setup & Installation

1.  Clone the repository (or download the files).
2.  Create a virtual environment (recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3.  Install the required dependencies:
    Make sure you have all the files, including `requirements.txt`, in your project folder.
    ```bash
    pip install -r requirements.txt
    ```

## ▶️ How to Run

1.  Open your terminal in the project's root directory.
2.  Run the following command:
    ```bash
    streamlit run app.py
    ```
3.  Streamlit will open the application in your default web browser.

**Note**: The very first time you run the app, it will take a moment to download the `sentence-transformers` model (e.g., `all-MiniLM-L6-v2`) and compute the embeddings for your data. This is a one-time process. All subsequent startups will be much faster.

## ✏️ How to Customize

This bot is 100% powered by the JSON files in the `data/` folder.

**To add more Q&A:**
Simply open `data/faq.json` and add new objects to the list:

```json
{
  "question": "What are the library hours?",
  "answer": "The main library is open from 8 AM to 10 PM on weekdays."
}
```
To add more courses: Open data/courses.json and add new course objects:

JSON
```
{
  "name": "B.Sc. in Physics",
  "desc": "A 3-year undergraduate program focusing on classical and quantum physics.",
  "url": "[https://www.college.edu/courses/physics](https://www.college.edu/courses/physics)"
}
After saving the .json files, Streamlit will automatically detect the change, clear the cache, and re-compute the embeddings with your new data.
```