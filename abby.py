import pygame
import math

pygame.init()

def hypo(X, Y):
    length = X ** 2 + Y ** 2
    length = math.sqrt(length)
    return length
                               
def collision_check(checker, target, offset):
    if checker.pos_Y + checker.height + offset[1] < target.pos_Y:
        # print("above")
        return False
   
    elif checker.pos_Y + offset[1] > target.pos_Y + target.height:
        # print("below")
        return False
   
    elif checker.pos_X + checker.width + offset[0] < target.pos_X:
        # print("left")
        return False
   
    elif checker.pos_X + offset[0] > target.pos_X + target.width:
        # print("right")
        return False

    else:
        return True

# Check collision of "checker" against a "Stuff" list of objects
def collisions_check(checker, stuff, offset):
    for target in stuff:
        if target == checker:
            continue
        if collision_check(checker, target, offset):
            return True
    return False

# Move the "checker" entity in the specified direction but stop if we hit something
def move_in_direction(checker, stuff, dx, dy):
    # If the vector is zero, we can just bail out
    if dx == 0 and dy == 0:
        return

    # If the target destination has no collisions, move us right there
    if not collisions_check(checker, stuff, [dx, dy]):
        checker.pos_X += dx
        checker.pos_Y += dy
        return

    # Divide the movement into small steps to check for collisions, and stop when we hit something
    steps = 20

    for step in range(1, steps + 1):
        # So the fraction is like 1/20, 2/20, 3/20, ..., 20/20. This is how far along the movement we are.
        fraction = step / steps

        # As soon as we find a collision, we can stop checking further steps.
        if collisions_check(checker, stuff, [dx * fraction, dy * fraction]):
            break

        # If we didn't collide, we can move
        checker.pos_X = checker.pos_X + dx * fraction
        checker.pos_Y = checker.pos_Y + dy * fraction

class Entity:
    def __init__(self, name, width, height, pos_X, pos_Y, colour, mobile):
        self.name = name
        self.width = width
        self.height = height
        self.colour = colour
        self.pos_X = pos_X
        self.pos_Y = pos_Y
        self.vel_X = 0
        self.vel_Y = 0
        self.hitbox = pygame.Rect((pos_X, pos_Y, width, height))
        self.mobile = mobile

    def exist(self):
        if self.mobile:
            move_in_direction(self, stuff, self.vel_X, self.vel_Y)
            
        # gravity
        if collisions_check(self, stuff, [0, 1]) == False:
            self.vel_Y += gravity
        else:
            self.vel_Y = 0
        self.hitbox = pygame.Rect((self.pos_X, self.pos_Y, self.width, self.height))

class Character(Entity):

    def control(self):
        # movement
        key = pygame.key.get_pressed()

        if key[pygame.K_a] == True:
            move_in_direction(self, stuff, -5, 0)
       
        if key[pygame.K_d] == True:
            move_in_direction(self, stuff, 5, 0)

        if key[pygame.K_SPACE] == True:
            for target in stuff:
                if target == self:
                    continue
                else:
                    # check collision:
    
                    if collision_check(self, target, [0, 10]):
                        self.vel_Y = -7
       
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

screen = pygame. display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Babel")

timer = pygame.time.Clock()
fps= 60

run = True

gravity = 0.25
offset_multi = 1

stuff = []

# objects
# entity = Entity(width, height, pos_X, pos_Y, (R, G, B), moves)

player = Character("player", 50, 95, 400, 200, (255, 0, 0), True)
stuff.append(player)

box = Entity("box", 100, 130, 60, 350, (90, 90, 225), True)
stuff.append(box)

box2 = Entity("box2", 100, 130, 500, 350, (90, 90, 225), True)
stuff.append(box2)

ground = Entity("ground", 800, 100, 0, 500, (0, 150, 0), False)
stuff.append(ground)

while run:
    timer.tick(fps)
    screen.fill("black")

    # exist
    player.exist()
    player.control()

    for i in stuff:
        i.exist()
        pygame.draw.rect(screen, i.colour, i.hitbox)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
   
    pygame.display.update()

pygame.quit()