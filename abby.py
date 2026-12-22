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
        self.falling = False

    def exist(self):
        if self.mobile:
            for target in stuff:
                if target == self:
                    continue
                else:
                    # check collision:

                    if not collision_check(self, target, [self.vel_X, self.vel_Y]):
                        continue
                    else:            
                        # snap to top
                        if self.pos_Y + (self.height / 2) < target.pos_Y - (target.height / 2):
                            self.pos_Y = target.pos_Y + (target.height / 2) - (self.height / 2)
                        elif self.pos_Y - (self.height / 2) > target.pos_Y + (target.height / 2):
                            self.pos_Y = target.pos_Y - (target.height / 2) - (self.height / 2)
                        self.vel_Y = 0
            self.pos_X += self.vel_X
            self.pos_Y += self.vel_Y
       
        # gravity
        if self.falling == True:
            self.vel_Y += gravity
        else:
            self.vel_Y = 0
        self.hitbox = pygame.Rect((self.pos_X, self.pos_Y, self.width, self.height))

class Character(Entity):

    def control(self):
        # movement
        key = pygame.key.get_pressed()

        if key[pygame.K_a] == True:
            self.pos_X += -5
       
        if key[pygame.K_d] == True:
            self.pos_X += 5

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

box = Entity("box", 100, 130, 60, 500, (90, 90, 225), True)
stuff.append(box)

box2 = Entity("box2", 100, 130, 500, 500, (90, 90, 225), True)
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

    # collision
    for checker in stuff:
        if checker.mobile == False:
            continue
        for target in stuff:
            if target == checker:
                continue
            else:
                # check collision:
                colliding = False

                if not collision_check(checker, target, [0, 0]):
                    pass

                else:
                    print(str(checker.name), "colliding")
                   
                    # move away
                    checker_centre_X = checker.pos_X + checker.width / 2
                    checker_centre_Y = checker.pos_Y + checker.height / 2
                    target_centre_X = target.pos_X + target.width / 2
                    target_centre_Y = target.pos_Y + target.height / 2

                    offset_X = checker_centre_X - target_centre_X
                    offset_Y = checker_centre_Y - target_centre_Y

                    magnitude = hypo(offset_X, offset_Y)

                    offset_X /= magnitude
                    offset_Y /= magnitude

                    offset_X *= offset_multi
                    offset_Y *= offset_multi

                    checker.pos_X += offset_X
                    checker.pos_Y += offset_Y

                    colliding = True

                if colliding:
                    checker.falling = False
                else:
                    checker.falling = True
                   

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
   
    pygame.display.update()

pygame.quit()