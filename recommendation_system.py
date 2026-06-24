"""
==========================================================
 AI RECOMMENDATION LOGIC SYSTEM
==========================================================
Project   : AI Recommendation Logic System (Internship Project)
Author    : [Harshita Vishwakarma]
Purpose   : Recommend the most relevant courses to a user based
            on their interests, using a simple tag-matching
            similarity algorithm.

Description:
This program takes a list of user interests as input, compares
them against a dataset of courses (each tagged with categories),
calculates a "match percentage" for every course, and displays
the top recommendations sorted from highest to lowest match.

This is a beginner-friendly, rule-based recommendation system
(no external ML libraries are required), making it ideal for
demonstrating core recommendation logic concepts.
==========================================================
"""

# ----------------------------------------------------------
# SECTION 1: DATASET
# ----------------------------------------------------------
# A simple dictionary-based dataset.
# Key   -> Course name
# Value -> List of tags/categories associated with that course
courses = {
    "Python Basics": ["Programming", "Beginner"],
    "Machine Learning": ["AI", "Programming"],
    "Deep Learning": ["AI", "Advanced"],
    "Data Science": ["AI", "Data"],
    "Web Development": ["Programming", "Web"],
    "UI/UX Design": ["Design", "Creative"],
    "Cloud Computing": ["Cloud", "Technology"],
}


# ----------------------------------------------------------
# SECTION 2: INPUT HANDLING
# ----------------------------------------------------------
def get_user_interests():
    """
    Prompt the user to enter their interests as comma-separated values.
    Cleans the input by:
      - splitting on commas
      - removing extra spaces
      - removing empty entries
    The original capitalization is kept for display purposes; the actual
    matching against course tags is done case-insensitively elsewhere.

    Returns:
        list[str]: A clean list of user interests.
                    Returns an empty list if input is invalid/empty.
    """
    raw_input = input(
        "Enter your interests (comma-separated, e.g., AI, Programming, Design): "
    )

    # Handle completely empty input
    if not raw_input or not raw_input.strip():
        return []

    # Split the raw string by commas
    split_interests = raw_input.split(",")

    # Clean each interest: strip whitespace and ignore empty strings
    cleaned_interests = [
        interest.strip() for interest in split_interests if interest.strip()
    ]

    return cleaned_interests


# ----------------------------------------------------------
# SECTION 3: SIMILARITY CALCULATION
# ----------------------------------------------------------
def calculate_similarity(user_interests, course_tags):
    """
    Calculate how closely a course matches the user's interests.

    Formula:
        similarity = (matching_tags / total_user_preferences) * 100

    Args:
        user_interests (list[str]): Cleaned list of user interests.
        course_tags (list[str]): Tags associated with a specific course.

    Returns:
        float: Similarity percentage rounded to 2 decimal places.
    """
    if not user_interests:
        return 0.0

    # Convert both lists to lowercase sets so comparison is case-insensitive
    # (e.g., "ai", "AI", and "Ai" are all treated as the same interest)
    user_set = set(interest.lower() for interest in user_interests)
    tag_set = set(tag.lower() for tag in course_tags)

    # Find tags that exist in BOTH the user's interests and the course tags
    matching_tags = user_set.intersection(tag_set)

    # Apply the similarity formula
    similarity = (len(matching_tags) / len(user_interests)) * 100

    return round(similarity, 2)


# ----------------------------------------------------------
# SECTION 4: GENERATE RECOMMENDATIONS
# ----------------------------------------------------------
def generate_recommendations(user_interests, course_data):
    """
    Compare user interests against every course in the dataset
    and build a list of recommendations with their match scores.

    Args:
        user_interests (list[str]): Cleaned list of user interests.
        course_data (dict): Dataset of courses and their tags.

    Returns:
        list[tuple]: List of (course_name, similarity_score) tuples,
                     sorted from highest to lowest score.
                     Only courses with a score > 0 are included.
    """
    recommendations = []

    # Loop through every course in the dataset
    for course_name, tags in course_data.items():
        score = calculate_similarity(user_interests, tags)

        # Only keep courses that have at least one matching tag
        if score > 0:
            recommendations.append((course_name, score))

    # Sort recommendations by score in descending order (highest first)
    # The lambda tells sort() to sort by the second item in each tuple (the score)
    recommendations.sort(key=lambda item: item[1], reverse=True)

    return recommendations


# ----------------------------------------------------------
# SECTION 5: DISPLAY RESULTS
# ----------------------------------------------------------
def display_recommendations(recommendations, top_n=5):
    """
    Display the top N recommendations in a clean, readable format.

    Args:
        recommendations (list[tuple]): Sorted list of (course, score) tuples.
        top_n (int): Maximum number of recommendations to display.
    """
    print("\n================ RECOMMENDED COURSES ================")

    # If no courses matched, show a friendly message instead of an empty list
    if not recommendations:
        print("Sorry, no matching courses were found for your interests.")
        print("Try entering broader or different keywords (e.g., AI, Design, Cloud).")
        print("=======================================================\n")
        return

    # Display only the top N recommendations
    for rank, (course_name, score) in enumerate(recommendations[:top_n], start=1):
        print(f"{rank}. {course_name:<20} -> {score}% match")

    print("=======================================================\n")


# ----------------------------------------------------------
# SECTION 6: MAIN PROGRAM (Entry Point)
# ----------------------------------------------------------
def main():
    """
    Main function that runs the recommendation system end-to-end:
    1. Collect user interests
    2. Validate input
    3. Generate recommendations
    4. Display results
    """
    print("=========================================")
    print("   AI RECOMMENDATION LOGIC SYSTEM")
    print("=========================================")

    # Step 1: Get cleaned user interests
    user_interests = get_user_interests()

    # Step 2: Handle invalid/empty input gracefully
    if not user_interests:
        print("\nNo valid interests were entered.")
        print("Please restart the program and enter at least one interest.")
        return

    print(f"\nYour interests: {', '.join(user_interests)}")

    # Step 3: Generate recommendations based on similarity scores
    recommendations = generate_recommendations(user_interests, courses)

    # Step 4: Display the results to the user
    display_recommendations(recommendations, top_n=5)


# ----------------------------------------------------------
# PROGRAM ENTRY POINT
# ----------------------------------------------------------
# This ensures main() only runs when the script is executed directly,
# not when it is imported as a module into another file.
if __name__ == "__main__":
    main()
