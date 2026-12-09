#KG Final Project 

import random
import time

player_health = 50
player_damage = 10
player_tries = 3
password = 0
has_stairs_key = False
has_boss_key = False
has_gun = False
miniboss_alive = True
stair_unlocked = False
boss_password_door = False
exit_unlocked = False



def clear_terminal():
    """Clears the extra stuff from the terminal."""
    print("\033[H\033[J", end="")

clear_terminal()

def slow_print(text, delay=0.05, punctuation_delay=0.1):
    """prints text one word at a time with a short pause so it doesn't appear all at once"""
    for letter in text:
        print(letter, end="", flush=True)
        if letter in ".?!":
            time.sleep(punctuation_delay)
        else:
            time.sleep(delay)
    print()

def pick_password():
    possible_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
    random_rooms = []
    random_numbers = random.sample(possible_numbers, 3)
    random_rooms.extend(random_numbers)
    return random_rooms

def combat(enemy_name, enemy_health, enemy_damage):
    """Handles turn-based combat. Rigged to fail unless has_gun is True."""
    global player_tries, miniboss_alive, has_boss_key

    print(f"You are attacked by {enemy_name}!")
    current_player_health = player_health

    while current_player_health > 0 and enemy_health > 0:
        player_choice = input("What will you do? (attack): ").lower()

        if player_choice == "attack":
            if has_gun:
                attack_damage = player_damage * 3  # Gun boosts damage so player can win
                enemy_health -= attack_damage
                print(f"You shoot {enemy_name}!")
            else:
                enemy_health -= player_damage
                print(f"You swing at {enemy_name}, barely scratching them.")

            if enemy_health > 0:
                if not has_gun:
                    current_player_health = 0  # Rigged one-shot kill without the gun
                else:
                    current_player_health -= enemy_damage
                print(f"{enemy_name} attacks you back!")
        else:
            print("You must type attack!")

    if current_player_health <= 0:
        player_tries -= 1
        print(f"You were defeated! Tries remaining: {player_tries}")
        return "died"
    else:
        print(f"You defeated {enemy_name}!")
        if enemy_name == "Miniboss":
            miniboss_alive = False
            has_boss_key = True
            print("The Miniboss dropped the Boss Key!")
        return "won"


def starter_room():
    pass

def coat_room():
    pass

def drawing_room():
    pass

def dining_room():
    pass

def library():
    pass

def kitchen():
    pass

def courtyard():
    pass

def stairs_up():
    pass

def stairs_down():
    pass

def display_room():
    pass

def study():
    pass

def guest_room():
    pass

def observatory():
    pass

def trophy_room():
    pass

def boss_room():
    pass

def change_rooms():
    pass

def main():
    pass

slow_print("Hello. How are you?")