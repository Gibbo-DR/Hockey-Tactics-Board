from variable import *
import math

class Tool(pygame.sprite.Sprite):
    tools = pygame.sprite.Group()
    interacting = False
    def __init__(self, types, startPos, endPos, active = True):
        super().__init__()
        self.image = pygame.Surface((variables.SCREEN_WIDTH, variables.SCREEN_HEIGHT), pygame.SRCALPHA)
        self.startPos = startPos
        self.endPos = endPos
        self.types = types
        self.active = active
        print("Tool created")
        self.poly_mask_line = None
        self.moving = False
        self.X_offset = 0
        self.Y_offset = 0
        Tool.tools.add(self)

    def draw(self):
        if self.types == "Line":
            pygame.draw.line(self.image, variables.RED, self.startPos, self.endPos, 3)

        if self.types == "Arrow":
            arrow_length = 10*variables.WIDTH_MULT
            arrow_width = 10*variables.WIDTH_MULT

            dx = self.endPos[0] - self.startPos[0] #change in x
            dy = self.endPos[1] - self.startPos[1] #change in y
            magnitude = math.sqrt(dx ** 2 + dy ** 2) #direction of line

            #arrow_length = magnitude * (arrow_length_perc / 100)

            if magnitude != 0:
                unit_dx = dx / magnitude #Unit Vectors
                unit_dy = dy / magnitude #Track how x and y changes as the length of the line increases

                perp_dx = -unit_dy #Perpendicular Vectors
                perp_dy = unit_dx #Track How x and Y vary along the base of the arrow as it is perpendicular to the line

                arrow_base = (self.endPos[0] - unit_dx * arrow_length, self.endPos[1] - unit_dy * arrow_length) #The Coordinates of the base of the arrow based on how far from the endPos
                                                                                                            #arrow_base = (self.endPos[0] - unit_dx * arrow_length, self.endPos[1] - unit_dy * arrow_length)    

                arrow_top = (arrow_base[0] + perp_dx*arrow_width, arrow_base[1] + perp_dy*arrow_width) #Tracks the change in of the perpendicular base for x and y above the line
                arrow_bottom = (arrow_base[0] - perp_dx*arrow_width, arrow_base[1] - perp_dy*arrow_width) #same as above but below the line

                pygame.draw.polygon(self.image, variables.RED, [self.endPos, arrow_top, arrow_bottom])

            # Draw the arrow line
            pygame.draw.line(self.image, variables.RED, self.startPos, self.endPos, 3)            
        variables.screen.blit(self.image, (0, 0))

    def update(self, event):

        if self.types == "Line":

            if self.active:

                if event.type == pygame.MOUSEMOTION:
                    self.endPos = pygame.mouse.get_pos()
                    print("Mouse moved, updating line")



                if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                    self.active = False
                    self.endPos = pygame.mouse.get_pos()
                    print("Mouse released, finalizing line")
                    self.poly_mask_line = pygame.mask.from_surface(self.image)
                    print("Mask created for line")

                self.image.fill((0, 0, 0, 0))


            elif self.active == False: #and self.poly_mask_line is not None

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    print("ts even working vro")
                    print(self.active)

                    self.poly_mask_line = pygame.mask.from_surface(self.image)
                    print(self.poly_mask_line.get_at(event.pos))

                    if self.poly_mask_line.get_at(event.pos) == 1:
                        print("Mouse pressed on line")
                        self.moving = True
                        self.X_offset = (self.startPos[0] - event.pos[0],self.endPos[0] - event.pos[0])
                        self.Y_offset = (self.startPos[1] - event.pos[1],self.endPos[1] - event.pos[1])


                if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                    if self.moving:
                        self.moving = False
                        self.startPos = (event.pos[0] + self.X_offset[0], event.pos[1] + self.Y_offset[0])
                        self.endPos = (event.pos[0] + self.X_offset[1], event.pos[1] + self.Y_offset[1])
                        print("Mouse released post move, getting mask")


                if event.type == pygame.MOUSEMOTION:
                    if self.moving:
                        self.startPos = (event.pos[0] + self.X_offset[0], event.pos[1] + self.Y_offset[0])
                        self.endPos = (event.pos[0] + self.X_offset[1], event.pos[1] + self.Y_offset[1])
                        print("Mouse moved, updating line position")

                if self.moving:
                    Tool.interacting = True

                self.image.fill((0, 0, 0, 0))

        
        
        
        
        
        
        
        
        
        
        
        
        elif self.types == "Arrow":
            arrow_length = 10*variables.WIDTH_MULT
            arrow_width = 10*variables.WIDTH_MULT

            if self.active:

                if event.type == pygame.MOUSEMOTION:
                    self.endPos = pygame.mouse.get_pos()
                    print("Mouse moved, updating line")



                if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                    self.active = False
                    self.endPos = pygame.mouse.get_pos()
                    print("Mouse released, finalizing line")
                    self.poly_mask_line = pygame.mask.from_surface(self.image)
                    print("Mask created for line")

                self.image.fill((0, 0, 0, 0))


            elif self.active == False:

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    print("ts even working vro")
                    print(self.active)

                    if self.active == False:
                        self.poly_mask_line = pygame.mask.from_surface(self.image)
                        print(self.poly_mask_line.get_at(event.pos))

                        if self.poly_mask_line.get_at(event.pos) == 1:
                            print("Mouse pressed on line")
                            self.moving = True
                            self.X_offset = (self.startPos[0] - event.pos[0],self.endPos[0] - event.pos[0])
                            self.Y_offset = (self.startPos[1] - event.pos[1],self.endPos[1] - event.pos[1])


                if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                    if self.moving:
                        self.moving = False
                        self.startPos = (event.pos[0] + self.X_offset[0], event.pos[1] + self.Y_offset[0])
                        self.endPos = (event.pos[0] + self.X_offset[1], event.pos[1] + self.Y_offset[1])
                        print("Mouse released post move, getting mask")


                if event.type == pygame.MOUSEMOTION:
                    if self.moving:
                        self.startPos = (event.pos[0] + self.X_offset[0], event.pos[1] + self.Y_offset[0])
                        self.endPos = (event.pos[0] + self.X_offset[1], event.pos[1] + self.Y_offset[1])
                        print("Mouse moved, updating arrow position")

                if self.moving:
                    Tool.interacting = True

                self.image.fill((0, 0, 0, 0))