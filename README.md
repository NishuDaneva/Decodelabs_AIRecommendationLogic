# 🎬 AI Recommendation System

A simple recommendation system developed in Python as part of DecodeLabs Artificial Intelligence Project 3.

## 📌 About the Project

This project demonstrates a basic recommendation system based on user preferences.

The system takes the user's favourite movie genre or genres as input and matches those preferences with the genres available in a movie dataset.

Based on the matching genre, the system displays relevant movie recommendations.

## 🎯 Project Objectives

- Take user preferences as input
- Process one or multiple favourite genres
- Match user preferences with item attributes
- Generate relevant movie recommendations
- Display the recommended movies
- Handle cases where no matching recommendation is found

## 🧠 Technologies Used

- Python
- Pandas

## 📊 Dataset

The project uses a small custom movie dataset containing movie titles and their genres.

The available genres are:

- Action
- Sci-Fi
- Romance
- Animation
- Horror

Some examples of movies in the dataset include:

- Avengers
- Iron Man
- Batman
- Spider-Man
- Interstellar
- Inception
- The Notebook
- Titanic
- Frozen
- Toy Story
- Conjuring
- Annabelle
- John Wick
- Mission Impossible
- Coco
- Finding Nemo

## ⚙️ Recommendation Process

```text
User Preference
       ↓
Input Genre(s)
       ↓
Process User Input
       ↓
Match Genres with Dataset
       ↓
Find Matching Movies
       ↓
Display Recommendations
```

## 🔍 Recommendation Logic

The system accepts one or multiple movie genres from the user.

For example:

```text
Action
```

or:

```text
Action, Sci-Fi
```

The entered genres are processed and matched with the genres in the movie dataset.

If matching movies are found, the system displays them as recommendations.

If no matching genre is found, the system displays:

```text
No recommendations found.
```

## ▶️ How to Run

### 1. Install the required library

```bash
pip install pandas
```

### 2. Run the program

```bash
python recommendation.py
```

### 3. Enter your favourite genre

For example:

```text
Action, Sci-Fi
```

## 📋 Sample Output

```text
====================================
      AI RECOMMENDATION SYSTEM
====================================

Available Genres:
Action, Sci-Fi, Romance, Animation, Horror

Example Input:
Action
Action, Sci-Fi

Enter your favourite genre(s): Action, Sci-Fi
You entered: Action, Sci-Fi
Genres: ['action', 'sci-fi']

====================================
Recommended Movies:

✔ Avengers
✔ Iron Man
✔ Batman
✔ Spider-Man
✔ Interstellar
✔ Inception
✔ John Wick
✔ Mission Impossible

====================================

Total Recommendations: 8

Thank you for using the AI Recommendation System!
```

## 🚫 No Recommendation Example

If the user enters a genre that is not available in the dataset:

```text
Enter your favourite genre(s): Comedy
You entered: Comedy
Genres: ['comedy']

====================================
No recommendations found.
====================================

Total Recommendations: 0

Thank you for using the AI Recommendation System!
```

## 📸 Demo

Here is the AI Recommendation System running in the terminal:

![AI Recommendation System Demo](recommendation-demo.png)