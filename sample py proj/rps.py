import random
from typing import Optional, Tuple


VALID_CHOICES = ("rock", "paper", "scissors")


def normalize_choice(raw_text: str) -> Optional[str]:

    if not raw_text:
        return None

    text = raw_text.strip().lower()

    if text in VALID_CHOICES:
        return text

    if text in ("r", "ro", "roc"):
        return "rock"
    if text in ("p", "pa", "pap"):
        return "paper"
    if text in ("s", "sc", "sci", "scis", "sciss", "scissor", "scisso"):
        return "scissors"

    return None


def decide_winner(player: str, computer: str) -> str:

    if player == computer:
        return "tie"

    wins_against = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper",
    }

    return "win" if wins_against[player] == computer else "lose"


def play_round(user_input: str) -> Tuple[Optional[str], Optional[str], Optional[str]]:

    player_choice = normalize_choice(user_input)
    if player_choice is None:
        return None, None, None

    computer_choice = random.choice(list(VALID_CHOICES))
    outcome = decide_winner(player_choice, computer_choice)
    return player_choice, computer_choice, outcome


def main() -> None:

    print("Rock, Paper, Scissors — type r/p/s or full word, 'q' to quit.")

    user_wins = 0
    computer_wins = 0
    ties = 0

    while True:
        raw = input("Your choice (rock/paper/scissors | r/p/s | q to quit): ")
        if raw.strip().lower() in ("q", "quit", "exit"):
            break

        player_choice, computer_choice, outcome = play_round(raw)
        if player_choice is None:
            print("Invalid input. Please enter rock, paper, scissors, or r/p/s.")
            continue

        print(f"You chose: {player_choice} | Computer chose: {computer_choice}")

        if outcome == "win":
            user_wins += 1
            print("You win this round! 🎉")
        elif outcome == "lose":
            computer_wins += 1
            print("You lose this round.")
        else:
            ties += 1
            print("It's a tie.")

        print(f"Score => You: {user_wins}  Computer: {computer_wins}  Ties: {ties}\n")

    print("Thanks for playing!")
    print(f"Final Score => You: {user_wins}  Computer: {computer_wins}  Ties: {ties}")


if __name__ == "__main__":
    main()


