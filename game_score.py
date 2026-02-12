#Code:

player = input("Enter the player's name: ")
gplayed = int(input("Enter the number of games played: "))
totscore = int(input("Enter the total score achieved: "))
avgscore = totscore/gplayed

print(f"Player: {player}")
print(f"Games Played: {gplayed}")
print(f"Total Score: {totscore}")
print(f"Average Score: {avgscore}")