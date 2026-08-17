ranks = ['A','2','3','4','5','6','7','8','9','10','J','Q','K']
suits=['Hearts','Diamonds','Clubs','Spades']

deck = [rank + " of " + suit for suit in suits for rank in ranks]

print(deck)

import random
random.shuffle(deck)

try:
    players = int(input("Enter the number of players: "))
except ValueError:
    print("Please enter a valid number")
    exit()

if players <= 0 or players > 52:
    print("Number of players must be between 1 and 52")
    exit()

if len(deck) % players !=0:
    print("Cards cannot be distributed equally")
    exit()

cards_per_player = len(deck) // players

hands=[]

score = [0]* players

for i in range(players):
    start = i * cards_per_player
    end = (i+1)* cards_per_player
    hands.append(deck[start:end])

for i in range(players):
    print(f"\nPlayer{i+1}:")
    for card in hands[i]:
        print(card)

values = {
    'A':14, '2':2, '3':3, '4':4, '5':5, '6':6, '7':7, '8':8, '9':9, '10':10, 'J':11, 'Q':12, 'K':13
}

for r in range(cards_per_player):
    print(f"\n--- Round {r+1} ---")

    played_cards = []

    for i in range(players):
        card = random.choice(hands[i])   
        hands[i].remove(card)           
        played_cards.append(card)
        print(f"Player {i+1}: {card}")

    try:
        winner = int(input("Enter the round winner (player number): ")) - 1
    except ValueError:
            print("Please enter a valid player number")
    exit()

    if winner < 0 or winner >= players:
        print("Invalid player number")
        exit()

    score[winner] += 1
    print(f"Round Winner: Player {winner + 1}") 
print("\nFinal Scores:")
for i in range(players):
    print(f"Player {i+1}: {score[i]}")

max_score = max(score)
winner = score.index(max_score)

print(f"\nOverall Winner: Player {winner+1}")