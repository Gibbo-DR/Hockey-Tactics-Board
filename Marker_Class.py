from variable import *

class Marker(pygame.sprite.Sprite):
    markers = pygame.sprite.Group()
    markerInteracting = False
    def __init__(self, coord, colour, size=50): # default value so size can be ommitted for normal markers
        super().__init__()
        self.size = size # stored diameter of marker
        radius = round(self.size/2) # temp radius var for construction and placement positions
        pos = round(self.size/2.5) # temp radius for foreground circle
        self.image = pygame.Surface((self.size*variables.WIDTH_MULT, self.size*variables.HEIGHT_MULT), pygame.SRCALPHA) ## Gets the size of the Marker's rectangular background (transparent)
        pygame.draw.circle(self.image, variables.BLACK, (radius*variables.WIDTH_MULT, radius*variables.HEIGHT_MULT), radius*variables.WIDTH_MULT) ## Draws the background circle (black)
        pygame.draw.circle(self.image, colour, (radius*variables.WIDTH_MULT, radius*variables.HEIGHT_MULT), pos*variables.WIDTH_MULT) ## Foregorund circle (coloured)
        self.rect = self.image.get_rect()
        self.rect.center = coord
        self.dragging = False
        self.offset_x = 0
        self.offset_y = 0
        self.colour = colour
        self.id = len(Marker.markers) + 1

        # # context menu for each marker
        # self.context_menu = None
        # self.context_visi = False



        Marker.markers.add(self)

    def draw(self):
        variables.screen.blit(self.image, self.rect)
        # if self.context_visi and self.context_menu:
        #     variables.screen.blit(self.context_menu, (self.rect.midright))

    def update(self, event):
        # # if clicked anywhere but context menu, close context menu
        # if event.type == pygame.MOUSEBUTTONDOWN:
        #     if self.context_visi:
        #         menu_rect = self.context_menu.get_rect(topleft=(self.rect.midright))
        #         if not menu_rect.collidepoint(event.pos):
        #             self.context_visi = False
        if event.type == pygame.MOUSEBUTTONDOWN: # if mouse used
            if variables.context_menu_visi: # if the menu is already visible
                if not variables.context_menu_rect.collidepoint(event.pos): # if click ouside menu
                    variables.context_menu_visi = False # set menu to false
                    variables.context_delete.visible = False # hide the button

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                if variables.MOUSE_TYPE == 0:
                    self.dragging = True
                    self.offset_x = self.rect.x - event.pos[0]
                    self.offset_y = self.rect.y - event.pos[1]
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION:
            if self.dragging:
                self.rect.x = event.pos[0] + self.offset_x
                self.rect.y = event.pos[1] + self.offset_y

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3: # right click
            if self.rect.collidepoint(event.pos): # over marker
                variables.context_menu_rect.topleft = event.pos # set the context menu rect to the mouse position (move menu)
                variables.context_menu_visi = True # show the menu
                variables.context_delete.rect.topleft = (variables.context_menu_rect.x + 10*variables.WIDTH_MULT, variables.context_menu_rect.y + 10*variables.HEIGHT_MULT) # move the button
                # if more buttons are added, I could group them and move them all at once.
                variables.context_delete.visible = True # show del button
                variables.context_obj = self # set the context object to the marker that is being edited (allows deletion of exact marker)


        if self.dragging:
            Marker.markerInteracting = True
