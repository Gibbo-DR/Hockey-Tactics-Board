from variable import *
 #### ADDD A WAY TO GET BACK FROM EDITOR TO MAIN
from Button_Class import Button
from Tool_Class import Tool
from Marker_Class import Marker

#find path
path_to_file = os.path.dirname(os.path.abspath(__file__))
path_to_base = os.path.dirname(os.path.dirname(os.path.dirname(path_to_file))) #twice to make up for extra file

path_to_bg = os.path.join(path_to_base, "Assets", "Images", "Hockey Pitch.png")
print(path_to_base)
print(path_to_bg)
full_pitch = pygame.image.load(path_to_bg)
full_pitch = pygame.transform.scale(full_pitch, (variables.SCREEN_WIDTH-96*variables.WIDTH_MULT, variables.SCREEN_HEIGHT-54*variables.HEIGHT_MULT))

path_to_logo = os.path.join(path_to_base, "Assets", "Images", "Logo no ball.png")
Raw_Logo = pygame.image.load(path_to_logo)
small_logo = pygame.transform.scale(Raw_Logo, (130*variables.WIDTH_MULT, 65*variables.HEIGHT_MULT))

path_to_editIcon = os.path.join(path_to_base, "Assets", "Images", "Edit Icon.png")
edit_icon = pygame.image.load(path_to_editIcon)
edit_icon = pygame.transform.scale(edit_icon, (33*variables.WIDTH_MULT, 33*variables.HEIGHT_MULT))

path_to_lineTool = os.path.join(path_to_base, "Assets", "Images", "Line Tool Icon.png")
line_tool_icon = pygame.image.load(path_to_lineTool)
line_tool_icon = pygame.transform.scale(line_tool_icon, (33*variables.WIDTH_MULT, 33*variables.HEIGHT_MULT))

path_to_addMarker = os.path.join(path_to_base, "Assets", "Images", "Add Marker Icon.png")
add_marker_icon = pygame.image.load(path_to_addMarker)
add_marker_icon = pygame.transform.scale(add_marker_icon, (33*variables.WIDTH_MULT, 33*variables.HEIGHT_MULT))

path_to_arrowTool = os.path.join(path_to_base, "Assets", "Images", "Arrow Tool Icon.png")
arrow_tool_icon = pygame.image.load(path_to_arrowTool)
arrow_tool_icon = pygame.transform.scale(arrow_tool_icon, (33*variables.WIDTH_MULT, 33*variables.HEIGHT_MULT))

path_to_delMarker = os.path.join(path_to_base, "Assets", "Images", "Bin Icon.png")
del_marker_icon = pygame.image.load(path_to_delMarker)
del_marker_icon = pygame.transform.scale(del_marker_icon, (133*variables.WIDTH_MULT, 133*variables.HEIGHT_MULT))

path_to_recImage = os.path.join(path_to_base, "Assets", "Images", "Record Icon.png")
record_icon = pygame.image.load(path_to_recImage)
record_icon = pygame.transform.scale(record_icon, (33*variables.WIDTH_MULT, 33*variables.HEIGHT_MULT))

path_to_anMenu = os.path.join(path_to_base, "Assets", "Images", "AnMenu Icon.png")
an_menu_icon = pygame.image.load(path_to_anMenu)
an_menu_icon = pygame.transform.scale(an_menu_icon, (33*variables.WIDTH_MULT, 33*variables.HEIGHT_MULT))

path_to_stopImage = os.path.join(path_to_base, "Assets", "Images", "Stop Icon.png")
stop_icon = pygame.image.load(path_to_stopImage)
stop_icon = pygame.transform.scale(stop_icon, (33*variables.WIDTH_MULT, 33*variables.HEIGHT_MULT))

path_to_pausePlay = os.path.join(path_to_base, "Assets", "Images", "PausePlay Icon.png")
pause_play_icon = pygame.image.load(path_to_pausePlay)
pause_play_icon = pygame.transform.scale(pause_play_icon, (33*variables.WIDTH_MULT, 33*variables.HEIGHT_MULT))

path_to_saveIcon = os.path.join(path_to_base, "Assets", "Images", "Save Icon test.png")
save_icon = pygame.image.load(path_to_saveIcon)
save_icon = pygame.transform.scale(save_icon, (33*variables.WIDTH_MULT, 33*variables.HEIGHT_MULT))

path_to_cancelAnIcon = os.path.join(path_to_base, "Assets", "Images", "Cancel An Icon.png")
cancel_an_icon = pygame.image.load(path_to_cancelAnIcon)
cancel_an_icon = pygame.transform.scale(cancel_an_icon, (33*variables.WIDTH_MULT, 33*variables.HEIGHT_MULT))

path_to_clearAll = os.path.join(path_to_base, "Assets", "Images", "clear all icon.png")
clear_all_icon = pygame.image.load(path_to_clearAll)
clear_all_icon = pygame.transform.scale(clear_all_icon, (33*variables.WIDTH_MULT, 33*variables.HEIGHT_MULT))

font = pygame.font.Font(None, 36) ## Load fonts




















def Layout_Editor():
    buildMenu('editor') ##
    variables.animation["Objects"] = []

    # for tool in Tool.tools:
    #     Tool.tools.remove(tool)
    #     tool.kill()
    # for marker in Marker.markers:
    #     Marker.markers.remove(marker)
    #     marker.kill()
    for button in Button.buttons:
        Button.buttons.remove(button)
        button.kill()

    Button(edit_icon, 85*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Edit")
    Button(line_tool_icon, 127*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Line")
    Button(arrow_tool_icon, 169*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Arrow")
    Button(clear_all_icon, 211*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "clearAll")

    Button(record_icon, 1638*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Record")
    Button(an_menu_icon, 1680*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "AnMenu")
    Button(save_icon, 1512*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Save")
    Button(cancel_an_icon, 1470*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Cancel")


    Button(add_marker_icon, 5*variables.WIDTH_MULT, 65*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Add Team One Marker", bgColours=((255,0,0),(160,0,0)))
    Button(add_marker_icon, 5*variables.WIDTH_MULT, 110*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Add Team Two Marker", bgColours=((0,0,255),(0,0,160)))
    Button('B', 5*variables.WIDTH_MULT, 155*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'text', "Add Ball")


    Button(del_marker_icon, variables.SCREEN_WIDTH/2 - 50*variables.WIDTH_MULT, variables.SCREEN_HEIGHT - 110*variables.HEIGHT_MULT, 100*variables.WIDTH_MULT, 100*variables.HEIGHT_MULT, 'image', "Delete Marker", visible=False)


    Button(stop_icon, 1554*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Stop", visible=False) ## Visible false as only shows when recording
    Button(pause_play_icon, 1596*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Pause/Play", visible=False)


    Button('M', 10*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'text', "Menu")
    Button('Save Formation', 837*variables.WIDTH_MULT, 300*variables.HEIGHT_MULT, 200*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'text', "SaveForm", visible=False)
    Button('Load Formation', 837*variables.WIDTH_MULT, 350*variables.HEIGHT_MULT, 200*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'text', "LoadForm", visible=False)
    Button('Back to Main Menu', 837*variables.WIDTH_MULT, 400*variables.HEIGHT_MULT, 200*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'text', "MenuReturn", visible=False)

    variables.context_delete = Button('Delete', variables.context_menu_rect.x + 10*variables.WIDTH_MULT, variables.context_menu_rect.y + 10*variables.HEIGHT_MULT, 80*variables.WIDTH_MULT, 30*variables.HEIGHT_MULT, 'text', "DeleteMarker Local", visible=False)


    on = True
    while on:
        for event in pygame.event.get():
            temp = []
            if event.type == pygame.QUIT:
                print("*************a**********")
                print(variables.animation["Objects"])
                pygame.quit()
                exit()
            # print(variables.recording)

            for button in Button.buttons:
                button.update(event, 0) ## HOOLYYY

            Tool.interacting = False
            for tool in Tool.tools:
                tool.update(event)
                ## ANIMATION
                if variables.recording == True:
                    relative_start = (tool.startPos[0]/variables.WIDTH_MULT, tool.startPos[1]/variables.HEIGHT_MULT) # Get the start position (tuple) in terms of 1080 by dividing to scale back
                    relative_end = (tool.endPos[0]/variables.WIDTH_MULT, tool.endPos[1]/variables.HEIGHT_MULT) # get the end tuple in terms of 1080
                    temp.append(('Tool', tool.types, relative_start, relative_end)) # append those values to temp for the 1080p size to be saved
            
            Marker.markerInteracting = False
            for marker in Marker.markers:
                marker.update(event)
                ## ANIMATION
                if variables.recording == True:
                    relative_pos = (marker.rect.center[0]/variables.WIDTH_MULT, marker.rect.center[1]/variables.HEIGHT_MULT) # relative 1080p centre pos for markers
                    temp.append(('Marker', relative_pos, marker.colour, marker.size))
            ## ANIMATION
            if not temp==[]: ######
                variables.animation["Objects"].append(temp)

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if pygame.mouse.get_pos()[1] > 49*variables.HEIGHT_MULT and pygame.mouse.get_pos()[0] > 46*variables.WIDTH_MULT: #Only Draw if on pitch
                    if variables.MOUSE_TYPE == 1:
                        if Tool.interacting == False: ## as long as a tool isnt being interacted with ## prevents a tool being created when one is dragged
                            Tool("Line", pygame.mouse.get_pos(), pygame.mouse.get_pos())
                            print("Line tool instance created")
                    elif variables.MOUSE_TYPE == 2:
                        if Tool.interacting == False: ## '' ## ''
                            Tool("Arrow", pygame.mouse.get_pos(), pygame.mouse.get_pos())
                            print("Arrow tool instance created")

        drawEditor()

        pygame.display.flip()

        if variables.return_to_main:
            variables.return_to_main = False
            on = False
            main_menu()

        elif variables.save_ani:
            saveAnimation(variables.animation)

        elif variables.playback == True:
            on = False
            loadAnimation() ## Can skip if we want to play the cached animation in future
            AnPlayback(variables.animation["Objects"])

        elif variables.save_formation:
            variables.save_formation = False
            saveFormation(Tool.tools, Marker.markers)

        elif variables.Load_formation:
            variables.Load_formation = False
            loadFormation()

        elif len(variables.clear) > 0:
            clearObjects(variables.clear)
            variables.clear = []


def main_menu():
    clearObjects(['tool','marker','button'])
    Button('New Layout', 837*variables.WIDTH_MULT, 300*variables.HEIGHT_MULT, 200*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'text', "NewForm")
    Button('Load Layout', 837*variables.WIDTH_MULT, 350*variables.HEIGHT_MULT, 200*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'text', "LoadForm")
    Button('Manage Players', 837*variables.WIDTH_MULT, 400*variables.HEIGHT_MULT, 200*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'text', "ManagePlayers")
    main_menu_on=True
    while main_menu_on: 
        for event in pygame.event.get(): 
            if event.type == pygame.QUIT:
                pygame.quit() 
                exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                for button in Button.buttons:
                    if button.rect.collidepoint(event.pos):
                        if button.desc == "NewForm":
                            main_menu_on = False
                            Layout_Editor()
                        elif button.desc == "LoadForm":
                            main_menu_on = False
                            loadFormation()
                            Layout_Editor()
                        elif button.desc == "ManagePlayers":
                            main_menu_on = False
                            PlayerEditor()


        variables.screen.fill(variables.WHITE)
        title = font.render("Main Menu", True, variables.BLUE)
        variables.screen.blit(title, (variables.SCREEN_WIDTH // 2 - title.get_width() // 2, 50))

        for button in Button.buttons:
            button.draw()
        
        pygame.display.flip()
            
##############################################################################################













# ANIMATION FUNCS




def AnPlayback(AN):
    print(AN)
    for button in Button.buttons:
        Button.buttons.remove(button)
        button.kill()

    Button(stop_icon, 1554*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Stop")
    Button(pause_play_icon, 1596*variables.WIDTH_MULT, 6*variables.HEIGHT_MULT, 37*variables.WIDTH_MULT, 37*variables.HEIGHT_MULT, 'image', "Pause/Play")

    for i in range(len(AN)):
        for tool in Tool.tools:
            Tool.tools.remove(tool)
            tool.kill()
        for marker in Marker.markers:
            Marker.markers.remove(marker)
            marker.kill()

        for j in range(len(AN[i])):
            if AN[i][j][0] == 'Tool':
                start_resize = (AN[i][j][2][0]*variables.WIDTH_MULT, AN[i][j][2][1]*variables.HEIGHT_MULT) # resize start and end positions
                end_resize = (AN[i][j][3][0]*variables.WIDTH_MULT, AN[i][j][3][1]*variables.HEIGHT_MULT)
                Tool(AN[i][j][1], start_resize, end_resize, False) # create new tool, skipping placement stage
            
            elif AN[i][j][0] == 'Marker':
                pos_resize = (AN[i][j][1][0]*variables.WIDTH_MULT, AN[i][j][1][1]*variables.HEIGHT_MULT) # resize centre position
                Marker(pos_resize,AN[i][j][2],AN[i][j][3]) # create new Marker with scaled size 
            
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            for button in Button.buttons:
                button.update(event,1)

        drawEditor()
        pygame.display.flip()

        while variables.paused:
            drawEditor()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

                for button in Button.buttons:
                    button.update(event,1)
            
            if variables.STOPPLAY == True:
                break

        if variables.STOPPLAY == True:
            variables.STOPPLAY = False
            break

    
    variables.playback = False
    variables.animation["Objects"] = []
    Layout_Editor()


def saveAnimation(anDictionary):
    folder = os.path.join(os.path.dirname(__file__), "Animations") ##Creates path to animation file with script
    os.makedirs(folder, exist_ok=True) ## makes sure path exists
    filename = input("Enter filename to save animation (without .json): ").strip() # asks user input for the file and removes unwanted characters
    anDictionary['Name'] = filename # Changes the cached animation name to the input
    filepath = os.path.join(folder, filename + ".json") # Adds the file to the path to add

    if os.path.exists(filepath): ## If it already exists
        overwrite = input(f"File '{filename}.json' exists. Overwrite? (y/n): ").lower() ## Asks for an overwrite
        if overwrite != 'y': ## If not allowed, it cancels the save
            print("Save cancelled.")
            return

    with open(filepath, "w") as f: # If agreed, opens the file in a way that it automatically closes
        json.dump(anDictionary, f, indent=4) # dumps the animation data into the file
    print(f"Animation saved to {filepath}")
    variables.animation['Objects'] = [] # resets the cached animation
    variables.save_ani = False # resets the communication variable

def loadAnimation():
    folder = os.path.join(os.path.dirname(__file__), "Animations") ## Gets Animation files path
    if not os.path.exists(folder):
        print("No Animations folder found.") ## if its not there, throw error
        return

    files = [f for f in os.listdir(folder) if f.endswith(".json")] ## Fill the files list with the file names that are JSON
    if not files:
        print("No animation files found.") ## If its empty, throw error
        return

    print("Available animations:")
    for idx, fname in enumerate(files): # list animations with their indexes
        if fname[:-5] in variables.recommended_animations: # if its recommended in the cached Layout
            print(f"{idx+1}: {fname} (recommended)") # display as recommended
        else:
            print(f"{idx+1}: {fname}") # display normally

    try:
        choice = int(input("Select animation number to load: ")) - 1 # select animation index
        if choice < 0 or choice >= len(files):
            print("Invalid selection.") # input validation  if the index is out of range
            return
    except ValueError:
        print("Invalid input.") # if input isnt a number, throw error
        return

    filepath = os.path.join(folder, files[choice]) # once all is good, add the file to the path
    with open(filepath, "r") as f: # open file location and automatically close the file once done
        variables.animation = json.load(f) # load the JSON into the cached animation dictionary, that is then played
    print(f"Loaded animation from {files[choice]}")







## FORMATION FUNCS


def saveFormation(tools, markers): # Takes a list of Tools and Markers in the scene as inputs
    folder = os.path.join(os.path.dirname(__file__), "Formations") ##Creates path to formation file with script
    an_folder = os.path.join(os.path.dirname(__file__), "Animations") ##Creates path to animation file with script
    os.makedirs(folder, exist_ok=True) ## makes sure path exists

    ## show previous saves to prevent duplicate creations
    existing_files = [f for f in os.listdir(folder) if f.endswith(".json")] # Python shorthand instead of forloop
    if existing_files: # if the are existing files 
        for filename in existing_files: # list each file spliced without .json
            print(f"- {filename[:-5]}") #display names so user can see what is already there

    filename = input("Enter filename to save formation (without .json): ").strip() # asks user input for the file and removes unwanted characters
    variables.cached_form['Name'] = filename # Changes the cached formation name to the input
    filepath = os.path.join(folder, filename + ".json") # Adds the file to the path to add

    exanFiles = [f for f in os.listdir(an_folder) if f.endswith(".json")] # gets all animation filenames
    if exanFiles:
        for i in range(len(exanFiles)):
            print(f"{i+1}- {exanFiles[i][:-5]}") #print them all out
        rec_choice = input("Select animations to append to formation by number (comma separated), or press Enter to skip: ") # select all with comma separation
        if rec_choice != "": # if something was selected split
            rec_choice = rec_choice.split(",")
            for an in rec_choice: # then add them to the formation
                try:
                    an_idx = int(an) - 1
                    if an_idx < 0 or an_idx >= len(exanFiles):
                        print(f"Invalid selection: {an}")
                        continue
                    variables.cached_form['Attached Animations'].append(exanFiles[an_idx][:-5]) # add animation name without .json to save
                except ValueError:
                    print(f"Invalid input: {an}")
                    continue


    if os.path.exists(filepath): ## If it already exists
        overwrite = input(f"File '{filename}.json' exists. Overwrite? (y/n): ").lower() ## Asks for an overwrite
        if overwrite != 'y': ## If not allowed, it cancels the save
            print("Save cancelled.")
            return

    # Clear previous data
    variables.cached_form['Markers'] = []
    variables.cached_form['Tools'] = []

    # Save markers
    for marker in markers:
        variables.cached_form['Markers'].append([(marker.rect.center[0]/variables.WIDTH_MULT, marker.rect.center[1]/variables.HEIGHT_MULT), marker.colour, marker.size]) # add marker data in terms of 1080p
    print(variables.cached_form['Markers'])

    # Save tools
    for tool in tools: # add dictionary for each tool witht the separate keys for the values
        variables.cached_form['Tools'].append({
            'Type': tool.types, # arrow/ line
            'StartPos': (tool.startPos[0]/variables.WIDTH_MULT, tool.startPos[1]/variables.HEIGHT_MULT), # scale for 1080p
            'EndPos': (tool.endPos[0]/variables.WIDTH_MULT, tool.endPos[1]/variables.HEIGHT_MULT) # python dict helps organise the tool information
        })

    with open(filepath, "w") as f: # If agreed, opens the file in a way that it automatically closes
        json.dump(variables.cached_form, f, indent=4) # dumps the formation data into the file
    print(f"Formation saved to {filepath}")
    variables.save_formation = False # resets the communication variable

def loadFormation():
    folder = os.path.join(os.path.dirname(__file__), "Formations") ## Gets Formation files path
    if not os.path.exists(folder):
        print("No Formations folder found.") ## if path not there, throw error
        return

    files = [f for f in os.listdir(folder) if f.endswith(".json")] ## Fill the files list with the file names that are JSON
    if not files:
        print("No formation files found.") ## If no saved formations, throw error
        return

    print("Available formations:")
    for idx, fname in enumerate(files): # list formations with their indexes
        print(f"{idx+1}: {fname}")

    try:
        choice = int(input("Select formation number to load: ")) - 1 # select formation index
        if choice < 0 or choice >= len(files):
            print("Invalid selection.") # input validation  if the index is out of range
            return
    except ValueError:
        print("Invalid input.") # if input isnt a number, throw error
        return
    
    del_option = input("DELETE formation instead of loading? (y/n): ").lower()
    if del_option =="y": # if user wants to delete selected file
        filepath = os.path.join(folder, files[choice]) # once all is good, add the file to the path
        os.remove(filepath) # delete the file
        print(f"Deleted formation {files[choice]}")
        return
    # Otherwise, it loads the selected formation

    filepath = os.path.join(folder, files[choice]) # once all is good, add the file to the path
    with open(filepath, "r") as f: # open file location and automatically close the file once done
        variables.cached_form = json.load(f) # load the JSON into the cached formation dictionary
    print(f"Loaded formation from {files[choice]}")

    for tool in Tool.tools:
        Tool.tools.remove(tool)
        tool.kill()
    for marker in Marker.markers: ## Clear the screen
        Marker.markers.remove(marker)
        marker.kill()

    for i in range(len(variables.cached_form['Markers'])): ## rebuild the markers in the formation and scale their positions back to the screen size
        Marker((variables.cached_form['Markers'][i][0][0]*variables.WIDTH_MULT,variables.cached_form['Markers'][i][0][1]*variables.HEIGHT_MULT), variables.cached_form['Markers'][i][1], variables.cached_form['Markers'][i][2])

    tool_option = input("Load stored Tools with Formation? (y/n): ").lower()
    if tool_option == 'y': ## user decides if they want to load in tools with the markers 
        for tool_data in variables.cached_form['Tools']: # rebuild each tool from the formation data and scale positions back to screen size
            Tool(tool_data['Type'], (tool_data['StartPos'][0]*variables.WIDTH_MULT, tool_data['StartPos'][1]*variables.HEIGHT_MULT), (tool_data['EndPos'][0]*variables.WIDTH_MULT, tool_data['EndPos'][1]*variables.HEIGHT_MULT), False)

    # for an_name in variables.cached_form['Attached Animations']:
    #     variables.recommended_animations.append(an_name)

    else:
        print("Tools not loaded.")
    
    variables.menu_shown = False # resets the communication variable










# UTILITY FUNCS




def buildMenu(page): 
    if page == 'editor':
        variables.menu_pane = pygame.Surface((960*variables.WIDTH_MULT, 540*variables.HEIGHT_MULT))
        variables.menu_pane.fill(variables.TOOLBAR_BG)

        variables.context_menu_surf = pygame.Surface((300*variables.WIDTH_MULT, 200*variables.HEIGHT_MULT))
        variables.context_menu_surf.fill(variables.TOOLBAR_BG)
        variables.context_menu_rect = variables.context_menu_surf.get_rect()


def clearObjects(to_clear):
    if 'tool' in  to_clear:
        for tool in Tool.tools:
            Tool.tools.remove(tool)
            tool.kill()
    if 'marker' in  to_clear:
        for marker in Marker.markers:
            Marker.markers.remove(marker)
            marker.kill()
    if 'button' in  to_clear:
        for button in Button.buttons:
            Button.buttons.remove(button)
            button.kill()

def drawEditor():
    variables.screen.fill(variables.DARK_BG)
    variables.screen.blit(full_pitch, (46*variables.WIDTH_MULT, 49*variables.HEIGHT_MULT))

    pygame.draw.rect(variables.screen, variables.TOOLBAR_BG, (80*variables.WIDTH_MULT, 3*variables.HEIGHT_MULT, variables.SCREEN_WIDTH-270*variables.WIDTH_MULT, 43*variables.HEIGHT_MULT), border_radius=10)
    variables.screen.blit(small_logo, (variables.SCREEN_WIDTH - 160*variables.WIDTH_MULT, -10*variables.HEIGHT_MULT))

    for tool in Tool.tools:
        tool.draw()
    for marker in Marker.markers:
        marker.draw()

    if variables.menu_shown: 
        variables.screen.blit(variables.menu_pane, (440*variables.WIDTH_MULT, 270*variables.HEIGHT_MULT))

    if variables.context_menu_visi:
        variables.context_menu_surf.fill(variables.TOOL_BG)
        variables.screen.blit(variables.context_menu_surf, variables.context_menu_rect)
    
    for button in Button.buttons:
        button.draw()



















################################################################## PLAYER DATABASE FUNCTIONS ##################################################################
def updatePlayerLists():
    players_raw = variables.cursor.execute("SELECT * FROM players_tbl")
    variables.players = players_raw.fetchall() ##private for some reason

def addNewPlayer(attrList):
    colNamesSimple = variables.columns[1:]
    placeholder_string = "?"
    for i in range(1,len(colNamesSimple)):
        placeholder_string += ",?"
    colString = ",".join(colNamesSimple)
    query = f"INSERT INTO players_tbl ({colString}) VALUES ({placeholder_string})"

    variables.cursor.execute(query, attrList)
    variables.db.commit()

def PlayerEditor():
    players_editor = True
    while players_editor:
        choice = input(''' Choose which action to take:
                       1.) View All Players
                       2.) Add a Player
                       3.) Delete a Player
                       4.) Edit Player Values
                       E.) Exit
                       ----------->  ''').lower()
        if choice == "1":
            for i in range(len(variables.players)):
                for j in range(len(variables.players[i])):
                    print(variables.players[i][j], end=" - ")
                print()

        elif choice == "2":
            new_player = []
            leave = True
            for i in range(1,len(variables.columns)):
                attr = input(variables.columns[i]+"(E to exit): ")

                if attr == "E":
                    leave = False
                    break

                new_player.append(attr)

            for i in range(len(variables.players)):
                if [variables.players[i][1], str(variables.players[i][2]), variables.players[i][10]] == [new_player[0], new_player[1], new_player[9]] :
                    print("Player already exists")
                    leave = False

            if "" in new_player:
                print("No empty values allowed")
                leave = False
            
            if leave:
                addNewPlayer(new_player)
                updatePlayerLists()

        elif choice == "3":
            info = []
            for i in range(len(variables.players)):
                info.append((variables.players[i][0],variables.players[i][1],variables.players[i][2],variables.players[i][3],variables.players[i][7]))
            for i in range(len(info)):
                for j in range(len(info[i])):
                    print(info[i][j], end=" - ")
                print()
            idx = input("enter the id of the player to delete: ")
            variables.cursor.execute("DELETE FROM players_tbl WHERE id = ?",(idx,))
            variables.db.commit()
            updatePlayerLists()

        elif choice == "4": # if the user wants to edit players

            for i in range(len(variables.players)): # show a list of players, the list hasnt been shortened but can be easily if I need to polish this CLI
                print(str(i)+".) ") # indx of player
                for j in range(1,len(variables.players[i])): # skip id
                    print(variables.players[i][j], end=" - ") # print player attributes
                print()
            idx = int(input("enter the id of the player to edit: ")) # get index of player to edit

            for i in range(1, len(variables.players[idx])): # iterate throught the attributes of the player skipping id
                print(str(i)+".) "+variables.columns[i]+": "+str(variables.players[idx][i])) # '1.) name: Bob'
            val_to_edit = input("Enter the numbers of the values you want to edit (sep by commas: '1,2,3,4') ('reset' (nothing else), to set seasonal stats to 0): ").split(",")
            # get the indexes of the attributes to edit, by splitting the string input
            if val_to_edit == ["reset"]: # if the user wants to reset the seasonal stats it does so and moves back to the menu
                variables.cursor.execute("UPDATE players_tbl SET goals = 0, assists = 0, shots = 0, saves = 0, green_cards = 0, yellow_cards = 0, red_cards = 0")
            else: # otherwise
                print(val_to_edit)
                change_placeholder = []
                changes = []
                for index in val_to_edit: # iterates through the indexes of the attributes that the user wants to edit
                    new_edit = input("Enter the new value for "+variables.columns[int(index)]+": ") # gets the new value for an attribute
                    if val_to_edit.index(index) == 0: # if its the first attribute, the ? does not need a comma
                        change_placeholder.append(' '+variables.columns[int(index)]+' = ?') # adds the attribute placeholder to a listG
                    else:
                        change_placeholder.append(', '+variables.columns[int(index)]+' = ?') # otherwise it adds a comma to keep syntax
                    changes.append(new_edit) # then it adds the inputted value to a list of changes

                edit_query = "UPDATE players_tbl SET" #sets up base query
                for i in range(len(change_placeholder)):
                    edit_query += change_placeholder[i] # adds the placeholders to the query
                edit_query += "WHERE id = ?" # adds the id condition at the end to complete the statement
                print(edit_query)
                changes.append(variables.players[idx][0]) # adds the id of the selected player to the changes list so it can be inputted into the statement
                print(changes)

                if "" in changes:
                    print("No empty values allowed")
                else:
                    variables.cursor.execute(edit_query,changes) # executes the query with the changes list
            variables.db.commit() # commits changes
            updatePlayerLists() # updates the player's editted values in the player list







        elif choice == "e":
            players_editor = False
            main_menu()
        else:
            print("Bad Input")




main_menu()