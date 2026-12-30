import random

MOVES = ["Rock", "Paper", "Scissors"]
COUNTERS = {"Rock": "Paper", "Paper": "Scissors", "Scissors": "Rock"}


def get_player_move():
    while True:
        move = input("\nEnter your move (Rock, Paper, Scissors): ").strip().capitalize()
        if move in MOVES:
            return move
        print("Invalid input. Please choose Rock, Paper, or Scissors.")


def get_ai_move(history):
    if len(history) < 3:
        return random.choice(MOVES)

    recent_pattern = history[-2:]
    for i in range(len(history) - 3):
        if history[i : i + 2] == recent_pattern:
            predicted_move = history[i + 2]
            return COUNTERS[predicted_move]

    most_common_move = max(set(history), key=history.count)
    return COUNTERS[most_common_move]


def determine_winner(player, ai):
    if player == ai:
        return "Tie"
    elif (
        (player == "Rock" and ai == "Scissors")
        or (player == "Scissors" and ai == "Paper")
        or (player == "Paper" and ai == "Rock")
    ):
        return "Player"
    else:
        return "AI"


def play_game():
    player_score = 0
    ai_score = 0
    player_history = []

    print("=== Rock, Paper, Scissors ===")

    while True:
        player_move = get_player_move()
        ai_move = get_ai_move(player_history)

        player_history.append(player_move)

        print(f"You chose: {player_move} | AI chose: {ai_move}")

        winner = determine_winner(player_move, ai_move)
        if winner == "Player":
            print("Result: You win this round!")
            player_score += 1
        elif winner == "AI":
            print("Result: AI wins this round!")
            ai_score += 1
        else:
            print("Result: It's a tie!")

        print(f"Score -> You: {player_score} | AI: {ai_score}")

        play_again = input("\nPlay another round? (y/n): ").strip().lower()
        if play_again != "y":
            print("\nThanks for playing! Final Score:")
            print(f"You: {player_score} | AI: {ai_score}")
            break


if __name__ == "__main__":
    play_game()
