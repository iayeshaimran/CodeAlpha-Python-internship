flashcards = {
    "What is the capital of Pakistan?": "Islamabad",
    "What is 2 + 2?": "4",
    "What is the color of sky?": "Blue"
}

for question, answer in flashcards.items():
    input("\n" + question + " (Press Enter to see answer)")
    print("Answer:", answer)