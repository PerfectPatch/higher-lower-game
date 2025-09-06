import game_data, random, art
print(art.logo)

def right_answer(dict_1, dict_2):
    if dict_1['follower_count'] > dict_2['follower_count']:
        return dict_1
    else:
        return dict_2

count_of_tryes = 0
the_same = 0

self_a = random.choice(game_data.data)
game_data.data.remove(self_a)
self_b = random.choice(game_data.data)
game_data.data.remove(self_b)

while True:


    print(f"Compare A: {self_a["name"]}, a {self_a["description"]}, "
          f"from {self_a["country"]} {self_a['follower_count']}.\n{art.vs}\n"
          f"Compare B: {self_b["name"]}, a {self_b["description"]}, from {self_b["country"]} "
          f"{self_b['follower_count']}.")

    player_choice = input("Who has more followers? Type 'A' or 'B': ")
    if player_choice == "A":
        player_choice = self_a
    else:
        player_choice = self_b


    if right_answer(self_a, self_b) == player_choice:
        count_of_tryes += 1
        print(f"You're right! Current score: {count_of_tryes}")

        if the_same < 2:
            #If you right turn right_answer up
            self_a = right_answer(self_a, self_b)
            self_b = random.choice(game_data.data)
            the_same += 1
        else:
            the_same = 0
            #If right_answer repeat 3 times
            self_a = random.choice(game_data.data)
            game_data.data.remove(self_a)
            self_b = random.choice(game_data.data)
            game_data.data.remove(self_b)


    else:
        print(f"Sorry, that's wrong. Final score: {count_of_tryes}")
        break


