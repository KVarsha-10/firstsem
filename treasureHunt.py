import random
import time

# Define the game board size for each level
board_sizes = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14]  # Increasing size for each level

# List of puzzles
puzzles = [
    {
        "question": "What is 51 + 31?",
        "answer": "82"
    },
    {
        "question": "What is the capital of France?",
        "answer": "Paris"
    },
    {
        "question": "What is the square root of 64?",
        "answer": "8"
    },
    {
        "question": "Who wrote 'Jana Gana Mana'?",
        "answer": "Rabindranath Tagore"
    },
    {
        "question": "which is the capital of India",
        "answer":"New Delhi"
     },
    {
        "question": "Which is the only animal with four knees?",
        "answer": "Elephant"
    },
    {
        "question": "Mother Teresa was awarded the Noble price for...",
        "answer": "Peace"
    },
    {
        "question": "Which is the largest mammal",
        "answer": "Blue whale"
    },
    {
        "question": 'Which is the largest continent in the world?',
        "answer": "Asia"
    },
    {
        "question": "Where is 2024 Olympics held?",
        "answer":"Paris"
    },
    {
        "question": "What is the SI unit of Weight",
        "answer":"Newton"
    },
    {
        "question": "Which is the tallest animal?",
        "answer": "Giraffe"
    },
    {
        "question": "Who is the fastest man in the world?",
        "answer": "Usain Bolt"
    },
    {
        "question": "Who is the father of our Nation",
        "answer": "Mahatma Gandhi"
    },
    {
        "question": "The fastest land animal is...",
        "answer": "Cheetah"
    },
    {
        "question": "Which is the largest flower in the world?",
        "answer": "Rafflesia"
    },
    {
        "question": "Which is the National song of India",
        "answer": "Vande Mataram"
    },
    {
        "question": "Which colour symbolizes peace",
        "answer": "White"
    },
    {
        "question": "Which the highest mountain in the world?",
        "answer": "Mount Everest"
    },
    {
        "question": "Which is the capital of Madhya Pradesh?",
        "answer": "Bhopal"
    },
    {
        "question": "Which country has the largest written constitution in the world?",
        "answer": "India"
    },
]

# Function to generate a board with a random treasure location
def generate_board(size):
    board = [['*' for _ in range(size)] for _ in range(size)]
    treasure_x = random.randint(0, size - 1)
    treasure_y = random.randint(0, size - 1)
    board[treasure_x][treasure_y] = 'T'
    return board, treasure_x, treasure_y

# Function to display the board
def display_board(board):
    for row in board:
        print(' '.join(row))
    print("\n")

# Function to check if the guess is correct
def check_guess(treasure_x, treasure_y, x, y):
    return x == treasure_x and y == treasure_y

# Function to provide clues
def provide_clue(treasure_x, treasure_y, guess_x, guess_y):
    if guess_x < treasure_x:
        return "Try a row number higher than your guess."
    elif guess_x > treasure_x:
        return "Try a row number lower than your guess."
    elif guess_y < treasure_y:
        return "Try a column number higher than your guess."
    elif guess_y > treasure_y:
        return "Try a column number lower than your guess."

# Function to ask a puzzle
def ask_puzzle():
    puzzle = random.choice(puzzles)
    print(puzzle["question"])
    answer = input("Your answer: ")
    return answer.lower() == puzzle["answer"].lower()

# Main game loop
def play_game():
    print("Welcome to the Advanced Treasure Hunt Game with 10 Levels!")
    
    for level, size in enumerate(board_sizes):
        attempts = 3  # More attempts for higher complexity
        board, treasure_x, treasure_y = generate_board(size)
        
        print(f"\nLevel {level + 1}")
        print("Here is the initial treasure map. Memorize it quickly!")
        display_board(board)
        
        time.sleep(3)  # Show the treasure map fboard = [['*' for _ in range(size)] for _ in range(size)]or 3 seconds
        
        # Hide the treasure by replacing 'T' with '*'
        board[treasure_x][treasure_y] = '*'
        
        # Clear the console (works in most environments)
        print("\033[H\033[J")
        
        while attempts > 0:
            display_board(board)
            try:
                guess_x = int(input(f"Enter the row number (0 to {size - 1}): "))
                guess_y = int(input(f"Enter the column number (0 to {size - 1}): "))
            except ValueError:
                print("Please enter valid numbers!")
                continue
            
            if 0 <= guess_x < size and 0 <= guess_y < size:
                if check_guess(treasure_x, treasure_y, guess_x, guess_y):
                    print("Congratulations! You found the treasure!")
                    if level < len(board_sizes) - 1:
                        print("Solve this puzzle to move to the next level:")
                        if ask_puzzle():
                            print("Correct! Moving to the next level...")
                            break
                        else:
                            print("Wrong answer! Try finding the treasure again.")
                    else:
                        print("You have completed all levels. You are the ultimate treasure hunter!")
                        return
                else:
                    board[guess_x][guess_y] = 'X'
                    attempts -= 1
                    clue = provide_clue(treasure_x, treasure_y, guess_x, guess_y)
                    print(f"Wrong guess! {clue} You have {attempts} attempts left.")
            else:
                print("Please enter numbers within the board range!")
        
        if attempts == 0:
            print("Game over! You've used all your attempts.")
            print(f"The treasure was at ({treasure_x}, {treasure_y}). Better luck next time!")
            return

play_game()
