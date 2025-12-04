#!/usr/bin/env python3
"""
Movie Manager - Command Line Interface
Add, remove, and manage movies in the recommendation system
"""

import pandas as pd
import sys
import os

def load_movies():
    """Load movies from CSV file"""
    try:
        return pd.read_csv('movies.csv')
    except FileNotFoundError:
        print("❌ movies.csv not found!")
        return None
    except Exception as e:
        print(f"❌ Error loading movies: {e}")
        return None

def save_movies(movies_df):
    """Save movies to CSV file"""
    try:
        movies_df.to_csv('movies.csv', index=False)
        print("✅ Movies saved successfully!")
        return True
    except Exception as e:
        print(f"❌ Error saving movies: {e}")
        return False

def display_movies(movies_df):
    """Display all movies in a nice format"""
    if movies_df is None or len(movies_df) == 0:
        print("📭 No movies found!")
        return
    
    print(f"\n🎬 Movie Database ({len(movies_df)} movies)")
    print("=" * 80)
    print(f"{'ID':<4} {'Title':<30} {'Genre':<12} {'Rating':<8} {'Year':<6} {'Director':<20}")
    print("-" * 80)
    
    for _, movie in movies_df.iterrows():
        print(f"{movie['movie_id']:<4} {movie['title'][:29]:<30} {movie['genre']:<12} {movie['rating']:<8} {movie['release_year']:<6} {movie['director'][:19]:<20}")

def add_movie(movies_df):
    """Add a new movie interactively"""
    print("\n➕ Add New Movie")
    print("-" * 30)
    
    title = input("Movie Title: ").strip()
    if not title:
        print("❌ Title cannot be empty!")
        return movies_df
    
    # Check if movie already exists
    if movies_df['title'].str.lower().eq(title.lower()).any():
        print("❌ Movie already exists!")
        return movies_df
    
    genre = input("Genre: ").strip()
    if not genre:
        print("❌ Genre cannot be empty!")
        return movies_df
    
    try:
        rating = float(input("Rating (0-10): "))
        if rating < 0 or rating > 10:
            print("❌ Rating must be between 0 and 10!")
            return movies_df
    except ValueError:
        print("❌ Invalid rating!")
        return movies_df
    
    try:
        year = int(input("Release Year: "))
        if year < 1900 or year > 2025:
            print("❌ Year must be between 1900 and 2025!")
            return movies_df
    except ValueError:
        print("❌ Invalid year!")
        return movies_df
    
    director = input("Director: ").strip()
    if not director:
        print("❌ Director cannot be empty!")
        return movies_df
    
    # Create new movie
    new_movie_id = movies_df['movie_id'].max() + 1 if len(movies_df) > 0 else 1
    
    new_movie = pd.DataFrame([{
        'movie_id': new_movie_id,
        'title': title,
        'genre': genre,
        'rating': rating,
        'release_year': year,
        'director': director
    }])
    
    # Add to dataframe
    movies_df = pd.concat([movies_df, new_movie], ignore_index=True)
    
    print(f"✅ Movie '{title}' added successfully!")
    return movies_df

def remove_movie(movies_df):
    """Remove a movie by ID"""
    print("\n🗑️ Remove Movie")
    print("-" * 30)
    
    try:
        movie_id = int(input("Enter Movie ID to remove: "))
    except ValueError:
        print("❌ Invalid ID!")
        return movies_df
    
    if movie_id not in movies_df['movie_id'].values:
        print("❌ Movie not found!")
        return movies_df
    
    # Get movie info
    movie = movies_df[movies_df['movie_id'] == movie_id].iloc[0]
    
    print(f"\nMovie to remove: {movie['title']} ({movie['release_year']})")
    confirm = input("Are you sure? (y/N): ").lower()
    
    if confirm == 'y':
        movies_df = movies_df[movies_df['movie_id'] != movie_id].reset_index(drop=True)
        print(f"✅ Movie '{movie['title']}' removed successfully!")
    else:
        print("❌ Operation cancelled!")
    
    return movies_df

def search_movies(movies_df):
    """Search movies by title or genre"""
    print("\n🔍 Search Movies")
    print("-" * 30)
    
    search_term = input("Enter search term (title or genre): ").strip().lower()
    if not search_term:
        print("❌ Search term cannot be empty!")
        return
    
    # Search in title and genre
    results = movies_df[
        (movies_df['title'].str.lower().str.contains(search_term)) |
        (movies_df['genre'].str.lower().str.contains(search_term))
    ]
    
    if len(results) == 0:
        print("❌ No movies found!")
        return
    
    print(f"\n🎬 Found {len(results)} movie(s):")
    print("=" * 80)
    print(f"{'ID':<4} {'Title':<30} {'Genre':<12} {'Rating':<8} {'Year':<6} {'Director':<20}")
    print("-" * 80)
    
    for _, movie in results.iterrows():
        print(f"{movie['movie_id']:<4} {movie['title'][:29]:<30} {movie['genre']:<12} {movie['rating']:<8} {movie['release_year']:<6} {movie['director'][:19]:<20}")

def show_stats(movies_df):
    """Show database statistics"""
    if movies_df is None or len(movies_df) == 0:
        print("📭 No movies found!")
        return
    
    print("\n📊 Database Statistics")
    print("-" * 30)
    print(f"Total Movies: {len(movies_df)}")
    print(f"Average Rating: {movies_df['rating'].mean():.2f}")
    print(f"Year Range: {movies_df['release_year'].min()}-{movies_df['release_year'].max()}")
    print(f"Genres: {movies_df['genre'].nunique()}")
    
    print("\nTop 5 Highest Rated Movies:")
    top_movies = movies_df.nlargest(5, 'rating')
    for i, (_, movie) in enumerate(top_movies.iterrows(), 1):
        print(f"{i}. {movie['title']} ({movie['release_year']}) - {movie['rating']}")

def main():
    """Main menu"""
    print("🎬 Movie Manager - Command Line Interface")
    print("=" * 50)
    
    # Load movies
    movies_df = load_movies()
    if movies_df is None:
        return
    
    while True:
        print("\n📋 Menu Options:")
        print("1. View all movies")
        print("2. Add new movie")
        print("3. Remove movie")
        print("4. Search movies")
        print("5. Show statistics")
        print("6. Save and exit")
        print("7. Exit without saving")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '1':
            display_movies(movies_df)
        elif choice == '2':
            movies_df = add_movie(movies_df)
        elif choice == '3':
            movies_df = remove_movie(movies_df)
        elif choice == '4':
            search_movies(movies_df)
        elif choice == '5':
            show_stats(movies_df)
        elif choice == '6':
            if save_movies(movies_df):
                print("👋 Goodbye!")
                break
        elif choice == '7':
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please enter 1-7.")

if __name__ == "__main__":
    main()




