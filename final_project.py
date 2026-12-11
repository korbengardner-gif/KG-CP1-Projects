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
boss_alive = True
stair_unlocked = False
password_entered = False
boss_key_used = False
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


def slow_print(text, delay=0.01, punctuation_delay=0.1):
    """Prints text one character at a time with a short pause."""
    for letter in text:
        print(letter, end="", flush=True)
        if letter in ".?!":
            time.sleep(punctuation_delay)
        else:
            time.sleep(delay)
    print()


def pick_password_rooms():
    """picks 3 unique rooms from 1 to 14 for the password (excluding 15, the Boss Room)"""
    return random.sample(range(1, 15), 3)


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
    slow_print("You stand in the dimly lit foyer of Blackwood Manor. Rain lashes against the tall stained-glass windows, and the heavy oak front doors behind you are bolted shut.")
    while True:
        user_action = input("What would you like to do. (Observe room, go left, go right, go up, go down)").strip().lower()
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
                return "win_game"
            else:
                slow_print("The exit is locked. Defeat the boss to escape.")
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def coat_room(random_rooms):
    """the room to the left of the starter"""
    slow_print("A narrow closet smells of damp wool and cedar. Empty hangers sway gently on a brass rack, though a single muddy trench coat hangs near the back corner.")
    while True:
        user_action = input("What would you like to do. (Observe room, go right, go up)").strip().lower()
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
        user_action = input("What would you like to do. (Observe room, go left, go up)").strip().lower()
        if user_action == "observe room":
            if not check_clue(3, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go left":
            return "left"
        elif user_action == "go up":
            return "up"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def dining_room(random_rooms):
    """The room above the start"""
    slow_print("A long mahogany table is set for a dinner that was never eaten. Tarnished silverware gleams under a flickering chandelier, and one chair lies overturned on the rug.")
    while True:
        user_action = input("What would you like to do. (Observe room, go left, go right, go up, go down)").strip().lower()
        if user_action == "observe room":
            if not check_clue(4, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go left":
            return "left"
        elif user_action == "go right":
            return "right"
        elif user_action == "go up":
            return "up"
        elif user_action == "go down":
            return "down"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def library(random_rooms):
    """the room left of the dining room"""
    slow_print("Floor-to-ceiling bookshelves tower over a dusty reading desk. Scattered leather-bound volumes cover the floor, as if someone searched the shelves in a hurry.")
    while True:
        user_action = input("What would you like to do. (Observe room, go right, go up, go down)").strip().lower()
        if user_action == "observe room":
            if not check_clue(5, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go right":
            return "right"
        elif user_action == "go up":
            return "up"
        elif user_action == "go down":
            return "down"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def kitchen(random_rooms):
    """the room right of the dining room"""
    slow_print("Copper pots hang above a cold iron stove. A chopping block rests on the center island, and the faint scent of bitter almonds lingers in the air.")
    while True:
        user_action = input("What would you like to do. (Observe room, go left,go up, go down)").strip().lower()
        if user_action == "observe room":
            if not check_clue(6, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go left":
            return "left"
        elif user_action == "go up":
            return "up"
        elif user_action == "go down":
            return "down"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def courtyard(random_rooms):
    """the area above the upper downstairs rooms, holds the Stairs Key"""
    global has_stairs_key
    slow_print("Cold night air hits your face in the overgrown stone courtyard. Ivy climbs the brick walls, and moonlight reflects off a cracked marble fountain in the center.")
    while True:
        user_action = input("What would you like to do. (Observe room, enter library, enter dining room)").strip().lower()
        if user_action == "observe room":
            found_clue = check_clue(7, random_rooms)
            if not has_stairs_key:
                has_stairs_key = True
                slow_print("Glinting beneath the dead leaves inside the dry fountain, you spot a heavy iron key. You picked up the Stairs Key!")
            elif not found_clue:
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "enter library":
            return "enter library"
        elif user_action == "enter dining room":
            return "enter dining room"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def stairs_up(random_rooms):
    """The stairs to go up"""
    global stair_unlocked
    if not stair_unlocked:
        slow_print("A sweeping grand staircase rises into the shadows of the upper floor, blocked halfway up by a heavy wrought-iron security gate.")
    else:
        slow_print("A sweeping grand staircase rises into the shadows of the upper floor. The heavy wrought-iron security gate sits wide open.")
    while True:
        user_action = input("What would you like to do. (Observe room, go upstairs, go down)").strip().lower()
        if user_action == "observe room":
            found_clue = check_clue(8, random_rooms)
            if has_stairs_key and not stair_unlocked:
                stair_unlocked = True
                slow_print("You slide the heavy iron key into the wrought-iron gate. With a loud metallic clank, the gate swings open—the stairs to the second floor are now unlocked!")
            elif not found_clue:
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go upstairs":
            if stair_unlocked:
                return "upstairs"
            else:
                slow_print("The wrought-iron gate is locked tight. You need to find the key and unlock it before heading upstairs.")
        elif user_action == "go down":
            return "down"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def stairs_down(random_rooms):
    """the stairs to go down"""
    slow_print("You stand at the top of the grand staircase. The floorboards creak beneath your boots, and a cold draft blows down the upstairs corridor.")
    while True:
        user_action = input("What would you like to do. (Observe room, exit room, go downstairs)").strip().lower()
        if user_action == "observe room":
            if not check_clue(9, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "exit room":
            return "exit room"
        elif user_action == "go downstairs":
            return "downstairs"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def display_room(random_rooms):
    """the room left of stairs(down), holds the Gun"""
    global has_gun
    slow_print("Glass display cases line the walls, showcasing antique blades, shields, and firearms from centuries past. One central case has its glass cover cracked open.")
    while True:
        user_action = input("What would you like to do. (Observe room, go left, go up, go down)").strip().lower()
        if user_action == "observe room":
            found_clue = check_clue(10, random_rooms)
            if not has_gun:
                has_gun = True
                slow_print("Reaching inside the cracked glass case, your fingers close around a cold steel revolver loaded with six rounds. You acquired the Gun!")
            elif not found_clue:
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go left":
            return "left"
        elif user_action == "go up":
            return "up"
        elif user_action == "go down":
            return "down"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def study_room(random_rooms):
    """the room above the display room"""
    slow_print("A massive oak desk dominates the private study. Torn blueprints and burned letters fill the fireplace grate, and a wall safe hangs open behind a tilted painting.")
    while True:
        user_action = input("What would you like to do. (Observe room, go down, go left, go right)").strip().lower()
        if user_action == "observe room":
            if not check_clue(11, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go down":
            return "down"
        elif user_action == "go left":
            return "left"
        elif user_action == "go right":
            return "right"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def guest_room(random_rooms):
    """The room below the display room, and the miniboss fight"""
    global miniboss_alive, has_boss_key
    if miniboss_alive:
        slow_print("The guest suite is neat except for deep scuff marks dragged across the hardwood floor. A shadowy figure steps out from behind the canopy bed, blocking your path.")
        result = combat("Miniboss", 30, 15)
        if result == "died":
            return "respawn"
        else:
            miniboss_alive = False
            has_boss_key = True
            slow_print("The enforcer collapses to the floor. Searching his coat, you pull out an ornate brass key—you got the Boss Key!")
    else:
        slow_print("The guest suite is quiet now, with the defeated enforcer lying near the canopy bed.")
    while True:
        user_action = input("What would you like to do. (Observe room, go left, go up)").strip().lower()
        if user_action == "observe room":
            if not check_clue(12, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go left":
            return "left"
        elif user_action == "go up":
            return "up"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def observatory(random_rooms):
    """the room left of display room"""
    slow_print("A domed glass ceiling reveals the storm clouds above. A brass telescope points toward the horizon, surrounded by star charts covered in frantic red ink.")
    while True:
        user_action = input("What would you like to do. (Observe room, go right, go up)").strip().lower()
        if user_action == "observe room":
            if not check_clue(13, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "go right":
            return "right"
        elif user_action == "go up":
            return "up"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def trophy_room(random_rooms):
    """the sole entrance to the boss room"""
    global password_entered, boss_key_used
    slow_print("Mounted hunting trophies and silver cups line the wood-paneled walls. Along the south wall, a seamless stone panel hides a recessed keypad and an iron keyhole.")
    while True:
        user_action = input("What would you like to do. (Observe room, enter password, use boss key, go right, go down)").strip().lower()
        if user_action == "observe room":
            if not check_clue(14, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "enter password":
            if password_entered:
                slow_print("The keypad's green light is already lit.")
            elif password >= 3:
                password_entered = True
                slow_print("You punch in 7-3-9 on the keypad. A green light flashes and a heavy deadbolt slides back inside the wall!")
            else:
                slow_print("You don't have all three pieces of the password yet. Keep searching the manor.")
        elif user_action == "use boss key":
            if boss_key_used:
                slow_print("The ornate Boss Key is already turned in the keyhole.")
            elif has_boss_key:
                boss_key_used = True
                slow_print("You turn the ornate Boss Key in the iron keyhole. Gears grind behind the paneling as the secret passage to the Master Bedroom slides open!")
            else:
                slow_print("You don't have the Boss Key yet. Someone upstairs must be guarding it.")
        elif user_action == "go right":
            return "right"
        elif user_action == "go down":
            if password_entered and boss_key_used:
                return "down"
            else:
                slow_print("The secret passage won't budge. You need both the full password and the Boss Key to open it.")
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")


def boss_room(random_rooms):
    """The Master Bedroom (Final Boss Fight)"""
    global boss_alive, exit_unlocked
    if boss_alive:
        slow_print("You step through the secret passage into the lavish master bedroom. Standing beside the window stands the mastermind of the murder, waiting for you.")
        result = combat("Final Boss", 60, 20)
        if result == "died":
            return "respawn"
        else:
            boss_alive = False
            exit_unlocked = True
            slow_print("The mastermind falls to the ground, defeated. A remote latch clicks loudly—the front doors downstairs are now unlocked!")
    else:
        slow_print("The master bedroom is silent now, with the defeated mastermind lying near the window.")
    while True:
        user_action = input("What would you like to do. (Observe room, go up)").strip().lower()
        if user_action == "observe room":
            slow_print("You search the lavish bedroom, but everything you need to escape is downstairs—head back to the foyer!")
        elif user_action == "go up":
            return "up"
        else:
            slow_print("That isn't an option. Maybe you typed it wrong")

def change_room(current_room, direction):
    """Takes current room and direction, returns the next room string"""
    map_connections = {
        "starter_room": {"up": "dining_room", "left": "coat_room", "right": "drawing_room"},
        "coat_room": {"right": "starter_room", "up": "library"},
        "drawing_room": {"left": "starter_room", "up": "kitchen"},
        "dining_room": {"down": "starter_room", "left": "library", "up": "courtyard", "right": "kitchen"},
        "library": {"down": "coat_room", "right": "dining_room", "up": "courtyard"},
        "kitchen": {"down": "drawing_room", "left": "dining_room", "up": "stairs_up"},
        "courtyard": {"enter library": "library", "enter dining room": "dining_room"},
        "stairs_up": {"down": "kitchen", "upstairs": "stairs_down"},
        "stairs_down": {"downstairs": "stairs_up", "exit room": "display_room"},
        "display_room": {"up": "stairs_down", "down": "guest_room", "left": "study_room"},
        "study_room": {"down": "observatory", "left": "trophy_room", "right": "display_room"},
        "guest_room": {"up": "display_room", "left": "observatory"},
        "observatory": {"up": "study_room", "right": "guest_room"},
        "trophy_room": {"right": "study_room", "down": "boss_room"},
        "boss_room": {"up": "trophy_room"},
    }
    return map_connections[current_room][direction]


def main():
    random_rooms = pick_password_rooms()
    current_room = "starter_room"

    rooms = {
        "starter_room": starter_room,
        "coat_room": coat_room,
        "drawing_room": drawing_room,
        "dining_room": dining_room,
        "library": library,
        "kitchen": kitchen,
        "courtyard": courtyard,
        "stairs_up": stairs_up,
        "stairs_down": stairs_down,
        "display_room": display_room,
        "study_room": study_room,
        "guest_room": guest_room,
        "observatory": observatory,
        "trophy_room": trophy_room,
        "boss_room": boss_room,
    }

    while player_tries > 0 and current_room != "win_game":
        action = rooms[current_room](random_rooms)

        if action == "respawn":
            current_room = "starter_room"
        elif action == "win_game":
            current_room = "win_game"
        else:
            clear_terminal()
            current_room = change_room(current_room, action)

    if player_tries == 0:
        slow_print("You have fallen for the final time. The secrets of Blackwood Manor remain buried forever. GAME OVER.")
    else:
        slow_print("You push open the heavy oak doors and step out into the cool morning air. You solved the murder and escaped Blackwood Manor alive. YOU WIN!")


if __name__ == "__main__":
    main()
