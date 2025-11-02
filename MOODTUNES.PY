from textblob import TextBlob
import random
import json

# Predefined songs for each mood
songs_data = {
    "positive": [
        "Happy – Pharrell Williams",
        "On Top of the World – Imagine Dragons",
        "Good Life – OneRepublic",
        "Can't Stop the Feeling – Justin Timberlake"
    ],
    "negative": [
        "Someone Like You – Adele",
        "Fix You – Coldplay",
        "Let Her Go – Passenger",
        "Say Something – A Great Big World"
    ],
    "neutral": [
        "Counting Stars – OneRepublic",
        "Photograph – Ed Sheeran",
        "Viva La Vida – Coldplay",
        "Stay – Rihanna"
    ]
}

# Save songs to a JSON file (optional)
with open("songs.json", "w") as f:
    json.dump(songs_data, f)

def detect_mood(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    
    if polarity > 0.1:
        return "positive"
    elif polarity < -0.1:
        return "negative"
    else:
        return "neutral"

def recommend_song(mood):
    with open("songs.json", "r") as f:
        data = json.load(f)
    song = random.choice(data[mood])
    return song

# Main program
print("🎵 Welcome to MoodTunes – Your Mood Music Recommender 🎶")
user_input = input("How are you feeling today? → ")

mood = detect_mood(user_input)
song = recommend_song(mood)

print(f"\nDetected Mood: {mood.capitalize()}")
print(f"Recommended Song: {song}")
print("Enjoy your tune! 🎧")
