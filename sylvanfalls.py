
import pygame
import sys

pygame.init()

# --------------------------------
# WINDOW SETTINGS
# --------------------------------

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

screen = pygame.display.set_mode(
    (WINDOW_WIDTH, WINDOW_HEIGHT),
    pygame.RESIZABLE
)

pygame.display.set_caption("Sylvan Falls")
clock = pygame.time.Clock()

# --------------------------------
# COLORS
# --------------------------------

BLACK = (0, 0, 0)
WHITE = (0, 0, 0)
GOLD = (0, 0, 0)
DARK_GREEN = (0, 0, 0)

LIGHT_BACKGROUND = (240, 235, 220)
LIGHT_YELLOW = (255, 250, 205)

# --------------------------------
# FONTS
# --------------------------------

title_font = pygame.font.Font(None, 75)
heading_font = pygame.font.Font(None, 48)
font = pygame.font.Font(None, 30)
small_font = pygame.font.Font(None, 25)

# --------------------------------
# OPTIONAL MAP BACKGROUND
# --------------------------------

try:
    map_image = pygame.image.load("map.jpg").convert()
    map_image = pygame.transform.scale(
        map_image, (WINDOW_WIDTH, WINDOW_HEIGHT)
    )
except pygame.error:
    map_image = None

# --------------------------------
# PLAYER INFORMATION
# --------------------------------

player_name = ""
character_class = ""
chosen_path = ""

player_health = 15
max_player_health = 15

critter_health = 20
max_critter_health = 20

player_energy = 3

heals_remaining = 4
defends_remaining = 4

defending = False
herbs_collected = False

battle_message = "Choose your move!"
battle_waiting = False

name_active = True

# --------------------------------
# GAME SCREENS
# --------------------------------

game_state = "menu"

# --------------------------------
# BUTTONS
# --------------------------------

start_button = pygame.Rect(0, 0, 200, 55)
name_box = pygame.Rect(0, 0, 350, 50)
continue_button = pygame.Rect(0, 0, 150, 45)

fighter_button = pygame.Rect(0, 0, 250, 55)
healer_button = pygame.Rect(0, 0, 250, 55)

path1_button = pygame.Rect(0, 0, 250, 45)
path2_button = pygame.Rect(0, 0, 250, 45)
path3_button = pygame.Rect(0, 0, 250, 45)

action1_button = pygame.Rect(0, 0, 250, 42)
action2_button = pygame.Rect(0, 0, 250, 42)
action3_button = pygame.Rect(0, 0, 250, 42)

herb_yes_button = pygame.Rect(0, 0, 250, 42)
herb_no_button = pygame.Rect(0, 0, 250, 42)

# --------------------------------
# DUNGEON STORY
# --------------------------------

dungeon_paragraphs = [
    "Welcome to Sylvan Falls! I am your narrator and protector "
    "of this dungeon, and I will guide you through the dangers "
    "and mysteries that lie ahead.",

    "Your adventure takes place in an enchanted realm filled "
    "with magical forests, hidden treasures, and mysterious "
    "creatures. Deep within the dungeon lies a path leading "
    "to a long-forgotten treasure. But beware! A dangerous "
    "group of Critters guards the treasure.",

    "Now that you've chosen your class, your journey is about "
    "to begin! As you explore the dungeon, you will eventually "
    "face the Critters, the creatures guarding the treasure.",

    "Use your skills wisely, keep an eye on your health, and "
    "prepare for battle! If you defeat the Critters and reach "
    "the end of the dungeon, you will be rewarded with precious "
    "gold, rare herbs, and a mysterious prize waiting to be "
    "discovered. Are you ready, young adventurer? "
    "Your fate awaits within the dungeon!"
]

story_index = 0

# --------------------------------
# TEXT WRAPPING FUNCTION
# --------------------------------

def wrap_text(text, text_font, max_width):

    words = text.split()
    lines = []
    current_line = ""

    for word in words:

        test_line = current_line + word + " "

        if text_font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line.strip())

            current_line = word + " "

    if current_line:
        lines.append(current_line.strip())

    return lines


# --------------------------------
# DRAW TEXT FUNCTION
# --------------------------------

def draw_text_panel(text, text_font, color, center_x, start_y,
                    max_width, line_spacing=35):

    lines = wrap_text(text, text_font, max_width)

    y = start_y

    for line in lines:

        text_surface = text_font.render(line, True, BLACK)
        text_rect = text_surface.get_rect(center=(center_x, y))

        screen.blit(text_surface, text_rect)

        y += line_spacing

    return y


# --------------------------------
# BACKGROUND FUNCTION
# --------------------------------

def draw_map_background():

    if map_image is not None:

        current_size = screen.get_size()

        background = pygame.transform.scale(
            map_image, current_size
        )

        screen.blit(background, (0, 0))

    else:
        screen.fill(LIGHT_BACKGROUND)


# --------------------------------
# BUTTON TEXT FUNCTION
# --------------------------------

def draw_text_button(text, button_rect, text_font=font):

    surface = text_font.render(text, True, BLACK)

    screen.blit(
        surface,
        surface.get_rect(center=button_rect.center)
    )


# --------------------------------
# RESET BATTLE FUNCTION
# --------------------------------

def reset_battle():

    global player_health
    global critter_health
    global player_energy
    global heals_remaining
    global defends_remaining
    global defending
    global battle_message
    global battle_waiting

    player_health = max_player_health
    critter_health = max_critter_health
    player_energy = 3

    heals_remaining = 4
    defends_remaining = 4

    defending = False
    battle_waiting = False

    battle_message = "Choose your move!"


# --------------------------------
# MAIN GAME LOOP
# --------------------------------

running = True

while running:

    screen_width = screen.get_width()
    screen_height = screen.get_height()

    center_x = screen_width // 2
    center_y = screen_height // 2

    scale = min(
        screen_width / WINDOW_WIDTH,
        screen_height / WINDOW_HEIGHT
    )

    scale = max(0.65, min(scale, 1.5))

    title_font = pygame.font.Font(None, int(75 * scale))
    heading_font = pygame.font.Font(None, int(48 * scale))
    font = pygame.font.Font(None, int(30 * scale))
    small_font = pygame.font.Font(None, int(25 * scale))
    button_font = pygame.font.Font(None, int(32 * scale))

    # --------------------------------
    # BUTTON POSITIONS
    # --------------------------------

    start_button.size = (int(200 * scale), int(55 * scale))

    name_box.size = (
        min(int(350 * scale), screen_width - 50),
        int(50 * scale)
    )

    continue_button.size = (int(150 * scale), int(45 * scale))

    fighter_button.size = (int(220 * scale), int(50 * scale))
    healer_button.size = (int(220 * scale), int(50 * scale))

    path1_button.size = (int(250 * scale), int(45 * scale))
    path2_button.size = (int(250 * scale), int(45 * scale))
    path3_button.size = (int(250 * scale), int(45 * scale))

    action1_button.size = (int(250 * scale), int(42 * scale))
    action2_button.size = (int(250 * scale), int(42 * scale))
    action3_button.size = (int(250 * scale), int(42 * scale))

    herb_yes_button.size = (int(250 * scale), int(42 * scale))
    herb_no_button.size = (int(250 * scale), int(42 * scale))

    action1_button.center = (center_x, center_y + int(5 * scale))
    action2_button.center = (center_x, center_y + int(55 * scale))
    action3_button.center = (center_x, center_y + int(105 * scale))

    herb_yes_button.center = (center_x, center_y + int(35 * scale))
    herb_no_button.center = (center_x, center_y + int(90 * scale))

    start_button.center = (center_x, center_y + int(100 * scale))
    name_box.center = (center_x, center_y)

    continue_button.center = (
        center_x,
        screen_height - int(45 * scale)
    )

    fighter_button.center = (
        center_x - min(int(125 * scale), screen_width // 4),
        screen_height - int(65 * scale)
    )

    healer_button.center = (
        center_x + min(int(125 * scale), screen_width // 4),
        screen_height - int(65 * scale)
    )

    path_gap = min(int(60 * scale), max(38, screen_height // 10))

    path_start = min(
        center_y + int(35 * scale),
        screen_height - int(3 * path_gap) - int(35 * scale)
    )

    path1_button.center = (center_x, path_start)
    path2_button.center = (center_x, path_start + path_gap)
    path3_button.center = (center_x, path_start + 2 * path_gap)

    # --------------------------------
    # EVENTS
    # --------------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.VIDEORESIZE:

            screen = pygame.display.set_mode(
                (event.w, event.h),
                pygame.RESIZABLE
            )

        # KEYBOARD INPUT

        if event.type == pygame.KEYDOWN:

            if game_state == "character" and name_active:

                if event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]

                elif event.key == pygame.K_RETURN:

                    if player_name.strip() != "":
                        game_state = "introduction"

                elif len(player_name) < 20:
                    player_name += event.unicode

        # MOUSE INPUT

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                # MENU

                if game_state == "menu":

                    if start_button.collidepoint(event.pos):
                        game_state = "character"

                # CHARACTER NAME

                elif game_state == "character":

                    if name_box.collidepoint(event.pos):
                        name_active = True
                    else:
                        name_active = False

                    if continue_button.collidepoint(event.pos):

                        if player_name.strip() != "":
                            game_state = "introduction"

                # INTRODUCTION

                elif game_state == "introduction":

                    if continue_button.collidepoint(event.pos):
                        game_state = "role"

                # ROLE SELECTION

                elif game_state == "role":

                    if fighter_button.collidepoint(event.pos):

                        character_class = "Fighter"
                        story_index = 0
                        game_state = "dungeon_story"

                    elif healer_button.collidepoint(event.pos):

                        character_class = "Healer"
                        story_index = 0
                        game_state = "dungeon_story"

                # DUNGEON STORY

                elif game_state == "dungeon_story":

                    if continue_button.collidepoint(event.pos):

                        if story_index < len(dungeon_paragraphs) - 1:
                            story_index += 1
                        else:
                            game_state = "first_chamber"

                # FIRST CHAMBER

                elif game_state == "first_chamber":

                    if path1_button.collidepoint(event.pos):
                        chosen_path = "Mossy Trail"

                    elif path2_button.collidepoint(event.pos):
                        chosen_path = "Crystal Cave"

                    elif path3_button.collidepoint(event.pos):
                        chosen_path = "Shadowed Passage"

                    elif (
                        continue_button.collidepoint(event.pos)
                        and chosen_path != ""
                    ):
                        game_state = "first_boss_intro"

                # BOSS INTRO

                elif game_state == "first_boss_intro":

                    if continue_button.collidepoint(event.pos):

                        reset_battle()
                        game_state = "critter_battle"

                # CRITTER BATTLE

                elif game_state == "critter_battle":

                    if not battle_waiting:

                        # FIGHTER OR HEALER FIRST ATTACK

                        if action1_button.collidepoint(event.pos):

                            if character_class == "Fighter":

                                critter_health -= 1

                                battle_message = (
                                    "Your Sword Strike hits for 1 damage!"
                                )

                            else:

                                critter_health -= 1

                                battle_message = (
                                    "Your Magical Bolt hits for 1 damage!"
                                )

                            battle_waiting = True

                        # POWER ATTACK OR HEALING LIGHT

                        elif action2_button.collidepoint(event.pos):

                            if character_class == "Fighter":

                                if player_energy > 0:

                                    critter_health -= 2
                                    player_energy -= 1

                                    battle_message = (
                                        "Your Power Attack deals 2 damage!"
                                    )

                                    battle_waiting = True

                                else:

                                    battle_message = (
                                        "You are out of energy! "
                                        "Choose another move."
                                    )

                            else:

                                if heals_remaining > 0:

                                    old_health = player_health

                                    # HEALING LIGHT NOW RESTORES UP TO 11 HEALTH

                                    player_health = min(
                                        max_player_health,
                                        player_health + 11
                                    )

                                    restored = player_health - old_health

                                    heals_remaining -= 1

                                    battle_message = (
                                        "Healing Light restores "
                                        + str(restored)
                                        + " health! "
                                        + str(heals_remaining)
                                        + " heals remaining."
                                    )

                                    battle_waiting = True

                                else:

                                    battle_message = (
                                        "You have used all 4 heals!"
                                    )

                        # DEFEND OR MAGIC SHIELD

                        elif action3_button.collidepoint(event.pos):

                            if defends_remaining > 0:

                                defending = True
                                defends_remaining -= 1

                                if character_class == "Fighter":

                                    battle_message = (
                                        "You prepare to defend! "
                                        + str(defends_remaining)
                                        + " defends remaining."
                                    )

                                else:

                                    battle_message = (
                                        "Your Magic Shield is ready! "
                                        + str(defends_remaining)
                                        + " shields remaining."
                                    )

                                battle_waiting = True

                            else:

                                battle_message = (
                                    "You have used all 4 defends!"
                                )

                    # PLAYER PRESSES CONTINUE AFTER THEIR MOVE

                    elif continue_button.collidepoint(event.pos):

                        # CHECK IF CRITTERS HAVE BEEN DEFEATED

                        if critter_health <= 0:

                            critter_health = 0
                            game_state = "critter_victory"

                        else:

                            # CRITTERS ATTACK

                            if defending:

                                if character_class == "Fighter":

                                    # FIGHTER DEFEND BLOCKS ALL DAMAGE

                                    battle_message = (
                                        "Your defense completely blocks "
                                        "the Critters' attack! "
                                        "You lose 0 health."
                                    )

                                else:

                                    # HEALER MAGIC SHIELD REDUCES DAMAGE

                                    player_health -= 1

                                    battle_message = (
                                        "Your Magic Shield reduces "
                                        "the attack! You lose only 1 health."
                                    )

                                defending = False

                            else:

                                player_health -= 2

                                battle_message = (
                                    "The Critters attack! "
                                    "You lose 2 health."
                                )

                            # CHECK PLAYER HEALTH

                            if player_health <= 0:

                                player_health = 0
                                game_state = "battle_lost"

                            else:

                                battle_waiting = False

                # CRITTER VICTORY

                elif game_state == "critter_victory":

                    if continue_button.collidepoint(event.pos):
                        game_state = "herb_reward"

                # HERB REWARD

                elif game_state == "herb_reward":

                    if herb_yes_button.collidepoint(event.pos):

                        herbs_collected = True
                        game_state = "after_critters"

                    elif herb_no_button.collidepoint(event.pos):

                        herbs_collected = False
                        game_state = "after_critters"

                # AFTER CRITTERS

                elif game_state == "after_critters":

                    if continue_button.collidepoint(event.pos):
                        game_state = "ending"

                # ENDING

                elif game_state == "ending":

                    if continue_button.collidepoint(event.pos):
                        game_state = "thank_you"

                # THANK YOU SCREEN

                elif game_state == "thank_you":

                    if continue_button.collidepoint(event.pos):

                        player_name = ""
                        character_class = ""
                        chosen_path = ""

                        herbs_collected = False
                        story_index = 0
                        name_active = True

                        reset_battle()

                        game_state = "menu"

                # BATTLE LOST

                elif game_state == "battle_lost":

                    if continue_button.collidepoint(event.pos):

                        reset_battle()
                        game_state = "critter_battle"

    # --------------------------------
    # MENU SCREEN
    # --------------------------------

    if game_state == "menu":

        screen.fill(LIGHT_BACKGROUND)

        title = title_font.render(
            "SYLVAN FALLS", True, BLACK
        )

        screen.blit(
            title,
            title.get_rect(center=(center_x, center_y - 80))
        )

        draw_text_button("START", start_button, heading_font)

    # --------------------------------
    # CHARACTER NAME SCREEN
    # --------------------------------

    elif game_state == "character":

        screen.fill(LIGHT_BACKGROUND)

        heading = heading_font.render(
            "Hello, Young Traveler!", True, BLACK
        )

        screen.blit(
            heading,
            heading.get_rect(center=(center_x, center_y - 100))
        )

        prompt = font.render(
            "What would you like to be called?", True, BLACK
        )

        screen.blit(
            prompt,
            prompt.get_rect(center=(center_x, center_y - 35))
        )

        pygame.draw.rect(screen, BLACK, name_box, 2)

        name_surface = font.render(
            player_name, True, BLACK
        )

        screen.blit(
            name_surface,
            name_surface.get_rect(center=name_box.center)
        )

        draw_text_button("CONTINUE", continue_button)

    # --------------------------------
    # INTRODUCTION SCREEN
    # --------------------------------

    elif game_state == "introduction":

        draw_map_background()

        greeting = (
            "Hello, young traveler " + player_name +
            "! I see you're awfully excited for your adventure! "
            "Just a few things before you get started. "
            "Your journey through Sylvan Falls is about to begin!"
        )

        greeting_lines = wrap_text(
            greeting, font, screen_width - 80
        )

        greeting_height = len(greeting_lines) * int(34 * scale)
        greeting_start = center_y - greeting_height // 2

        draw_text_panel(
            greeting,
            font,
            BLACK,
            center_x,
            greeting_start,
            screen_width - 80,
            int(34 * scale)
        )

        draw_text_button("CONTINUE", continue_button)

    # --------------------------------
    # ROLE SELECTION SCREEN
    # --------------------------------

    elif game_state == "role":

        draw_map_background()

        heading = heading_font.render(
            "Choose Your Role", True, BLACK
        )

        screen.blit(
            heading,
            heading.get_rect(center=(center_x, 65))
        )

        welcome = (
            "Welcome, young traveler! Before entering the dungeon, "
            "you must choose your role. Will you fight with strength "
            "or survive with magic?"
        )

        draw_text_panel(
            welcome,
            font,
            BLACK,
            center_x,
            int(135 * scale),
            screen_width - 80,
            int(32 * scale)
        )

        fighter_description = (
            "A brave warrior who uses weapons and strength to defeat "
            "enemies. Fighters deal damage to the Critters with "
            "powerful attacks."
        )

        healer_description = (
            "A magical adventurer who uses healing powers to restore "
            "health and survive dangerous battles. Healers can recover "
            "lost health during the dungeon."
        )

        draw_text_panel(
            fighter_description,
            small_font,
            BLACK,
            center_x - screen_width // 4,
            int(275 * scale),
            min(int(260 * scale), screen_width // 2 - 30),
            int(28 * scale)
        )

        draw_text_panel(
            healer_description,
            small_font,
            BLACK,
            center_x + screen_width // 4,
            int(275 * scale),
            min(int(260 * scale), screen_width // 2 - 30),
            int(28 * scale)
        )

        draw_text_button("FIGHTER", fighter_button)
        draw_text_button("HEALER", healer_button)

    # --------------------------------
    # DUNGEON STORY SCREEN
    # --------------------------------

    elif game_state == "dungeon_story":

        draw_map_background()

        heading = heading_font.render(
            "SYLVAN FALLS", True, BLACK
        )

        screen.blit(
            heading,
            heading.get_rect(center=(center_x, int(75 * scale)))
        )

        paragraph = dungeon_paragraphs[story_index]

        lines = wrap_text(
            paragraph, font, screen_width - 80
        )

        line_spacing = int(34 * scale)
        text_height = len(lines) * line_spacing
        start_y = center_y - text_height // 2

        draw_text_panel(
            paragraph,
            font,
            BLACK,
            center_x,
            start_y,
            screen_width - 80,
            line_spacing
        )

        page_text = small_font.render(
            str(story_index + 1) + " / " + str(len(dungeon_paragraphs)),
            True,
            BLACK
        )

        screen.blit(
            page_text,
            page_text.get_rect(
                center=(center_x, screen_height - int(85 * scale))
            )
        )

        draw_text_button("CONTINUE", continue_button)

    # --------------------------------
    # FIRST CHAMBER SCREEN
    # --------------------------------

    elif game_state == "first_chamber":

        screen.fill(LIGHT_BACKGROUND)

        narrator_text = (
            "The gates are open, adventurer! Before you lies a dungeon "
            "filled with hidden treasures, dangerous creatures, and "
            "ancient magic. A dangerous group of Critters guards the "
            "path to the final reward. Choose your actions wisely, "
            "and remember: your health is precious!"
        )

        draw_text_panel(
            narrator_text,
            font,
            BLACK,
            center_x,
            int(25 * scale),
            screen_width - 60,
            int(32 * scale)
        )

        second_message = (
            "You step into the first chamber. "
            "Three paths lie before you."
        )

        draw_text_panel(
            second_message,
            font,
            BLACK,
            center_x,
            center_y - int(25 * scale),
            screen_width - 60,
            int(32 * scale)
        )

        draw_text_button("MOSSY TRAIL", path1_button)
        draw_text_button("CRYSTAL CAVE", path2_button)
        draw_text_button("SHADOWED PASSAGE", path3_button)

        if chosen_path != "":

            selected_text = font.render(
                "You chose: " + chosen_path,
                True,
                BLACK
            )

            screen.blit(
                selected_text,
                selected_text.get_rect(
                    center=(center_x, screen_height - int(85 * scale))
                )
            )

            draw_text_button("CONTINUE", continue_button)

    # --------------------------------
    # FIRST BOSS INTRO
    # --------------------------------

    elif game_state == "first_boss_intro":

        screen.fill(LIGHT_BACKGROUND)

        if character_class == "Fighter":

            boss_intro = (
                "The Critters are swarming around you! "
                "Draw your weapon and prepare to fight!"
            )

        else:

            boss_intro = (
                "The Critters are closing in! "
                "Use your magic wisely, young Healer!"
            )

        draw_text_panel(
            boss_intro,
            font,
            BLACK,
            center_x,
            center_y - 40,
            screen_width - 80,
            int(35 * scale)
        )

        draw_text_button("CONTINUE", continue_button)

    # --------------------------------
    # CRITTER BATTLE SCREEN
    # --------------------------------

    elif game_state == "critter_battle":

        screen.fill(LIGHT_BACKGROUND)

        heading = heading_font.render(
            "CRITTER BATTLE", True, BLACK
        )

        screen.blit(
            heading,
            heading.get_rect(center=(center_x, int(45 * scale)))
        )

        health_text = font.render(
            "Your Health: " + str(player_health) +
            " / " + str(max_player_health),
            True,
            BLACK
        )

        screen.blit(
            health_text,
            health_text.get_rect(center=(center_x, int(95 * scale)))
        )

        critter_text = font.render(
            "Critter Health: " + str(critter_health) +
            " / " + str(max_critter_health),
            True,
            BLACK
        )

        screen.blit(
            critter_text,
            critter_text.get_rect(center=(center_x, int(130 * scale)))
        )

        # SHOW REMAINING USES

        if character_class == "Fighter":

            resource_text = (
                "Energy: " + str(player_energy) +
                " | Defends: " + str(defends_remaining)
            )

        else:

            resource_text = (
                "Heals: " + str(heals_remaining) +
                " | Defends: " + str(defends_remaining)
            )

        resource_surface = small_font.render(
            resource_text,
            True,
            BLACK
        )

        screen.blit(
            resource_surface,
            resource_surface.get_rect(
                center=(center_x, int(175 * scale))
            )
        )

        # FIGHTER BUTTONS

        if character_class == "Fighter":

            draw_text_button(
                "SWORD STRIKE", action1_button, button_font
            )

            draw_text_button(
                "POWER ATTACK", action2_button, button_font
            )

            draw_text_button(
                "DEFEND", action3_button, button_font
            )

        # HEALER BUTTONS

        else:

            draw_text_button(
                "MAGICAL BOLT", action1_button, button_font
            )

            draw_text_button(
                "HEALING LIGHT", action2_button, button_font
            )

            draw_text_button(
                "MAGIC SHIELD", action3_button, button_font
            )

        draw_text_panel(
            battle_message,
            small_font,
            BLACK,
            center_x,
            center_y + int(165 * scale),
            screen_width - 60,
            int(28 * scale)
        )

        if battle_waiting:

            draw_text_button("CONTINUE", continue_button)

        else:

            hint = small_font.render(
                "Choose your move",
                True,
                BLACK
            )

            screen.blit(
                hint,
                hint.get_rect(
                    center=(center_x, screen_height - int(45 * scale))
                )
            )

    # --------------------------------
    # CRITTER VICTORY
    # --------------------------------

    elif game_state == "critter_victory":

        screen.fill(LIGHT_BACKGROUND)

        if character_class == "Fighter":

            victory_text = (
                "The Critters scatter into the shadows! "
                "Your first victory is yours, brave Fighter!"
            )

        else:

            victory_text = (
                "The last of the Critters scurries away! "
                "Your magic has carried you through your first battle!"
            )

        draw_text_panel(
            victory_text,
            font,
            BLACK,
            center_x,
            center_y - 40,
            screen_width - 80,
            int(35 * scale)
        )

        draw_text_button("CONTINUE", continue_button)

    # --------------------------------
    # HERB REWARD
    # --------------------------------

    elif game_state == "herb_reward":

        screen.fill(LIGHT_BACKGROUND)

        reward_text = (
            "You discover a small patch of rare herbs! "
            "Would you like to collect them?"
        )

        draw_text_panel(
            reward_text,
            font,
            BLACK,
            center_x,
            center_y - 70,
            screen_width - 80,
            int(35 * scale)
        )

        draw_text_button("COLLECT HERBS", herb_yes_button)
        draw_text_button("LEAVE HERBS", herb_no_button)

    # --------------------------------
    # AFTER CRITTERS
    # --------------------------------

    elif game_state == "after_critters":

        screen.fill(LIGHT_BACKGROUND)

        if character_class == "Fighter":

            ending_text = "Your journey has only just begun!"

        else:

            ending_text = (
                "Well done, Healer! Keep your magic ready. "
                "And be on guard!"
            )

        if herbs_collected:
            ending_text += " You collected the rare herbs!"

        draw_text_panel(
            ending_text,
            font,
            BLACK,
            center_x,
            center_y - 40,
            screen_width - 80,
            int(35 * scale)
        )

        draw_text_button("CONTINUE", continue_button)

    # --------------------------------
    # ENDING SCREEN
    # --------------------------------

    elif game_state == "ending":

        screen.fill(LIGHT_BACKGROUND)

        ending_text = (
            "Congratulations, " + player_name +
            "! You have defeated the Critters and completed "
            "your adventure through Sylvan Falls."
        )

        draw_text_panel(
            ending_text,
            font,
            BLACK,
            center_x,
            center_y - 60,
            screen_width - 80,
            int(35 * scale)
        )

        draw_text_button("CONTINUE", continue_button)

    # --------------------------------
    # THANK YOU SCREEN
    # --------------------------------

    elif game_state == "thank_you":

        screen.fill(LIGHT_YELLOW)

        thank_you_heading = heading_font.render(
            "THANK YOU FOR PLAYING",
            True,
            BLACK
        )

        screen.blit(
            thank_you_heading,
            thank_you_heading.get_rect(
                center=(center_x, int(65 * scale))
            )
        )

        game_title = heading_font.render(
            "SYLVAN FALLS!",
            True,
            BLACK
        )

        screen.blit(
            game_title,
            game_title.get_rect(
                center=(center_x, int(115 * scale))
            )
        )

        thank_you_text = (
            "Narrator: Congratulations, brave young adventurer! "
            "You faced the Critters and emerged victorious! "
            "Whether you fought as a Fighter or healed as a Healer, "
            "you have proven yourself a true hero. "
            "Thank you for joining us on this magical journey! "
            "Remember, every ending is the beginning of a new adventure. "
            "May your courage stay strong and your imagination soar! "
            "( A little thank you to all of the family and friends who have helped me and supported me and encouraged me this semester!,"
            "thank you so much!)"
        )

        thank_you_lines = wrap_text(
            thank_you_text,
            small_font,
            screen_width - 100
        )

        line_spacing = int(29 * scale)
        text_height = len(thank_you_lines) * line_spacing

        text_start = max(
            int(165 * scale),
            center_y - text_height // 2
        )

        draw_text_panel(
            thank_you_text,
            small_font,
            BLACK,
            center_x,
            text_start,
            screen_width - 100,
            line_spacing
        )

        draw_text_button(
            "PLAY AGAIN",
            continue_button,
            button_font
        )

    # --------------------------------
    # BATTLE LOST
    # --------------------------------

    elif game_state == "battle_lost":

        screen.fill(LIGHT_BACKGROUND)

        lost_text = (
            "The Critters have overwhelmed you! "
            "Take a moment to recover before trying again."
        )

        draw_text_panel(
            lost_text,
            font,
            BLACK,
            center_x,
            center_y - 40,
            screen_width - 80,
            int(35 * scale)
        )

        draw_text_button("TRY AGAIN", continue_button)

    # --------------------------------
    # UPDATE DISPLAY
    # --------------------------------

    pygame.display.flip()

    clock.tick(60)


pygame.quit()
sys.exit()
