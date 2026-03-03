import random

def main():
    word_pool = [
        "pear", "chair", "violin", "clear", "water",
        "widow", "bottle", "camera", "fifteen", "lucky",
        "wall", "road", "pink", "clay", "tree",
        "pen", "number", "bronze", "juice", "system"
    ]

    number_of_words = 15  

    
    words = random.sample(word_pool, number_of_words)

    mistakes = 0
    correct = 0

    print("Typing Game Started")
    print("Type the word exactly as shown\n")

    for word in words:
        print(f"Type this word: {word}")
        user_input = input("Your answer: ")

        if user_input == word:
            print("Correct!\n")
            correct += 1
        else:
            print("Incorrect!\n")
            mistakes += 1

    total = len(words)
    accuracy = (correct / total) * 100

    print("Game Over!")
    print(f"Correct: {correct}")
    print(f"Mistakes: {mistakes}")
    print(f"Accuracy: {accuracy:.2f}%")


if __name__ == "__main__":
    main()