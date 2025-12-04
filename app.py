#!/usr/bin/env python3
"""
Movie Recommendation System - Web Application
A beautiful web interface for the movie recommendation system using Flask
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json
import os
import requests
from urllib.parse import quote

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # For flash messages

# Global variables to store the recommendation system
movies_df = None
similarity_matrix = None
movies_with_features = None

# Movie poster URLs - mapping all movies to their actual poster images
MOVIE_POSTERS = {
    "The Shawshank Redemption": "https://image.tmdb.org/t/p/w200/q6y0Go1tsGEsmtFryDOJo3dEmqu.jpg",
    "The Godfather": "https://image.tmdb.org/t/p/w200/3bhkrj58Vtu7enYsRolD1fZdja1.jpg",
    "The Dark Knight": "https://image.tmdb.org/t/p/w200/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
    "The Godfather Part II": "https://image.tmdb.org/t/p/w200/hek3koDUyRQk7FIhPXsa6mT2Zc3.jpg",
    "12 Angry Men": "https://image.tmdb.org/t/p/w200/ow3wq89wM8qd5X7hWKxiRfsFf9C.jpg",
    "Schindler's List": "https://image.tmdb.org/t/p/w200/sF1U4EUQS8YHUYjNl3pMGNIQyr0.jpg",
    "The Lord of the Rings: The Return of the King": "https://image.tmdb.org/t/p/w200/rCzpDGLbOoPwLjy3OAm5NUPOTrC.jpg",
    "Pulp Fiction": "https://image.tmdb.org/t/p/w200/d5iIlFn5s0ImszYzBPb8JPIfbXD.jpg",
    "The Lord of the Rings: The Fellowship of the Ring": "https://image.tmdb.org/t/p/w200/6oom5QYQ2yQTMJIbnvbkBL9cHo6.jpg",
    "The Good the Bad and the Ugly": "https://image.tmdb.org/t/p/w200/bX2xnavhMYjWDoZp1VM6VnU1xwe.jpg",
    "Forrest Gump": "https://image.tmdb.org/t/p/w200/arw2vcBveWOVZr6pxd9XTd1TdQa.jpg",
    "Fight Club": "https://image.tmdb.org/t/p/w200/pB8BM7pdSp6B6Ih7QZ4DrQ3PmJK.jpg",
    "The Lord of the Rings: The Two Towers": "https://image.tmdb.org/t/p/w200/5VTN0pR8gcqV3EPUHHfMGnJYN9L.jpg",
    "Inception": "https://image.tmdb.org/t/p/w200/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg",
    "Star Wars: Episode V - The Empire Strikes Back": "https://image.tmdb.org/t/p/w200/6u1fYtxG5eqjhtCPDx04pJphQRW.jpg",
    "The Matrix": "https://image.tmdb.org/t/p/w200/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg",
    "Goodfellas": "https://image.tmdb.org/t/p/w200/aKuFiU82s5ISJpGZp7YkIr3kCUd.jpg",
    "One Flew Over the Cuckoo's Nest": "https://image.tmdb.org/t/p/w200/3jcbDmRFiQ83drXNOvRDeKHxS0C.jpg",
    "Seven": "https://image.tmdb.org/t/p/w200/6yoghtyTpznpBik8EngEmJskVUO.jpg",
    "Seven Samurai": "https://image.tmdb.org/t/p/w200/8OKm31pOGXCl4OiJfA8Osmb0I8t.jpg",
    "The Silence of the Lambs": "https://image.tmdb.org/t/p/w200/uS9m8OBk1A8eM9I042bx8XXpqAq.jpg",
    "It's a Wonderful Life": "https://image.tmdb.org/t/p/w200/4kKt4W1X5VKhEuWEGpejOrudHZ.jpg",
    "City of God": "https://image.tmdb.org/t/p/w200/k68nPLbIST6NP96JmTxmZijErCA.jpg",
    "Saving Private Ryan": "https://image.tmdb.org/t/p/w200/uqx37cS8cpHg8U35z9K1zB9rNcg.jpg",
    "The Green Mile": "https://image.tmdb.org/t/p/w200/velWPhVMQeQKcxggNEU8YmIo52R.jpg",
    "Life Is Beautiful": "https://image.tmdb.org/t/p/w200/74hLDKjD5aGYOotO6esfYXlN0P3.jpg",
    "Interstellar": "https://image.tmdb.org/t/p/w200/rAiYTfKGqDCRIIqo664sY9XZIvQ.jpg",
    "The Usual Suspects": "https://image.tmdb.org/t/p/w200/jgJoRWltoS17nD5MAK1ZeB1NOVs.jpg",
    "Leon: The Professional": "https://image.tmdb.org/t/p/w200/yI6bz1SKvkpJuexePw82TBAkblM.jpg",
    "Spirited Away": "https://image.tmdb.org/t/p/w200/39wmItIWsg5sZMyRUHLkWBcuVCM.jpg",
    "The Lion King": "https://image.tmdb.org/t/p/w200/2bXbqYdUdNVa8VIWXVfclP2ICtT.jpg",
    "American History X": "https://image.tmdb.org/t/p/w200/fXepRAYOx1qC3ZfQICWf2MEkS8O.jpg",
    "The Departed": "https://image.tmdb.org/t/p/w200/nT3ottxToa2d6NSw4gv4Ww61a6p.jpg",
    "Terminator 2: Judgment Day": "https://image.tmdb.org/t/p/w200/weVXMD5QBGeQil4Xk3RcV6Vc1TD.jpg",
    "Back to the Future": "https://image.tmdb.org/t/p/w200/fNOH9f1aA7XRTzl1sAOxjI0nT3c.jpg",
    "Psycho": "https://image.tmdb.org/t/p/w200/3md49VBCeqY6MSNyAVY6d5e6MRn.jpg",
    "The Pianist": "https://image.tmdb.org/t/p/w200/2hFvRCC0QZ7n0Qa9cV2E3WCc4mr.jpg",
    "Gladiator": "https://image.tmdb.org/t/p/w200/6WBIzCgmDCYrqh64yDREGeDk9u3.jpg",
    "The Prestige": "https://image.tmdb.org/t/p/w200/5MXyQfz8xUP3dIFPTubhTsbFY6N.jpg",
    "Casablanca": "https://image.tmdb.org/t/p/w200/5K7MOHUNgUsrJIb1nB5aBHSxWf1.jpg",
    # Custom movies - using themed placeholders with better styling
    "Goat": "https://via.placeholder.com/200x300/ff6b6b/ffffff?text=Goat+(2024)",
    "Warrior": "https://via.placeholder.com/200x300/4ecdc4/ffffff?text=Warrior+(2022)"
}

def get_movie_poster_url(movie_title, release_year):
    """Get movie poster URL - returns actual movie poster if available, otherwise themed placeholder"""
    # Check if we have the actual poster for this movie
    if movie_title in MOVIE_POSTERS:
        return MOVIE_POSTERS[movie_title]
    
    # For movies not in our database, create a themed placeholder
    encoded_title = quote(movie_title[:15])  # Limit title length
    year = str(release_year)
    
    # Create a movie-themed placeholder with the title and year
    return f"https://via.placeholder.com/200x300/2c3e50/ffffff?text={encoded_title}+{year}"

def get_movie_image_url(movie_title, release_year):
    """Get movie image URL - same as poster for consistency"""
    return get_movie_poster_url(movie_title, release_year)

def create_recommendation_system(movies_data):
    """Create a movie recommendation system using TF-IDF and cosine similarity"""
    movies_data['combined_features'] = (
        movies_data['genre'] + ' ' + 
        movies_data['director'] + ' ' + 
        movies_data['title']
    )
    
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(movies_data['combined_features'])
    similarity_matrix = cosine_similarity(tfidf_matrix)
    
    return similarity_matrix, movies_data

def get_movie_recommendations(movie_title, movies_df, similarity_matrix, top_n=5):
    """Get movie recommendations based on a given movie title"""
    movie_index = movies_df[movies_df['title'].str.contains(movie_title, case=False, na=False)].index
    
    if len(movie_index) == 0:
        return None
    
    movie_idx = movie_index[0]
    similarity_scores = list(enumerate(similarity_matrix[movie_idx]))
    similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
    top_recommendations = similarity_scores[1:top_n+1]
    
    recommendations = []
    for i, (idx, score) in enumerate(top_recommendations, 1):
        movie = movies_df.iloc[idx]
        recommendations.append({
            'rank': i,
            'title': movie['title'],
            'year': int(movie['release_year']),
            'genre': movie['genre'],
            'rating': float(movie['rating']),
            'director': movie['director'],
            'similarity_score': round(score, 3),
            'image_url': get_movie_image_url(movie['title'], movie['release_year']),
            'poster_url': get_movie_poster_url(movie['title'], movie['release_year'])
        })
    
    return {
        'input_movie': movies_df.iloc[movie_idx]['title'],
        'recommendations': recommendations
    }

def get_genre_recommendations(genre, movies_df, top_n=5):
    """Get movie recommendations based on genre"""
    genre_movies = movies_df[movies_df['genre'].str.contains(genre, case=False, na=False)]
    
    if len(genre_movies) == 0:
        return None
    
    top_movies = genre_movies.nlargest(top_n, 'rating')
    
    recommendations = []
    for i, (idx, movie) in enumerate(top_movies.iterrows(), 1):
        recommendations.append({
            'rank': i,
            'title': movie['title'],
            'year': int(movie['release_year']),
            'genre': movie['genre'],
            'rating': float(movie['rating']),
            'director': movie['director'],
            'image_url': get_movie_image_url(movie['title'], movie['release_year']),
            'poster_url': get_movie_poster_url(movie['title'], movie['release_year'])
        })
    
    return {
        'genre': genre,
        'recommendations': recommendations
    }

def save_movies_data():
    """Save the current movies data to CSV file"""
    global movies_df
    try:
        movies_df.to_csv('movies.csv', index=False)
        print("✅ Movies data saved successfully")
        return True
    except Exception as e:
        print(f"❌ Error saving data: {e}")
        return False

def reload_recommendation_system():
    """Reload the recommendation system with current data"""
    global movies_df, similarity_matrix, movies_with_features
    
    try:
        if movies_df is not None:
            similarity_matrix, movies_with_features = create_recommendation_system(movies_df.copy())
            print("✅ Recommendation system reloaded!")
            return True
        return False
    except Exception as e:
        print(f"❌ Error reloading recommendation system: {e}")
        return False

def initialize_data():
    """Initialize the movie data and recommendation system"""
    global movies_df, similarity_matrix, movies_with_features
    
    try:
        # Load data
        movies_df = pd.read_csv('movies.csv')
        
        # Convert data types to ensure JSON serialization
        movies_df['movie_id'] = movies_df['movie_id'].astype(int)
        movies_df['rating'] = movies_df['rating'].astype(float)
        movies_df['release_year'] = movies_df['release_year'].astype(int)
        
        print(f"✅ Loaded {len(movies_df)} movies")
        
        # Create recommendation system
        similarity_matrix, movies_with_features = create_recommendation_system(movies_df.copy())
        print("✅ Recommendation system ready!")
        
        return True
    except Exception as e:
        print(f"❌ Error initializing data: {e}")
        return False

# Initialize data when the module is imported
initialize_data()

def check_auth():
    """Check if user is authenticated (frontend-only)"""
    # This is a simple check - in a real app, you'd verify JWT tokens or session data
    return True  # For frontend-only auth, we'll let the frontend handle this

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/login')
def login():
    """Login page"""
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout - redirects to login page"""
    return redirect('/login')

@app.route('/admin')
def admin():
    """Admin page for managing movies"""
    if movies_df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    movies_list = movies_df.to_dict('records')
    return render_template('admin.html', movies=movies_list)

@app.route('/api/movies')
def get_movies():
    """Get all movies for the dropdown"""
    if movies_df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    try:
        movies_list = movies_df[['movie_id', 'title', 'genre', 'rating', 'release_year', 'director']].to_dict('records')
        return jsonify(movies_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommend', methods=['POST'])
def recommend():
    """Get movie recommendations"""
    if movies_with_features is None or similarity_matrix is None:
        return jsonify({'error': 'Recommendation system not loaded'}), 500
    
    try:
        data = request.get_json()
        movie_title = data.get('movie_title', '')
        top_n = data.get('top_n', 5)
        
        if not movie_title:
            return jsonify({'error': 'Movie title is required'}), 400
        
        result = get_movie_recommendations(movie_title, movies_with_features, similarity_matrix, top_n)
        
        if result is None:
            return jsonify({'error': f'Movie "{movie_title}" not found in the dataset'}), 404
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/genre/<genre>')
def recommend_by_genre(genre):
    """Get recommendations by genre"""
    if movies_df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    try:
        top_n = request.args.get('top_n', 5, type=int)
        result = get_genre_recommendations(genre, movies_df, top_n)
        
        if result is None:
            return jsonify({'error': f'No movies found for genre "{genre}"'}), 404
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/genre/<genre>')
def genre_page(genre):
    """Display all movies for a specific genre in a dedicated page"""
    if movies_df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    try:
        # Get all movies for this genre (not just top-rated)
        genre_movies = movies_df[movies_df['genre'].str.contains(genre, case=False, na=False)]
        
        if len(genre_movies) == 0:
            return render_template('genre.html', genre=genre, movies=[], error=f'No movies found for genre "{genre}"')
        
        # Sort by rating descending
        genre_movies = genre_movies.sort_values('rating', ascending=False)
        
        # Convert to list of dictionaries with poster URLs
        movies_list = []
        for idx, movie in genre_movies.iterrows():
            movies_list.append({
                'movie_id': int(movie['movie_id']),
                'title': movie['title'],
                'year': int(movie['release_year']),
                'genre': movie['genre'],
                'rating': float(movie['rating']),
                'director': movie['director'],
                'poster_url': get_movie_poster_url(movie['title'], movie['release_year'])
            })
        
        return render_template('genre.html', genre=genre, movies=movies_list)
    except Exception as e:
        return render_template('genre.html', genre=genre, movies=[], error=str(e))

@app.route('/api/stats')
def get_stats():
    """Get dataset statistics"""
    if movies_df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    try:
        stats = {
            'total_movies': len(movies_df),
            'genres': movies_df['genre'].value_counts().to_dict(),
            'avg_rating': round(movies_df['rating'].mean(), 2),
            'year_range': {
                'min': int(movies_df['release_year'].min()),
                'max': int(movies_df['release_year'].max())
            },
            'top_rated': movies_df.nlargest(5, 'rating')[['title', 'rating']].to_dict('records')
        }
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/add_movie', methods=['POST'])
def add_movie():
    """Add a new movie to the database"""
    global movies_df
    
    if movies_df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['title', 'genre', 'rating', 'release_year', 'director']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'error': f'{field} is required'}), 400
        
        # Validate data types
        try:
            rating = float(data['rating'])
            release_year = int(data['release_year'])
        except ValueError:
            return jsonify({'error': 'Rating must be a number and release_year must be an integer'}), 400
        
        # Check if movie already exists
        if movies_df['title'].str.lower().eq(data['title'].lower()).any():
            return jsonify({'error': 'Movie already exists in the database'}), 400
        
        # Create new movie entry
        new_movie_id = int(movies_df['movie_id'].max() + 1) if len(movies_df) > 0 else 1
        
        new_movie = {
            'movie_id': new_movie_id,
            'title': data['title'].strip(),
            'genre': data['genre'].strip(),
            'rating': float(rating),
            'release_year': int(release_year),
            'director': data['director'].strip()
        }
        
        # Add to dataframe
        movies_df = pd.concat([movies_df, pd.DataFrame([new_movie])], ignore_index=True)
        
        # Convert data types to ensure JSON serialization
        movies_df['movie_id'] = movies_df['movie_id'].astype(int)
        movies_df['rating'] = movies_df['rating'].astype(float)
        movies_df['release_year'] = movies_df['release_year'].astype(int)
        
        # Save to CSV
        if save_movies_data():
            # Reload recommendation system
            reload_recommendation_system()
            return jsonify({'message': 'Movie added successfully', 'movie': new_movie}), 201
        else:
            return jsonify({'error': 'Failed to save movie'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/remove_movie/<int:movie_id>', methods=['DELETE'])
def remove_movie(movie_id):
    """Remove a movie from the database"""
    global movies_df
    
    if movies_df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    try:
        # Check if movie exists
        if movie_id not in movies_df['movie_id'].values:
            return jsonify({'error': 'Movie not found'}), 404
        
        # Get movie info before deletion
        movie_info = movies_df[movies_df['movie_id'] == movie_id].iloc[0].to_dict()
        
        # Remove movie
        movies_df = movies_df[movies_df['movie_id'] != movie_id].reset_index(drop=True)
        
        # Save to CSV
        if save_movies_data():
            # Reload recommendation system
            reload_recommendation_system()
            return jsonify({'message': 'Movie removed successfully', 'movie': movie_info}), 200
        else:
            return jsonify({'error': 'Failed to save changes'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/update_movie/<int:movie_id>', methods=['PUT'])
def update_movie(movie_id):
    """Update a movie in the database"""
    global movies_df
    
    if movies_df is None:
        return jsonify({'error': 'Data not loaded'}), 500
    
    try:
        # Check if movie exists
        if movie_id not in movies_df['movie_id'].values:
            return jsonify({'error': 'Movie not found'}), 404
        
        data = request.get_json()
        
        # Update fields if provided
        if 'title' in data and data['title']:
            movies_df.loc[movies_df['movie_id'] == movie_id, 'title'] = data['title'].strip()
        
        if 'genre' in data and data['genre']:
            movies_df.loc[movies_df['movie_id'] == movie_id, 'genre'] = data['genre'].strip()
        
        if 'rating' in data and data['rating']:
            try:
                rating = float(data['rating'])
                movies_df.loc[movies_df['movie_id'] == movie_id, 'rating'] = rating
            except ValueError:
                return jsonify({'error': 'Rating must be a number'}), 400
        
        if 'release_year' in data and data['release_year']:
            try:
                release_year = int(data['release_year'])
                movies_df.loc[movies_df['movie_id'] == movie_id, 'release_year'] = release_year
            except ValueError:
                return jsonify({'error': 'Release year must be an integer'}), 400
        
        if 'director' in data and data['director']:
            movies_df.loc[movies_df['movie_id'] == movie_id, 'director'] = data['director'].strip()
        
        # Convert data types to ensure JSON serialization
        movies_df['movie_id'] = movies_df['movie_id'].astype(int)
        movies_df['rating'] = movies_df['rating'].astype(float)
        movies_df['release_year'] = movies_df['release_year'].astype(int)
        
        # Save to CSV
        if save_movies_data():
            # Reload recommendation system
            reload_recommendation_system()
            updated_movie = movies_df[movies_df['movie_id'] == movie_id].iloc[0].to_dict()
            return jsonify({'message': 'Movie updated successfully', 'movie': updated_movie}), 200
        else:
            return jsonify({'error': 'Failed to save changes'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("🚀 Starting Movie Recommendation System Web App...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🎉 Enjoy your Movie Recommendation System!")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
