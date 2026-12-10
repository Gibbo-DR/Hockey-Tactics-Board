from variable import *
from Marker_Class import Marker
from Tool_Class import Tool

class Button(pygame.sprite.Sprite):
    buttons = pygame.sprite.Group()#                                               ###
    def __init__(self, front, x, y, width, height, textimage, desc, visible=True, bgColours=(variables.TOOL_BG,variables.TOOL_BG_HOVERED)):
        super().__init__()
        self.front = front
        self.rect = pygame.Rect(x, y, width, height)
        self.font = pygame.font.Font(None, 36)
        self.hovering = False
        self.textimage = textimage
        self.desc = desc
        self.visible = visible
        self.surface = variables.screen
        self.bgColours = bgColours
        Button.buttons.add(self)

    def draw(self):
        if self.visible:
            if self.rect.collidepoint(pygame.mouse.get_pos()):
                self.hovering = True
            else:
                self.hovering = False
            
            if self.hovering:
                pygame.draw.rect(self.surface, self.bgColours[1], self.rect, border_radius=5)
            else:
                pygame.draw.rect(self.surface, self.bgColours[0], self.rect, border_radius=5)

            if self.textimage == 'image':
                self.surface.blit(self.front, (self.rect.x + (self.rect.width - self.front.get_width()) // 2,
                                        self.rect.y + (self.rect.height - self.front.get_height()) // 2))
                
            elif self.textimage == 'text':
                text_surface = self.font.render(self.front, True, variables.WHITE)
                text_surface = pygame.transform.scale(text_surface, (int(text_surface.get_width()*variables.WIDTH_MULT), int(text_surface.get_height()*variables.HEIGHT_MULT))) # scale text to screen size
                self.surface.blit(text_surface, (self.rect.x + (self.rect.width - text_surface.get_width()) // 2,
                                            self.rect.y + (self.rect.height - text_surface.get_height()) // 2))
            
    def update(self, events, loopType):
        if events.type == pygame.MOUSEBUTTONDOWN and events.button == 1:
            if self.rect.collidepoint(events.pos):
                if self.visible:
                    if self.desc == "Edit":
                        variables.MOUSE_TYPE = 0
                        print("Edit tool selected")
                        print(variables.MOUSE_TYPE)

                    elif self.desc == "Line":
                        variables.MOUSE_TYPE = 1
                        print("Line tool selected")
                        print(variables.MOUSE_TYPE)

                    elif self.desc == "Arrow":
                        variables.MOUSE_TYPE = 2
                        print("Arrow tool selected")
                        print(variables.MOUSE_TYPE)

                    elif self.desc == "Add Team One Marker":
                        variables.MOUSE_TYPE = 0
                        print("Add Marker")
                        if len(Marker.markers) < 51:
                            Marker((100,100),(255,0,0))
                        else:
                            print("Max Markers reached")
                        print(len(Marker.markers))

                    elif self.desc == "Add Team Two Marker":
                        variables.MOUSE_TYPE = 0
                        print("Add Marker")
                        if len(Marker.markers) < 51:
                            Marker((1000,100),(0,0,255))
                        else:
                            print("Max Markers reached")
                        print(len(Marker.markers))

                    elif self.desc == "Add Ball":
                        variables.MOUSE_TYPE = 0
                        if len(Marker.markers) < 51:
                            Marker((954,572),(255,255,255),25)
                        else:
                            print("Max Markersreached")

                    elif self.desc == "Record":
                        variables.MOUSE_TYPE = 0
                        if variables.recording == False: # If not already recording, start recording
                            variables.recording = True
                            print("Recording started")


                    elif self.desc == "Stop":
                        if loopType == 0:
                            if variables.recording == True: # If recording, stop recording
                                variables.recording = False
                                print("Recording stopped")
                        elif loopType == 1:
                            variables.STOPPLAY = True
                            variables.paused = False

                    elif self.desc == "Pause/Play":
                        if loopType == 1:
                            if variables.paused:
                                variables.paused = False
                            else:
                                variables.paused = True

                    elif self.desc == "Save":
                        variables.save_ani = True ## Started to adopt using variables to communicate to the main function

                    elif self.desc == "Cancel": ## Reset
                        variables.animation['Objects'] = []
                    
                    elif self.desc == "DeleteMarker Local": # if delete button pressed
                        for marker in Marker.markers: # go through markers
                            if marker == variables.context_obj: # if the objects match
                                Marker.markers.remove(marker) #remove the marker
                                marker.kill()
                                print("Marker deleted")
                                variables.context_menu_visi = False #reset menu
                                variables.context_delete.visible = False
                        



                    elif self.desc == "AnMenu":
                        variables.playback = True

                    elif self.desc == "Menu":
                        print("Touched")
                        print(variables.menu_shown)
                        variables.menu_shown = not variables.menu_shown
                        print(variables.menu_shown)

                    elif self.desc == "SaveForm":
                        print("Save")
                        variables.save_formation = True
                        variables.MOUSE_TYPE = 0

                    elif self.desc == "LoadForm":
                        variables.Load_formation = True
                        variables.MOUSE_TYPE = 0

                    elif self.desc == "MenuReturn":
                        variables.return_to_main = True
                        variables.MOUSE_TYPE = 0
                    
                    elif self.desc == "clearAll":
                        variables.clear = ['tool','marker']

        if events.type == pygame.MOUSEBUTTONDOWN and events.button == 3:
            if self.rect.collidepoint(events.pos):
                if self.visible:
                    if self.desc == "Line" or self.desc == "Arrow":
                        variables.clear.append('tool')
                    
                    elif self.desc == "Add Team One Marker" or self.desc == "Add Team Two Marker":
                        variables.clear.append('marker')



        if loopType == 0: ## Layout editor
            if self.desc == "Delete Marker":
                self.visible = False
                if Marker.markerInteracting:
                    self.visible = True
                if Tool.interacting:
                    self.visible = True

            elif self.desc == "Stop": ## Outside of click check as must always be updating
                self.visible = False ## Only visible when recording
                if variables.recording:
                    self.visible = True

            elif self.desc == "Save":
                self.visible = False  ## Visible if there is an animation cached
                if not variables.animation['Objects'] == [] and variables.recording == False:
                    self.visible = True

            elif self.desc == "Cancel":
                self.visible = False ## ''
                if not variables.animation['Objects'] == [] and variables.recording == False:
                    self.visible = True

            elif self.desc == "SaveForm" or self.desc == "LoadForm" or self.desc == "MenuReturn": ## could swap for an allow list
                self.visible = False
                if variables.menu_shown:
                    self.visible = True


            if events.type == pygame.MOUSEBUTTONUP and events.button == 1:
                if self.desc == "Delete Marker":
                    if self.visible == True:
                        for marker in Marker.markers:
                            if marker.rect.colliderect(self.rect):
                                Marker.markers.remove(marker)
                                marker.kill()
                                print("Marker deleted")
                                Marker.markerInteracting = False

                        for tool in Tool.tools:
                            if tool.poly_mask_line is not None:
                                if self.rect.collidepoint(events.pos):
                                    print("Button Mouse collide")
                                    if tool.moving: ##### Detects if Tool is moving (is the one being interacted with) before deleting
                                        print("Tool deleted")
                                        Tool.tools.remove(tool)
                                        tool.kill()
                                        Tool.interacting = False
                                        self.visible = False ###
