class Scoreboard:
    def __init__(self, team1, team2, sport="Cricket"):
        self.team1 = {"name": team1, "score": 0}
        self.team2 = {"name": team2, "score": 0}
        self.sport = sport

    def update_score(self, team, points):
        if team == 1:
            self.team1["score"] += points
        elif team == 2:
            self.team2["score"] += points
        else:
            print("Invalid team number!")

    def display_score(self):
        print(f"\n--- Live {self.sport} Scoreboard ---")
        print(f"{self.team1['name']} : {self.team1['score']}")
        print(f"{self.team2['name']} : {self.team2['score']}")
        print("-----------------------------")

    def result(self):
        print("\n--- Match Result ---")
        if self.team1["score"] > self.team2["score"]:
            print(f"🏆 {self.team1['name']} wins!")
        elif self.team2["score"] > self.team1["score"]:
            print(f"🏆 {self.team2['name']} wins!")
        else:
            print("🤝 Match Drawn!")

# ------------------- Main Program -------------------
print("Welcome to Sports Scoreboard!")
sport = input("Enter Sport (Cricket/Football/etc): ")
team1 = input("Enter Team 1 name: ")
team2 = input("Enter Team 2 name: ")

board = Scoreboard(team1, team2, sport)

while True:
    print("\n1. Update Score")
    print("2. Display Score")
    print("3. End Match")
    choice = input("Choose: ")

    if choice == "1":
        t = int(input("Which team? (1/2): "))
        p = int(input("Enter points/runs/goals to add: "))
        board.update_score(t, p)
    elif choice == "2":
        board.display_score()
    elif choice == "3":
        board.display_score()
        board.result()
        break
    else:
        print("Invalid choice! Try again.")
