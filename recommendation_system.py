"""
Project: Simple Recommendation System
Author: Monika Jose
Description: A content-based recommendation system that suggests
items based on user preferences using similarity scoring.
"""

# Sample dataset (Movies with genres)
items = {
    "Inception": ["Sci-Fi", "Thriller"],
    "Interstellar": ["Sci-Fi", "Drama"],
    "The Dark Knight": ["Action", "Crime"],
    "Forrest Gump": ["Drama", "Romance"],
    "The Matrix": ["Sci-Fi", "Action"],
    "Titanic": ["Romance", "Drama"],
    "Avengers": ["Action", "Sci-Fi"],
    "La La Land": ["Romance", "Music"]
}

def get_user_preferences():
    print("🎬 Welcome to the Recommendation System!")
    print("Available genres:")
    print("Sci-Fi, Action, Drama, Romance, Thriller, Crime, Music\n")

    preferences = input(
        "Enter your preferred genres (comma-separated): "
    ).title().split(",")

    return [pref.strip() for pref in preferences]

def recommend_items(user_preferences):
    scores = {}

    for item, genres in items.items():
        score = len(set(user_preferences) & set(genres))
        if score > 0:
            scores[item] = score

    return sorted(scores.items(), key=lambda x: x[1], reverse=True)

def main():
    user_preferences = get_user_preferences()
    recommendations = recommend_items(user_preferences)

    print("\n📌 Recommended for You:\n")

    if not recommendations:
        print("Sorry! No recommendations found based on your preferences.")
    else:
        for item, score in recommendations:
            print(f"✔ {item} (Matched Genres: {score})")

    print("\n✨ Thank you for using the Recommendation System!")

# Run the program
main()
