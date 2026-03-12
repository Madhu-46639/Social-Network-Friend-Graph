class SocialNetwork:

    def __init__(self):
        self.graph = {}

    def add_user(self, user):
        if user not in self.graph:
            self.graph[user] = []
            print(user, "added to network")
        else:
            print("User already exists")

    def add_friend(self, user1, user2):

        if user1 not in self.graph or user2 not in self.graph:
            print("User not found")
            return

        if user2 not in self.graph[user1]:
            self.graph[user1].append(user2)
            self.graph[user2].append(user1)
            print(user1, "and", user2, "are now friends")

    def show_friends(self, user):

        if user in self.graph:
            print("Friends of", user, ":", self.graph[user])
        else:
            print("User not found")

    def suggest_friends(self, user):

        if user not in self.graph:
            print("User not found")
            return

        suggestions = set()

        for friend in self.graph[user]:
            for f in self.graph[friend]:
                if f != user and f not in self.graph[user]:
                    suggestions.add(f)

        print("Suggested friends:", list(suggestions))


network = SocialNetwork()

while True:

    print("\n1 Add User")
    print("2 Add Friend")
    print("3 Show Friends")
    print("4 Suggest Friends")
    print("5 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        user = input("Enter username: ")
        network.add_user(user)

    elif choice == "2":
        u1 = input("Enter first user: ")
        u2 = input("Enter second user: ")
        network.add_friend(u1, u2)

    elif choice == "3":
        user = input("Enter username: ")
        network.show_friends(user)

    elif choice == "4":
        user = input("Enter username: ")
        network.suggest_friends(user)

    elif choice == "5":
        break

    else:
        print("Invalid choice")
