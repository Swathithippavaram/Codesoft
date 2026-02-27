"""
Genre-Based Movie Recommendation System
---------------------------------------
This system recommends movies based on user preferred genre.
Technique: Content-Based Filtering (TF-IDF + Cosine Similarity)

Author: Swathi
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class GenreRecommender:

    def __init__(self, dataframe):
        self.df = dataframe
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df['genre'])

    def recommend_by_genre(self, user_genre, top_n=5):
        """
        Recommend movies based on user preferred genre
        """
        user_vector = self.vectorizer.transform([user_genre])
        similarity = cosine_similarity(user_vector, self.tfidf_matrix)

        similarity_scores = list(enumerate(similarity[0]))
        similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

        top_movies = similarity_scores[:top_n]
        movie_indices = [i[0] for i in top_movies]

        return self.df['title'].iloc[movie_indices].tolist()


def load_data():
    data = {
        'title': [
            'RRR',
            'Baahubali',
            'Pushpa',
            'Arjun Reddy',
            'Geetha Govindam',
            'Jersey',
            'Eega',
            'Kanchana',
            'F2',
            'Rakshasudu'
        ],
        'genre': [
            'Action Fight Drama',
            'Action Fantasy Fight',
            'Action Thriller Fight',
            'Romance Drama',
            'Romance Comedy',
            'Sports Drama',
            'Fantasy Action',
            'Horror Comedy',
            'Comedy Family',
            'Crime Thriller'
        ]
    }

    return pd.DataFrame(data)


def main():
    print("=" * 50)
    print("🎬 GENRE-BASED MOVIE RECOMMENDATION SYSTEM")
    print("=" * 50)

    df = load_data()
    recommender = GenreRecommender(df)

    while True:
        print("\nAvailable Genres: Comedy, Horror, Thriller, Fight, Romance, Action")
        user_input = input("Enter your preferred genre (or type 'exit'): ")

        if user_input.lower() == "exit":
            print("Thank you for using the system!")
            break

        recommendations = recommender.recommend_by_genre(user_input)

        print("\n📌 Recommended Movies:")
        for i, movie in enumerate(recommendations, 1):
            print(f"{i}. {movie}")


if __name__ == "__main__":
    main()