# Movie Recommendation System

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Movie database with genres and descriptions
movies = {
    "Interstellar": "space science fiction adventure future astronomy",
    "Inception": "science fiction thriller mystery dream action",
    "The Dark Knight": "action crime superhero thriller detective",
    "Avengers Endgame": "action superhero science fiction adventure marvel",
    "Iron Man": "superhero technology action science fiction marvel",
    "Spider-Man No Way Home": "superhero action adventure multiverse marvel",
    "Doctor Strange": "magic superhero fantasy action multiverse",
    "The Conjuring": "horror ghost supernatural thriller scary",
    "Insidious": "horror ghost demon supernatural mystery",
    "IT": "horror clown supernatural fear thriller",
    "Titanic": "romance drama emotional love tragedy",
    "The Notebook": "romance drama love emotional relationship",
    "La La Land": "romance musical drama dreams love",
    "The Fault in Our Stars": "romance emotional drama teenager love",
    "Toy Story": "animation family comedy adventure friendship",
    "Finding Nemo": "animation adventure family ocean comedy",
    "Frozen": "animation fantasy musical family adventure",
    "The Lion King": "animation adventure family drama animals",
    "John Wick": "action crime thriller assassin revenge",
    "Mission Impossible": "action spy thriller adventure agent",
    "Fast and Furious": "action cars racing crime adventure",
    "The Matrix": "science fiction action technology virtual reality",
    "Avatar": "science fiction fantasy adventure aliens world",
    "Harry Potter": "fantasy magic adventure wizard school",
    "Lord of the Rings": "fantasy adventure magic kingdom war",
    "Joker": "psychological crime drama thriller character study",
    "Shutter Island": "psychological mystery thriller crime investigation",
    "The Prestige": "mystery thriller magic competition drama",
    "The Hangover": "comedy friendship adventure funny party",
    "Deadpool": "comedy action superhero funny marvel",
    "Kung Fu Panda": "animation comedy action martial arts adventure"
}

print("========== AI Movie Recommendation System ==========")
print("Enter your favorite genres or interests")
print("Examples:")
print("action superhero")
print("horror ghost")
print("romance love")
print("science fiction space\n")

# Take user input
user_input = input("Your interests: ").lower().strip()

# Separate movie names and descriptions
movie_names = list(movies.keys())
movie_descriptions = list(movies.values())

# Combine user input with movie information
data = [user_input] + movie_descriptions

# Convert text into numerical vectors
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(data)

# Calculate similarity scores
scores = cosine_similarity(vectors[0:1], vectors[1:])

# Store movie names with their scores
recommendations = []

for i in range(len(movie_names)):
    recommendations.append((movie_names[i], scores[0][i]))

# Sort movies based on similarity
recommendations.sort(
    key=lambda x: x[1],
    reverse=True
)

# Display top 5 recommendations
print("\nTop 5 Movie Recommendations:\n")

for movie, score in recommendations[:5]:
    percentage = round(score * 100, 2)
    print(movie, "-", percentage, "% match")