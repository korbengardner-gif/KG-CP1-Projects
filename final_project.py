#KG Final Project 

import readchar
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
    """Checks if a clue is in the current room"""
    global password
    if room_id in random_rooms:
        random_rooms.remove(room_id)
        if password < len(clues):
            slow_print(clues[password])
            password += 1
        else:
            slow_print("You already have the full password.")
        return True
    else:
        return False


def combat(enemy_name, enemy_health, enemy_damage, drops_boss_key=False):
    """Handles turn-based combat. Rigged to fail unless has_gun is True."""
    global player_tries, miniboss_alive, has_boss_key

    slow_print(f"You are attacked by {enemy_name}!")
    current_player_health = player_health

    while current_player_health > 0 and enemy_health > 0:
        slow_print("What will you do? (Attack-E, Flee-F): ")
        player_choice = readchar.readkey().strip().upper()
        
        if player_choice == "F":
            return "dead"
        elif player_choice == "E":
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
        slow_print("What would you like to do. (search-E, left-A, right-D, up-W, down-S)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            if not check_clue(1, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "A":
            return "left"
        elif user_action == "D":
            return "right"
        elif user_action == "W":
            return "up"
        elif user_action == "S":
            if exit_unlocked:
                return "win_game"
            else:
                slow_print("The exit is locked. Defeat the boss to escape.")
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def coat_room(random_rooms):
    """the room to the left of the starter"""
    slow_print("A narrow closet smells of damp wool and cedar. Empty hangers sway gently on a brass rack, though a single muddy trench coat hangs near the back corner.")
    while True:
        slow_print("What would you like to do. (search-E, right-D, up-W)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            if not check_clue(2, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "D":
            return "right"
        elif user_action == "W":
            return "up"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def drawing_room(random_rooms):
    """the room to the right of the starter"""
    slow_print("Plush velvet armchairs surround a cold marble hearth. A half-empty glass of brandy sits on a side table beside a shattered pocket watch.")
    while True:
        slow_print("What would you like to do. (search-E, left-A, up-W)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            if not check_clue(3, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "A":
            return "left"
        elif user_action == "W":
            return "up"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def dining_room(random_rooms):
    """The room above the start"""
    slow_print("A long mahogany table is set for a dinner that was never eaten. Tarnished silverware gleams under a flickering chandelier, and one chair lies overturned on the rug.")
    while True:
        slow_print("What would you like to do. (search-E, left-A, right-D, up-W, down-S)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            if not check_clue(4, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "A":
            return "left"
        elif user_action == "D":
            return "right"
        elif user_action == "W":
            return "up"
        elif user_action == "S":
            return "down"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def library(random_rooms):
    """the room left of the dining room"""
    slow_print("Floor-to-ceiling bookshelves tower over a dusty reading desk. Scattered leather-bound volumes cover the floor, as if someone searched the shelves in a hurry.")
    while True:
        slow_print("What would you like to do. (search-E, right-D, up-W, down-S)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            if not check_clue(5, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "D":
            return "right"
        elif user_action == "W":
            return "up"
        elif user_action == "S":
            return "down"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def kitchen(random_rooms):
    """the room right of the dining room"""
    slow_print("Copper pots hang above a cold iron stove. A chopping block rests on the center island, and the faint scent of bitter almonds lingers in the air.")
    while True:
        slow_print("What would you like to do. (search-E, left-A, up-W, down-S)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            if not check_clue(6, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "A":
            return "left"
        elif user_action == "W":
            return "up"
        elif user_action == "S":
            return "down"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def courtyard(random_rooms):
    """the area above the upper downstairs rooms, holds the Stairs Key"""
    global has_stairs_key
    slow_print("Cold night air hits your face in the overgrown stone courtyard. Ivy climbs the brick walls, and moonlight reflects off a cracked marble fountain in the center.")
    while True:
        slow_print("What would you like to do. (search-E, down-S)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            found_clue = check_clue(7, random_rooms)
            if not has_stairs_key:
                has_stairs_key = True
                slow_print("Glinting beneath the dead leaves inside the dry fountain, you spot a heavy iron key. You picked up the Stairs Key!")
            elif not found_clue:
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "S":
            return "enter dining room"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def stairs_up(random_rooms):
    """The stairs to up"""
    global stair_unlocked
    if not stair_unlocked:
        slow_print("A sweeping grand staircase rises into the shadows of the upper floor, blocked halfway up by a heavy wrought-iron security gate.")
    else:
        slow_print("A sweeping grand staircase rises into the shadows of the upper floor. The heavy wrought-iron security gate sits wide open.")
    while True:
        slow_print("What would you like to do. (search-E, upstairs-W, down-S)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            found_clue = check_clue(8, random_rooms)
            if has_stairs_key and not stair_unlocked:
                stair_unlocked = True
                slow_print("You slide the heavy iron key into the wrought-iron gate. With a loud metallic clank, the gate swings open—the stairs to the second floor are now unlocked!")
            elif not found_clue:
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "W":
            if stair_unlocked:
                return "upstairs"
            else:
                slow_print("The wrought-iron gate is locked tight. You need to find the key and unlock it before heading upstairs.")
        elif user_action == "S":
            return "down"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def stairs_down(random_rooms):
    """the stairs to down"""
    slow_print("You stand at the top of the grand staircase. The floorboards creak beneath your boots, and a cold draft blows down the upstairs corridor.")
    while True:
        slow_print("What would you like to do. (search-E, exit room-S, downstairs-W)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            if not check_clue(9, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "S":
            return "exit room"
        elif user_action == "W":
            return "downstairs"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def display_room(random_rooms):
    """the room below of stairs(down), holds the Gun"""
    global has_gun
    slow_print("Glass display cases line the walls, showcasing antique blades, shields, and firearms from centuries past. One central case has its glass cover cracked open.")
    while True:
        slow_print("What would you like to do. (search-E, left-A, up-W, down-S)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            found_clue = check_clue(10, random_rooms)
            if not has_gun:
                has_gun = True
                slow_print("Reaching inside the cracked glass case, your fingers close around a cold steel revolver loaded with six rounds. You acquired the Gun!")
            elif not found_clue:
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "A":
            return "left"
        elif user_action == "W":
            return "up"
        elif user_action == "S":
            return "down"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def study_room(random_rooms):
    """the room above the display room"""
    slow_print("A massive oak desk dominates the private study. Torn blueprints and burned letters fill the fireplace grate, and a wall safe hangs open behind a tilted painting.")
    while True:
        slow_print("What would you like to do. (search-E, down-S, left-A, right-D)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            if not check_clue(11, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "S":
            return "down"
        elif user_action == "A":
            return "left"
        elif user_action == "D":
            return "right"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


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
        slow_print("What would you like to do. (search-E, left-A, up-W)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            if not check_clue(12, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "A":
            return "left"
        elif user_action == "W":
            return "up"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def observatory(random_rooms):
    """the room left of display room"""
    slow_print("A domed glass ceiling reveals the storm clouds above. A brass telescope points toward the horizon, surrounded by star charts covered in frantic red ink.")
    while True:
        slow_print("What would you like to do. (search-E, right-D, up-W)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            if not check_clue(13, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "D":
            return "right"
        elif user_action == "W":
            return "up"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


def trophy_room(random_rooms):
    """the sole entrance to the boss room"""
    global password_entered, boss_key_used
    slow_print("Mounted hunting trophies and silver cups line the wood-paneled walls. Along the south wall, a seamless stone panel hides a recessed keypad and an iron keyhole.")
    while True:
        slow_print("What would you like to do. (search-E, enter password-Q, use boss key-F, right-D, down-S)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            if not check_clue(14, random_rooms):
                slow_print("You search every corner of the room carefully, but find nothing useful.")
        elif user_action == "Q":
            if password_entered:
                slow_print("The keypad's green light is already lit.")
            elif password >= 3:
                password_entered = True
                slow_print("You punch in 7-3-9 on the keypad. A green light flashes and a heavy deadbolt slides back inside the wall!")
            else:
                slow_print("You don't have all three pieces of the password yet. Keep searching the manor.")
        elif user_action == "F":
            if boss_key_used:
                slow_print("The ornate Boss Key is already turned in the keyhole.")
            elif has_boss_key:
                boss_key_used = True
                slow_print("You turn the ornate Boss Key in the iron keyhole. Gears grind behind the paneling as the secret passage to the Master Bedroom slides open!")
            else:
                slow_print("You don't have the Boss Key yet. Someone upstairs must be guarding it.")
        elif user_action == "D":
            return "right"
        elif user_action == "S":
            if password_entered and boss_key_used:
                return "down"
            else:
                slow_print("The secret passage won't budge. You need both the full password and the Boss Key to open it.")
        else:
            slow_print("That isn't an option. Pay attention to the action options.")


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
        slow_print("What would you like to do. (search-E, up-W)")
        user_action = readchar.readkey().strip().upper()
        if user_action == "E":
            slow_print("You search the lavish bedroom, but everything you need to escape is downstairs—head back to the foyer!")
        elif user_action == "W":
            return "up"
        else:
            slow_print("That isn't an option. Pay attention to the action options.")

def change_room(current_room, direction):
    # Checks which room you are in and which direction you moved, then returns the new room
    if current_room == "starter_room":
        if direction == "up":
            return "dining_room"
        elif direction == "left":
            return "coat_room"
        elif direction == "right":
            return "drawing_room"

    elif current_room == "coat_room":
        if direction == "right":
            return "starter_room"
        elif direction == "up":
            return "library"

    elif current_room == "drawing_room":
        if direction == "left":
            return "starter_room"
        elif direction == "up":
            return "kitchen"

    elif current_room == "dining_room":
        if direction == "down":
            return "starter_room"
        elif direction == "left":
            return "library"
        elif direction == "up":
            return "courtyard"
        elif direction == "right":
            return "kitchen"

    elif current_room == "library":
        if direction == "down":
            return "coat_room"
        elif direction == "right":
            return "dining_room"
        elif direction == "up":
            return "courtyard"

    elif current_room == "kitchen":
        if direction == "down":
            return "drawing_room"
        elif direction == "left":
            return "dining_room"
        elif direction == "up":
            return "stairs_up"

    elif current_room == "courtyard":
        if direction == "enter library":
            return "library"
        elif direction == "enter dining room":
            return "dining_room"

    elif current_room == "stairs_up":
        if direction == "down":
            return "kitchen"
        elif direction == "upstairs":
            return "stairs_down"

    elif current_room == "stairs_down":
        if direction == "downstairs":
            return "stairs_up"
        elif direction == "exit room":
            return "display_room"

    elif current_room == "display_room":
        if direction == "up":
            return "stairs_down"
        elif direction == "down":
            return "guest_room"
        elif direction == "left":
            return "study_room"

    elif current_room == "study_room":
        if direction == "down":
            return "observatory"
        elif direction == "left":
            return "trophy_room"
        elif direction == "right":
            return "display_room"

    elif current_room == "guest_room":
        if direction == "up":
            return "display_room"
        elif direction == "left":
            return "observatory"

    elif current_room == "observatory":
        if direction == "up":
            return "study_room"
        elif direction == "right":
            return "guest_room"

    elif current_room == "trophy_room":
        if direction == "right":
            return "study_room"
        elif direction == "down":
            return "boss_room"

    elif current_room == "boss_room":
        if direction == "up":
            return "trophy_room"

    return current_room



def main():
    slow_print("Welcome to \n\nThe Mystery of Blackwood Manor\n\nYour player always faces north and to navigate you will use WASD\n\nHave fun!\n\n")
    time.sleep(2)
    clear_terminal()
    random_rooms = pick_password_rooms()
    current_room = "starter_room"

    while player_tries > 0 and current_room != "win_game":
        if current_room == "starter_room":
            action = starter_room(random_rooms)
        elif current_room == "coat_room":
            action = coat_room(random_rooms)
        elif current_room == "drawing_room":
            action = drawing_room(random_rooms)
        elif current_room == "dining_room":
            action = dining_room(random_rooms)
        elif current_room == "library":
            action = library(random_rooms)
        elif current_room == "kitchen":
            action = kitchen(random_rooms)
        elif current_room == "courtyard":
            action = courtyard(random_rooms)
        elif current_room == "stairs_up":
            action = stairs_up(random_rooms)
        elif current_room == "stairs_down":
            action = stairs_down(random_rooms)
        elif current_room == "display_room":
            action = display_room(random_rooms)
        elif current_room == "study_room":
            action = study_room(random_rooms)
        elif current_room == "guest_room":
            action = guest_room(random_rooms)
        elif current_room == "observatory":
            action = observatory(random_rooms)
        elif current_room == "trophy_room":
            action = trophy_room(random_rooms)
        elif current_room == "boss_room":
            action = boss_room(random_rooms)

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


main()
