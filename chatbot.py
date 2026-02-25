from datetime import datetime
import random

print("Hey 🙂 I'm ElevateBot")
print("Ask about coding, exams, food, movies, music, tech or type bye to exit.\n")

jokes = [
    "Why do programmers hate nature? Too many bugs 😭",
    "I would tell you a UDP joke but you might not get it.",
    "Why did the coder quit his job? Because he didn't get arrays.",
]

while True:
    user = input("You: ").lower()

    # greetings
    if any(w in user for w in ["hi", "hello", "hey", "yo", "sup"]):
        print("Bot: Hey 🙂 how’s your day going?")

    # coding
    elif any(w in user for w in ["python", "coding", "programming", "bug", "error"]):
        print("Bot: Debugging is like being a detective in a crime movie where you are also the criminal.")

    # exams
    elif "exam" in user or "study" in user:
        print("Bot: Small daily revision works better than last night panic.")

    # stress
    elif any(w in user for w in ["stress", "tired", "sad", "anxious"]):
        print("Bot: Take a short walk. Drink water. Then come back slowly.")

    # movies
    elif "movie" in user:
        print("Bot: Sci-fi and mystery movies are my favourite.")

    # music
    elif "music" in user or "song" in user:
        print("Bot: Coding with lo-fi music feels peaceful.")

    # food
    elif any(w in user for w in ["food", "eat", "hungry", "pizza", "burger"]):
        print("Bot: I vote for pizza 😭 what’s your favourite?")

    # weather
    elif "weather" in user:
        print("Bot: I can't check real weather but Mumbai heat is always strong 😭")

    # tech
    elif any(w in user for w in ["ai", "tech", "computer", "laptop"]):
        print("Bot: Tech keeps changing. Strong basics always win.")

    # hobbies
    elif any(w in user for w in ["hobby", "fun", "free time"]):
        print("Bot: Coding small ideas, listening to music and watching movies is nice free time.")

    # time
    elif "time" in user:
        print("Bot:", datetime.now().strftime("Current time is %H:%M"))

    # date
    elif "date" in user:
        print("Bot:", datetime.now().strftime("Today is %d %B %Y"))

    # motivation
    elif any(w in user for w in ["motivate", "lazy", "no mood"]):
        print("Bot: Start with just 10 minutes. Momentum will come.")

    # joke
    elif "joke" in user:
        print("Bot:", random.choice(jokes))

    # thanks
    elif "thank" in user:
        print("Bot: Anytime 🙂")

    # exit
    elif user in ["bye", "exit", "quit"]:
        print("Bot: Bye 🙂 take care and keep coding.")
        break

    # unknown
    else:
        print("Bot: I didn't understand. Try coding, exams, movies, food, music or joke.")