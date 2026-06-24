# Project Report

## Title
**AI Recommendation Logic System**

---

## Objective
The objective of this project is to design and implement a simple,
rule-based recommendation system using Python that suggests relevant
courses to a user based on their stated interests. The system aims to
demonstrate the foundational logic behind real-world recommendation
engines (such as those used by streaming and e-commerce platforms) using
basic data structures and a clear, explainable similarity algorithm,
without relying on external machine learning libraries.

---

## Technologies Used
| Category            | Details                                        |
|----------------------|------------------------------------------------|
| Programming Language | Python 3                                       |
| Data Structures       | Dictionaries, Lists, Sets, Tuples              |
| Core Concepts          | Functions, String Processing, Sorting, Input Validation |
| External Libraries     | None (pure Python standard library only)       |
| Development Style      | Procedural, function-based, PEP-8 compliant    |

---

## Methodology

The project was developed in the following stages:

1. **Dataset Design**
   A dictionary was created to represent a small dataset of courses, where
   each course (key) is mapped to a list of descriptive tags/categories
   (value). This simulates a real-world course catalog tagged by topic.

2. **Input Collection**
   A dedicated function (`get_user_interests`) collects the user's
   interests as a single comma-separated string, then splits and cleans
   it into a list — removing extra whitespace and empty entries.

3. **Similarity Calculation**
   A function (`calculate_similarity`) compares the user's interest list
   against a course's tag list using **set intersection**, applying the
   formula:

   ```
   similarity (%) = (matching_tags / total_user_preferences) * 100
   ```

   Comparison is done case-insensitively so that inputs like `"ai"` and
   `"AI"` are treated identically.

4. **Recommendation Generation**
   A function (`generate_recommendations`) loops through every course in
   the dataset, computes its similarity score, and keeps only the courses
   with a score greater than zero. The results are sorted in descending
   order so the best matches appear first.

5. **Result Display**
   A function (`display_recommendations`) prints the top N recommended
   courses along with their match percentage in a clean, readable format.
   If no courses match, a friendly message is displayed instead of an
   empty result.

6. **Error Handling**
   The program gracefully handles edge cases such as empty input, inputs
   with only commas/spaces, and cases where no course matches the user's
   interests — ensuring the program never crashes on invalid input.

7. **Testing**
   The program was tested with multiple scenarios: normal matching input,
   mixed-case input, empty input, and input with no matching tags — all of
   which produced correct and expected results.

---

## Output

**Sample Run 1 — Normal Match**
```
Enter your interests (comma-separated, e.g., AI, Programming, Design): AI, Programming, Design

Your interests: AI, Programming, Design

================ RECOMMENDED COURSES ================
1. Machine Learning     -> 66.67% match
2. Python Basics        -> 33.33% match
3. Deep Learning        -> 33.33% match
4. Data Science         -> 33.33% match
5. Web Development      -> 33.33% match
=======================================================
```

**Sample Run 2 — No Match Found**
```
Enter your interests (comma-separated, e.g., AI, Programming, Design): Music, Sports

Your interests: Music, Sports

================ RECOMMENDED COURSES ================
Sorry, no matching courses were found for your interests.
Try entering broader or different keywords (e.g., AI, Design, Cloud).
=======================================================
```

**Sample Run 3 — Empty Input**
```
Enter your interests (comma-separated, e.g., AI, Programming, Design):

No valid interests were entered.
Please restart the program and enter at least one interest.
```

---

## Conclusion
The **AI Recommendation Logic System** successfully demonstrates how a
simple, explainable similarity algorithm can be used to build a working
recommendation engine. By comparing user interests with course tags using
set intersection and a percentage-based scoring formula, the system is
able to rank and recommend the most relevant courses to a user.

This project reinforced key Python programming concepts such as function
design, data structure manipulation, sorting algorithms, and defensive
input handling. It also provided practical insight into the logic
underlying real-world recommendation systems used in industry, forming a
strong foundation for future exploration into more advanced techniques
such as cosine similarity, TF-IDF, and collaborative filtering.

---

*Prepared as part of an AI/Python Internship Program.*
