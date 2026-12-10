import pygame
import json
import os
import sqlite3

pygame.init()
class variables:
    info = pygame.display.Info()
    BASE_WIDTH = 1920
    BASE_HEIGHT = 1080
    # SCREEN_WIDTH, SCREEN_HEIGHT = info.current_w, info.current_h
    SCREEN_WIDTH, SCREEN_HEIGHT = 2560, 1440
    SCREEN_WIDTH, SCREEN_HEIGHT = 1920, 1080
    SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 720

    WIDTH_MULT = SCREEN_WIDTH / BASE_WIDTH
    HEIGHT_MULT = SCREEN_HEIGHT / BASE_HEIGHT
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) ## Set pygame window
    pygame.display.set_caption("Main Menu")

    BLUE = (0, 0, 255)
    GREEN = (0, 255, 0)
    RED = (255, 0, 0)
    WHITE = (255, 255, 255)  ## Define colours
    BLACK = (0, 0, 0)
    DARK_BG = (9, 9, 9)
    TOOLBAR_BG = (72, 72, 72)
    TOOL_BG = (120, 120, 120)
    TOOL_BG_HOVERED = (85, 85, 85)

    MOUSE_TYPE = 0

    recording = False ## keeps track of whether recording or not
    playback = False
    STOPPLAY = False
    paused = False
    menu_shown = False
    save_ani = False

    save_formation = False
    Load_formation = False
    return_to_main = False

    clear = []

    animation = {
        "Name": 'Animation',
        "Objects": []
                 }

    cached_form = {
        "Name": 'Formation',
        "Markers": [],
        "Tools": [],
        "Attached Animations": []
    }
    recommended_animations = []
    
    menu_pane = None

    path_to_file = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    path_to_db = os.path.join(path_to_file, 'Assets', 'DB', 'Assets.db')

    db = sqlite3.connect(path_to_db)
    ###
    cursor = db.cursor()
    ###

    players_raw = cursor.execute("SELECT * FROM players_tbl")
    ###
    players = players_raw.fetchall()
    ###

    columns = [d[0] for d in players_raw.description]


    #context menus
    context_menu_surf = None
    context_menu_rect = None
    context_menu_visi = False
    context_obj = None

    context_delete = None


## Marker change

###### LIST OF IMPROVEMENTS POST MAIN DEVELOPMENT ######
# - Access to all pages from each other page (globalised menu system)
# - GUI for players and formation saving (3)
# - Improved performance at higher obj count (optimisation/multi-threading) (4)
# - More Tools and Marker types (colours, Ball, cone) (1)
# - Better Database organisation (relational tables, with teams and formations for specific teams) (2)
# - Fonts
# - Marker right click menu (assigning players)
# - Have the database and assets stored with the project files, are created upon first run if not present
# - EXTRA CHALLENGE: Use England Hockey API to scrape upcoming matches
# - Import teams into program