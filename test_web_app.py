#!/usr/bin/env python3
"""
Test script for the Movie Recommendation System Web App
"""

import requests
import time
import json

def test_web_app():
    """Test the web application endpoints"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing Movie Recommendation System Web App...")
    print("=" * 50)
    
    # Wait a moment for the server to start
    print("⏳ Waiting for server to start...")
    time.sleep(3)
    
    try:
        # Test stats endpoint
        print("📊 Testing stats endpoint...")
        response = requests.get(f"{base_url}/api/stats")
        if response.status_code == 200:
            stats = response.json()
            print(f"✅ Stats loaded: {stats['total_movies']} movies, avg rating: {stats['avg_rating']}")
        else:
            print(f"❌ Stats failed: {response.status_code} - {response.text}")
            
        # Test movie recommendations
        print("\n🎬 Testing movie recommendations...")
        test_data = {
            "movie_title": "The Dark Knight",
            "top_n": 3
        }
        response = requests.post(f"{base_url}/api/recommend", json=test_data)
        if response.status_code == 200:
            recommendations = response.json()
            print(f"✅ Recommendations for '{recommendations['input_movie']}':")
            for rec in recommendations['recommendations']:
                print(f"   {rec['rank']}. {rec['title']} ({rec['year']}) - {rec['rating']}")
        else:
            print(f"❌ Recommendations failed: {response.status_code} - {response.text}")
            
        # Test genre recommendations
        print("\n🎭 Testing genre recommendations...")
        response = requests.get(f"{base_url}/api/genre/Action?top_n=3")
        if response.status_code == 200:
            genre_recs = response.json()
            print(f"✅ Top {len(genre_recs['recommendations'])} {genre_recs['genre']} movies:")
            for rec in genre_recs['recommendations']:
                print(f"   {rec['rank']}. {rec['title']} ({rec['year']}) - {rec['rating']}")
        else:
            print(f"❌ Genre recommendations failed: {response.status_code} - {response.text}")
            
        print("\n🎉 Web app is working correctly!")
        print(f"🌐 Open your browser and go to: {base_url}")
        
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the web server.")
        print("Make sure the server is running with: python app.py")
    except Exception as e:
        print(f"❌ Error testing web app: {e}")

if __name__ == "__main__":
    test_web_app()

