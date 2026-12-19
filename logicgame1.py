import random

class DoorGame:
    def __init__(self, iterations=1000000):
        self.iterations = iterations
        self.doors = ["door1", "door2", "door3"]
        self.WinDoor = random.choice(self.doors)

    def question_riddle(self):
        guess = 0

        while True:
            print("You are in the first room here every action you take is simulated a million times. A monster is chasing you. You suddenly see 3 doors in front of you, guarded by 3 guards. You have heard that one of them is the Truth teller, one is a Liar, and one could be both based on his mood. Unfortunately, you only have time for one question to the first one that comes towards you, but you don't really know which of the three he is. Only one door leads to freedom.")
            print("Type your question, or 'hint1', 'hint2', or 'exit':")
            answer = input().strip().lower()
            guess += 1

            if any(phrase in answer for phrase in ["based on each one of you", "you and the other", "each one", "if i asked all of you", "if i asked everybody"]):
                print("That is good. Now choose your door carefully.")
                print(f"It took you {guess} guesses.")
                break
            elif answer == 'hint1':
                print("Try asking about every guard.")
            elif answer == 'hint2':
                print("Make a direct question about the freedom door based on everyone's answer.")
            elif answer == 'exit':
                break
            else:
                print("You have millions of tries, you can always google it or ask AI.")

        return guess, answer

    def pointing_system(self):
        door_counts = {"door1": 0, "door2": 0, "door3": 0}
        guardians = ["Truth teller", "Liar", "Random"]
        random.shuffle(guardians)

        for guardian in guardians:
            if guardian == "Truth teller":
                for door in door_counts:
                    door_counts[door] += 2
            elif guardian == "Liar":
                for door in door_counts:
                    if door != self.WinDoor:
                        door_counts[door] += 3
                    else:
                        door_counts[door] += 1
            else:
                option = random.choice([1, 2])
                if option == 1:
                    door_counts[self.WinDoor] += 1
                    for door in door_counts:
                        if door != self.WinDoor:
                            door_counts[door] += 2
                else:
                    door_counts[self.WinDoor] += 2
                    for door in door_counts:
                        if door != self.WinDoor:
                            door_counts[door] += 1

        return door_counts

    def run_simulation(self):
        total_counts = {"door1": 0, "door2": 0, "door3": 0}

        for _ in range(self.iterations):
            door_counts = self.pointing_system()
            for door in total_counts:
                total_counts[door] += door_counts[door]

        total_points = sum(total_counts.values())
        probabilities = {door: (total_counts[door] / total_points) * 100 for door in self.doors}

        return probabilities

    def play_game(self):
        guess, answer = self.question_riddle()
        if answer == 'exit':
            return

        probabilities = self.run_simulation()

        print("Probabilities of each door leading to freedom based on the simulation:")
        for door, prob in probabilities.items():
            print(f"{door}: {prob:.6f}%")

        print("\nChoose a door (door1, door2, or door3) and see if you find freedom!")
        player_choice = input("Enter your choice: ")

        if player_choice == self.WinDoor:
            print("Congratulations! You have chosen the door to freedom!")
        else:
            print(f"Sorry, the door to freedom was {self.WinDoor}. Better luck next time!")

if __name__ == "__main__":
    game = DoorGame()
    game.play_game()
