#!/usr/bin/env python3
"""
Movie Recommendation System - Command Line Version
Run this file to test the recommendation system without Jupyter Notebook
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt
import seaborn as sns

def create_recommendation_system(movies_df):
    """Create a movie recommendation system using TF-IDF and cosine similarity"""
    movies_df['combined_features'] = (
        movies_df['genre'] + ' ' + 
        movies_df['director'] + ' ' + 
        movies_df['title']
    )
    
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(movies_df['combined_features'])
    similarity_matrix = cosine_similarity(tfidf_matrix)
    
    return similarity_matrix, movies_df

def get_movie_recommendations(movie_title, movies_df, similarity_matrix, top_n=5):
    """Get movie recommendations based on a given movie title"""
    movie_index = movies_df[movies_df['title'].str.contains(movie_title, case=False, na=False)].index
    
    if len(movie_index) == 0:
        print(f"Movie '{movie_title}' not found in the dataset.")
        return None
    
    movie_idx = movie_index[0]
    similarity_scores = list(enumerate(similarity_matrix[movie_idx]))
    similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
    top_recommendations = similarity_scores[1:top_n+1]
    
    print(f"\n🎬 Recommendations for '{movies_df.iloc[movie_idx]['title']}':")
    print("=" * 50)
    
    for i, (idx, score) in enumerate(top_recommendations, 1):
        movie = movies_df.iloc[idx]
        print(f"{i}. {movie['title']} ({movie['release_year']})")
        print(f"   Genre: {movie['genre']} | Rating: {movie['rating']} | Director: {movie['director']}")
        print(f"   Similarity Score: {score:.3f}")
        print()
    
    return top_recommendations

def main():
    print("🎬 Movie Recommendation System - Command Line Version 🎬")
    print("=" * 60)
    
    # Load data
    print("Loading movie data...")
    movies = pd.read_csv('movies.csv')
    print(f"Loaded {len(movies)} movies successfully!")
    
    # Create recommendation system
    print("Creating recommendation system...")
    similarity_matrix, movies_with_features = create_recommendation_system(movies.copy())
    print("Recommendation system ready! 🚀")
    
    # Test with some popular movies
    test_movies = ["The Dark Knight", "Inception", "Pulp Fiction", "The Godfather"]
    
    print("\n🎭 Testing Movie Recommendation System")
    print("=" * 40)
    
    for movie in test_movies:
        get_movie_recommendations(movie, movies_with_features, similarity_matrix, top_n=3)
        print("\n" + "-" * 60 + "\n")
    
    # Interactive mode
    print("🎬 Interactive Mode - Enter movie names to get recommendations!")
    print("Type 'quit' to exit")
    print("Available movies:", movies['title'].tolist()[:10], "... and more!")
    
    while True:
        movie_name = input("\nEnter a movie name (or 'quit' to exit): ")
        
        if movie_name.lower() == 'quit':
            print("Thanks for using the Movie Recommendation System! 👋")
            break
        
        get_movie_recommendations(movie_name, movies_with_features, similarity_matrix, top_n=5)

if __name__ == "__main__":
    main()
