# AI Recommendation Logic System

A beginner-friendly, rule-based **AI recommendation system** built in Python.
It takes a user's interests as input, compares them against a dataset of
courses (each tagged with categories), and recommends the most relevant
courses ranked by a calculated match percentage.

This project was built as part of an internship submission to demonstrate
core recommendation logic concepts — without relying on external machine
learning libraries.

---

## 📌 Project Overview

Recommendation systems are everywhere — from Netflix suggesting movies to
Amazon suggesting products. This project implements a simplified version of
that idea using **tag-based similarity matching**.

The system:
1. Asks the user to enter their interests (comma-separated).
2. Cleans and validates the input.
3. Compares the interests against a dataset of courses and their tags.
4. Calculates a similarity (match) percentage for each course.
5. Sorts and displays the top matching courses.
6. Gracefully handles invalid or empty input, and cases with no matches.

---

## 🗂️ Project Structure

```
├── recommendation_system.py   # Main Python source code
├── README.md                  # Project documentation (this file)
└── Project_Report.md          # Formal internship project report
```

---

## ⚙️ How It Works (Algorithm)

The core logic is based on **set intersection / tag matching**:

```
similarity (%) = (matching_tags / total_user_preferences) * 100
```

- `matching_tags` = number of tags that are common between the user's
  interests and a specific course's tags.
- `total_user_preferences` = total number of interests entered by the user.

**Step-by-step:**
1. User interests are split, trimmed, and cleaned into a list.
2. For each course in the dataset, the program converts both the user's
   interests and the course's tags into lowercase sets (for case-insensitive
   comparison).
3. It finds the intersection (common tags) between the two sets.
4. It applies the formula above to compute a percentage score.
5. Courses with a score greater than 0 are added to a recommendations list.
6. The list is sorted in descending order using Python's `sort()` with a
   custom key (`lambda item: item[1]`).
7. The top N (default 5) results are displayed with their match percentage.

This approach is similar in spirit to **content-based filtering**, a
foundational technique used in real-world recommendation engines.

---

## 🧰 Technologies Used

- **Language:** Python 3
- **Libraries:** Only Python's built-in features (no external dependencies)
- **Concepts used:** Dictionaries, Lists, Sets, Functions, Sorting, String
  manipulation, Input validation

---

## ▶️ How to Run

1. Make sure Python 3 is installed on your system.
2. Save `recommendation_system.py` to a folder.
3. Open a terminal in that folder and run:

```bash
python recommendation_system.py
```

4. Enter your interests when prompted, separated by commas:

```
Enter your interests (comma-separated, e.g., AI, Programming, Design): AI, Programming
```

---

## 💻 Sample Input & Output

**Sample Input:**
```
Enter your interests (comma-separated, e.g., AI, Programming, Design): AI, Programming, Design
```

**Sample Output:**
```
=========================================
   AI RECOMMENDATION LOGIC SYSTEM
=========================================
Your interests: AI, Programming, Design

================ RECOMMENDED COURSES ================
1. Machine Learning     -> 66.67% match
2. Python Basics        -> 33.33% match
3. Deep Learning        -> 33.33% match
4. Data Science         -> 33.33% match
5. Web Development      -> 33.33% match
=======================================================
```

**Sample Input (no match case):**
```
Enter your interests (comma-separated, e.g., AI, Programming, Design): Music, Sports
```

**Sample Output:**
```
================ RECOMMENDED COURSES ================
Sorry, no matching courses were found for your interests.
Try entering broader or different keywords (e.g., AI, Design, Cloud).
=======================================================
```

---

## 🛡️ Input Validation Handled

- Empty input (just pressing Enter) → friendly error message, program exits cleanly.
- Extra spaces or commas (e.g., `" AI ,, Programming ,"`) → automatically cleaned.
- Mixed letter casing (e.g., `"ai"`, `"AI"`, `"Ai"`) → treated as the same interest.
- No matching courses found → friendly message instead of a blank screen.

---

## 🚀 Future Enhancements

- Load the course dataset from an external file (CSV/JSON/database) instead
  of a hard-coded dictionary, so it can scale to thousands of courses.
- Add weighted tags (some tags matter more than others) for smarter scoring.
- Use real ML/NLP techniques such as **TF-IDF** or **cosine similarity** on
  course descriptions for more nuanced matching.
- Build a simple web interface (using Flask/Streamlit) so users can interact
  with the recommender through a browser instead of the command line.
- Add a feedback loop where users rate recommendations, enabling the system
  to learn and personalize results over time (collaborative filtering).
- Support multiple recommendation categories (courses, books, jobs, etc.) in
  one unified system.

---

## 👤 Author

Internship Project — AI Recommendation Logic System
Submitted as part of an AI/Python internship program.
