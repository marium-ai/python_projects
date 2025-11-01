import random

mood = input("What's your mood today: ").lower()

quotes = {
    "sad": [
        "Even the darkest night will end and the sun will rise.",
        "Tough times never last, but tough people do.",
        "Crying is how your heart speaks when your mouth can’t explain the pain."
    ],
    "happy": [
        "Happiness is contagious — pass it on!",
        "Smile, it’s free therapy!",
        "Do more of what makes you happy."
    ],
    "angry": [
        "Anger is one letter short of danger.",
        "Stay calm — your peace matters more.",
        "Let go. Not for them, but for your peace."
    ],
    "tired": [
        "Rest if you must, but don’t quit.",
        "Recharge and come back stronger.",
        "Take a nap — even superheroes rest!"
    ],
    "excited": [
        "Your energy can light up a room!",
        "Keep that fire alive!",
        "The world is yours to conquer!"
    ]
}

if mood in quotes:
    print(random.choice(quotes[mood]))
else:
    print("Mood not recognized  — but I hope your day goes well!")
