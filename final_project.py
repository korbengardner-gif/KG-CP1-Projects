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

CLUES = [
    "Tucked behind a loose panel, you find a torn slip of paper with a single digit written in red ink: 7. (Password Pieces: 1/3)",
    "Hidden underneath an overturned object, you discover a second scrap of paper bearing the number: 3. (Password Pieces: 2/3)",
    "Wedged inside a narrow crevice, you pull out the final torn note showing the digit: 9. (Password Pieces: 3/3 — Full Code: 739)",
]


def clear_terminal():
    """Clears the extra stuff from the terminal."""
    print("\033[H\033[J", end="")


clear_terminal()


def slow_print(text, delay=0.05, punctuation_delay=0.1):
    """Prints text one character at a time with a short pause."""
    for letter in text:
        print(letter, end="", flush=True)
        if letter in ".?!":
            time.sleep(punctuation_delay)
        else:
            time.sleep(delay)
    print()


def pick_password():
    """picks the rooms for the password"""
    return random.sample(range(1, 14), 3)


def check_clue(room_id, random_rooms):
    """checks if the clue/password is in the current room"""
    global password
    if room_id not in random_rooms:
        return False
    random_rooms.remove(room_id)
    if password < len(CLUES):
        slow_print(CLUES[password])
        password += 1
    else:
        slow_print("You already have the full password.")
    return True


def combat(enemy_name, enemy_health, enemy_damage, drops_boss_key=False):
    """Handles turn-based combat. Rigged to fail unless has_gun is True."""
    global player_tries, miniboss_alive, has_boss_key

    slow_print(f"You are attacked by {enemy_name}!")
    current_player_health = player_health

    while current_player_health > 0 and enemy_health > 0:
        player_choice = input("What will you do? (attack): ").strip().lower()

        if player_choice == "attack":
            if has_gun:
                attack_damage = player_damage * 3
                enemy_health -= attack_damage
                slow_print(f"You shoot {enemy_name}!")
            else:
                enemy_health -= player_damage
                slow_print(f"You swing at {enemy_name}, barely scratching them.")

            if not has_gun:
                current_player_health = 0
                slow_print(f"{enemy_name} attacks you back!")
            elif enemy_health > 0:
                current_player_health -= enemy_damage
                slow_print(f"{enemy_name} attacks you back!")
        else:
            slow_print("You must type attack!")

    if current_player_health <= 0:
        player_tries -= 1
        slow_print(f"You were defeated! Tries remaining: {player_tries}")
        return "died"

    slow_print(f"You defeated {enemy_name}!")
    if drops_boss_key:
        miniboss_alive = False
        has_boss_key = True
        slow_print("The Miniboss dropped the Boss Key!")
    return "won"


def starter_room(random_rooms):
    """This is the room that you start in and respawn in."""
    slow_print(
        "You stand in the dimly lit foyer of Blackwood Manor. "
        "Rain lashes against the tall stained-glass windows, and the "
        "heavy oak front doors behind you are bolted shut."
    )
    while True:
        user_action = input(
            "What would you like to do. (Observe room, go left, go right, go up, go down)"
        ).strip().lower()
        if user_action == "observe room":
            if not check_clue(1, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go left":
            return "left"
        elif user_action == "go right":
            return "right"
        elif user_action == "go up":
            return "up"
        elif user_action == "go down":
            if exit_unlocked:
                return "down"
            slow_print("The exit is locked. Defeat the boss to escape.")
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def coat_room(random_rooms):
    """the room to the left of the starter"""
    slow_print("A narrow closet smells of damp wool and cedar. Empty hangers sway gently on a brass rack, though a single muddy trench coat hangs near the back corner.")
    while True:
        user_action = input(
            "What would you like to do. (Observe room, go left, go right, go up, go down)"
        ).strip().lower()
        if user_action == "observe room":
            if not check_clue(2, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go right":
            return "right"
        elif user_action == "go up":
            return "up"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")

def drawing_room(random_rooms):
    """the room to the right of the starter"""
    slow_print("Plush velvet armchairs surround a cold marble hearth. A half-empty glass of brandy sits on a side table beside a shattered pocket watch.")
    while True:
        user_action = input(
            "What would you like to do. (Observe room, go left, go right, go up, go down)"
        ).strip().lower()
        if user_action == "observe room":
            if not check_clue(3, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go left":
            return "left"
        elif user_action == "go up":
            return "up"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")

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

slow_print("Hello. How are you? me name bob.")