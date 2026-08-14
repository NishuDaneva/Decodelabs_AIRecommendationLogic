import pandas as pd

# ----------------------------
# Dataset
# ----------------------------

data = {
    "Item": [
        "Avengers",
        "Iron Man",
        "Batman",
        "Spider-Man",
        "Interstellar",
        "Inception",
        "The Notebook",
        "Titanic",
        "Frozen",
        "Toy Story",
        "Conjuring",
        "Annabelle",
        "John Wick",
        "Mission Impossible",
        "Coco",
        "Finding Nemo"
    ],

    "Genre": [
        "Action",
        "Action",
        "Action",
        "Action",
        "Sci-Fi",
        "Sci-Fi",
        "Romance",
        "Romance",
        "Animation",
        "Animation",
        "Horror",
        "Horror",
        "Action",
        "Action",
        "Animation",
        "Animation"
    ]
}

df = pd.DataFrame(data)


# ----------------------------
# Program Header
# ----------------------------

print("====================================")
print("      AI RECOMMENDATION SYSTEM")
print("====================================")


# ----------------------------
# Available Genres
# ----------------------------

print("\nAvailable Genres:")
print(", ".join(df["Genre"].unique()))


print("\nExample Input:")
print("Action")
print("Action, Sci-Fi")


# ----------------------------
# User Input
# ----------------------------

user_input = input("\nEnter your favourite genre(s): ")

print("You entered:", user_input)

genres = [genre.strip().lower() for genre in user_input.split(",")]

print("Genres:", genres)


# ----------------------------
# Recommendation Logic
# ----------------------------

recommendation = df[
    df["Genre"].str.lower().isin(genres)
]


# ----------------------------
# Output
# ----------------------------

print("\n====================================")

if len(recommendation) == 0:
    print("No recommendations found.")
else:
    print("Recommended Movies:\n")

    for movie in recommendation["Item"]:
        print("✔", movie)

print("====================================")


# ----------------------------
# Recommendation Count
# ----------------------------

print("\nTotal Recommendations:", len(recommendation))


# ----------------------------
# Thank You Message
# ----------------------------

print("\nThank you for using the AI Recommendation System!")