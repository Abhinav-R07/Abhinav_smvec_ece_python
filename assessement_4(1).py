
N = int(input())

cards = []

# Get card values
for i in range(N):
    card = int(input())
    cards.append(card)

score_a = 0
score_b = 0

# Start the game
for i in range(N):

    # Identify the player's turn
    if i % 2 == 0:
        player = "A"
    else:
        player = "B"

    # Identify the high card
    match cards[i]:
        case 1:
            points = 4
        case 13:
            points = 3
        case 12:
            points = 2
        case 11:
            points = 1
        case _:
            points = 0

    # Calculate remaining cards
    remaining = N - i - 1

    # Check whether enough cards remain
    if points > 0 and remaining >= points:

        high_card_found = 0

        # Check the next required cards
        for j in range(i + 1, i + points + 1):

            if cards[j] == 1 or cards[j] == 11 or cards[j] == 12 or cards[j] == 13:
                high_card_found = 1
                break

        # Award points
        if high_card_found == 0:

            if player == "A":
                score_a += points
            else:
                score_b += points

# Display final scores
print("Player B: " + str(score_b) + "point(s)")
print("Player A: " + str(score_a) + "point(s)")
