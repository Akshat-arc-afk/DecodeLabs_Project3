# AI Movie Recommendation System 🎬

## Project 3: AI Recommendation Logic

## Introduction

This project is a simple AI-based Movie Recommendation System developed using Python and Machine Learning concepts. The goal of the system is to recommend movies according to the user's interests and preferences.

Unlike a rule-based system that gives fixed responses, a recommendation system analyzes the relationship between user preferences and available items. It uses content-based filtering to identify similarities between the user's input and movie descriptions, then suggests the most relevant movies.

This project demonstrates important Artificial Intelligence concepts such as pattern matching, feature extraction, vector representation, similarity calculation, and ranking. It follows the core idea of AI Recommendation Logic, where user preferences are matched with item attributes to generate personalized recommendations.

---

# Project Objective

The main objectives of this project are:

* Take user interests as input.
* Process and understand textual information.
* Compare user preferences with movie characteristics.
* Calculate similarity scores between users and movies.
* Rank movies based on similarity.
* Display the most relevant recommendations.

---

# Technologies Used

## Python

Python is used as the main programming language because it provides simple syntax and powerful libraries for Artificial Intelligence and Machine Learning.

---

## Scikit-Learn

Scikit-Learn is a Python Machine Learning library used to perform text vectorization and similarity calculations.

It provides:

* TfidfVectorizer for converting text into numerical vectors.
* Cosine Similarity for measuring how closely two pieces of information are related.

---

# AI Concepts Used

## 1. Content-Based Filtering

Content-based filtering is a recommendation technique where the system recommends items based on their features.

Example:

User likes:

Action, Superhero, Adventure

Movies containing similar features:

* Avengers Endgame
* Iron Man
* Spider-Man No Way Home

The more common features a movie has with the user's interests, the higher its recommendation score.

---

## 2. TF-IDF Vectorization

Computers cannot directly understand human language. TF-IDF (Term Frequency - Inverse Document Frequency) converts words into numerical values called vectors.

For example:

User Input:
"Action Superhero"

Movie Description:
"Action Superhero Adventure"

After vectorization, the system can mathematically compare these texts and determine how similar they are.

---

## 3. Cosine Similarity

Cosine Similarity measures how close two vectors are.

A higher similarity score means the movie matches the user's interests more closely.

A lower score means the movie is less relevant to the user's preferences.

---

# Code Components Explanation

## 1. Importing Libraries

The program uses two important libraries from Scikit-Learn:

### TfidfVectorizer

TfidfVectorizer converts movie descriptions and user interests from normal text into numerical vectors that the computer can understand.

Example:

User Input:
Action Superhero

Movie Description:
Action Superhero Adventure

The vectorizer identifies common words and gives them numerical importance. This allows the computer to compare different pieces of text mathematically.

---

### Cosine Similarity

Cosine Similarity calculates the similarity between two vectors.

A score closer to 1 means the user interests and movie description are very similar.

A score closer to 0 means they are not related.

This helps the recommendation system rank movies from best match to least match.

---

# 2. Movie Dataset

The movie database is stored using a Python dictionary.

Example:

Movie Name → Movie Genres and Keywords

Examples:

* Interstellar → Space, Science Fiction, Adventure
* Titanic → Romance, Drama, Love
* The Dark Knight → Action, Crime, Superhero

The dictionary works as the knowledge base of the recommendation system. The movie name is the key, and the movie description is the value.

---

# 3. Taking User Input

The program asks the user to enter favorite genres or interests.

Example:

Your Interests:
Action Superhero

The input is converted to lowercase using `.lower()` to avoid case-sensitive matching.

The `.strip()` method removes unnecessary spaces from the beginning and end of the text.

This ensures that the system receives clean and consistent data.

---

# 4. Creating Movie Lists

The dictionary is separated into two lists:

* Movie Names
* Movie Descriptions

Movie names are required for displaying recommendations, while descriptions are required for similarity calculations.

---

# 5. Combining User Input and Movie Data

The user's interests are combined with all movie descriptions into a single list.

This is necessary because TF-IDF analyzes all available text together and creates a common vocabulary.

---

# 6. TF-IDF Vector Creation

The `fit_transform()` method performs two important tasks:

### Fit

It learns all unique words available in the user input and movie descriptions.

Examples:

* Action
* Superhero
* Romance
* Adventure
* Horror

### Transform

It converts these words into numerical vectors.

This transformation allows the computer to process human language using mathematical operations.

---

# 7. Similarity Calculation

The program compares the user's vector with all movie vectors using Cosine Similarity.

Example:

User Interest:
Action, Superhero

Movie A:
Action, Superhero, Adventure

Result:
High Similarity

Movie B:
Romance, Drama, Emotional

Result:
Low Similarity

The similarity scores are stored and used to determine the best recommendations.

---

# 8. Ranking and Sorting Recommendations

Every movie receives a similarity score.

The movies are sorted from highest score to lowest score.

The highest-ranked movies are considered the most suitable recommendations for the user.

---

# 9. Displaying Top Recommendations

The system displays the top matching movies along with their similarity percentage.

Example:

Avengers Endgame - 85% Match

Iron Man - 78% Match

Spider-Man No Way Home - 72% Match

This provides a simple and understandable recommendation result for the user.

---

# Program Workflow

The AI Movie Recommendation System follows a step-by-step process to generate personalized recommendations.

```
Start Program
      ↓
Display Movie Recommendation Interface
      ↓
Take User Interests as Input
      ↓
Convert Text to Lowercase and Remove Extra Spaces
      ↓
Combine User Input with Movie Descriptions
      ↓
Apply TF-IDF Vectorization
      ↓
Convert Text into Numerical Vectors
      ↓
Calculate Cosine Similarity Scores
      ↓
Rank Movies Based on Similarity
      ↓
Display Top 5 Movie Recommendations
      ↓
End Program
```

---

# Features of the Project

* AI-based content recommendation system.
* Uses Content-Based Filtering technique.
* Converts text into machine-readable vectors using TF-IDF.
* Calculates similarity between user interests and movie descriptions.
* Ranks movies according to their matching scores.
* Displays the Top 5 most relevant recommendations.
* Handles different user inputs by converting text to a consistent format.
* Demonstrates practical Artificial Intelligence and Machine Learning concepts.

---

# Sample Output

```
========== AI Movie Recommendation System ==========

Enter your favorite genres or interests

Your Interests: action superhero

Top 5 Movie Recommendations:

Avengers Endgame - 67.45% Match
Iron Man - 63.20% Match
Spider-Man No Way Home - 58.75% Match
Deadpool - 50.40% Match
The Dark Knight - 44.10% Match
```

---

# Project Structure

```
AI_Project_3
│
├── project3.py       # Python source code
├── README.md         # Project documentation
└── output.png        # Screenshot of program output
```

---

# Skills Learned

Through this project, the following AI and programming concepts are learned:

* Content-Based Recommendation Systems
* Text Processing
* Feature Extraction
* TF-IDF Vectorization
* Cosine Similarity
* Similarity Scoring and Ranking
* Python Dictionaries and Lists
* Loops and Sorting Techniques
* User Input Handling
* Basic Machine Learning Concepts

---

# Future Improvements

This project can be improved by adding:

* A larger movie database with more categories.
* User ratings and feedback.
* Multiple recommendation categories such as books, songs, or games.
* More advanced machine learning algorithms.
* A graphical user interface (GUI) for better user interaction.

---

# Conclusion

This project demonstrates how Artificial Intelligence can be used to provide personalized recommendations. By using Content-Based Filtering, TF-IDF vectorization, and Cosine Similarity, the system analyzes user interests and identifies movies with similar characteristics.

The project provides a practical understanding of recommendation engines, text processing, and similarity-based machine learning techniques. It serves as a strong foundation for developing more advanced AI-powered recommendation systems in the future.

---

# Author

**Name:** Akshat Choudhary
**Project:** AI Project 3 - Movie Recommendation System
**Technology:** Python, Scikit-Learn, Machine Learning
