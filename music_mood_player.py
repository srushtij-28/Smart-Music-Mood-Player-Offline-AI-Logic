import random

music_library = {
    "happy": [
        "Happy - Pharrell Williams",
        "Good Life - OneRepublic",
        "On Top of the World - Imagine Dragons"
    ],
    "sad": [
        "Someone Like You - Adele",
        "Fix You - Coldplay",
        "Let Her Go - Passenger"
    ],
    "relaxed": [
        "Weightless - Marconi Union",
        "River - Leon Bridges",
        "Holocene - Bon Iver"
    ],
    "energetic": [
        "Believer - Imagine Dragons",
        "Stronger - Kanye West",
        "Eye of the Tiger - Survivor"
    ]
}

print("🎧 Smart Music Mood Player\n")
print("Available moods: Happy, Sad, Relaxed, Energetic")

mood = input("Enter your current mood: ").lower()

if mood in music_library:
    print(f"\n🎶 Recommended songs for {mood.capitalize()} mood:\n")
    playlist = random.sample(music_library[mood], 3)
    for song in playlist:
        print("•", song)
else:
    print("\n❌ Mood not recognized. Try again.")
