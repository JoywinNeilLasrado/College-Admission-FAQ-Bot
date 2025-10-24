"""
Configuration file for the Streamlit App
Stores constants like URLs and file paths.
"""

# ---- CONFIG ----
COLLEGE_WEBSITE_URL = "https://www.college.edu"
COURSES_PAGE_URL = "https://www.college.edu/courses"

# ---- FILE PATHS ----
FAQ_FILE = "data/faq.json"
COURSES_FILE = "data/courses.json"

# ---- SEARCH ----
# Threshold for fuzzy course name matching
SIMILARITY_THRESHOLD = 0.3

# Threshold for a high-confidence FAQ match (shows direct answer)
FAQ_HIGH_CONFIDENCE_THRESHOLD = 0.8

# Threshold for a low-confidence match (shows "I can't answer")
FAQ_LOW_CONFIDENCE_THRESHOLD = 0.4

# ---- END OF CONFIG ----