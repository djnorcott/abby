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

def how_far_before_collision(checker, target, dx, dy):
    # If we're not going anywhere, no need to do anything fancy
    if dx == 0 and dy == 0:
        return 1.0
    # If we're not colliding at the end of our movement, we can move the full distance
    if not collision_check(checker, target, [dx, dy]):
        return 1.0
    # If we're colliding at the start of our movement, we can't move at all
    if collision_check(checker, target, [0, 0]):
        return 0.0

    # We'll divide the movement into a number of steps and check each step for collision.
    # The last step that doesn't collide is how far we can move.
    steps = 20
    last_safe = 0.0

    for step in range(1, steps + 1):
        # So the fraction is like 1/20, 2/20, 3/20, ..., 20/20. This is how far along the movement we are.
        fraction = step / steps

        # As soon as we find a collision, we can stop checking further steps.
        if collision_check(checker, target, [dx * fraction, dy * fraction]):
            break

        # If we didn't collide, update how far we've checked so far
        last_safe = fraction

    # Return the fraction of the target vector we can move without colliding
    return last_safe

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
        self.falling = True

    def exist(self):
        if self.mobile:
            # Move and collide on X, then move and collide on Y (from the updated X position)
            # So that we can handle horizontal and vertical collisions separately
            dx = self.vel_X
            t_x = 1.0
            for target in stuff:
                if target == self:
                    continue
                t_target = how_far_before_collision(self, target, dx, 0)
                if t_target < t_x:
                    t_x = t_target

            self.pos_X += dx * t_x
            if t_x < 1.0:
                self.vel_X = 0

            # 2. Move and collide on Y (from the updated X position)
            dy = self.vel_Y
            t_y = 1.0
            for target in stuff:
                if target == self:
                    continue
                t_target = how_far_before_collision(self, target, 0, dy)
                if t_target < t_y:
                    t_y = t_target

            self.pos_Y += dy * t_y
            if t_y < 1.0:
                self.vel_Y = 0
       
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

        self.vel_X = 0
        if key[pygame.K_a] == True:
            self.vel_X = -5
       
        if key[pygame.K_d] == True:
            self.vel_X = 5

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

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Babel")

timer = pygame.time.Clock()
fps = 60

run = True

gravity = 0.25
offset_multi = 1

stuff = []

# objects
# entity = Entity(width, height, pos_X, pos_Y, (R, G, B), moves)

player = Character("player", 50, 95, 400, 200, (255, 0, 0), True)
stuff.append(player)

box = Entity("box", 100, 130, 60, 370, (90, 90, 225), True)
stuff.append(box)

box2 = Entity("box2", 100, 130, 500, 370, (90, 90, 225), True)
stuff.append(box2)

ground = Entity("ground", 800, 100, 0, 500, (0, 150, 0), False)
stuff.append(ground)

while run:
    timer.tick(fps)
    screen.fill("black")

    # exist
    player.control()

    for i in stuff:
        i.exist()
        pygame.draw.rect(screen, i.colour, i.hitbox)

    # collision
    for checker in stuff:
        if checker.mobile == False:
            continue
        colliding = False
        for target in stuff:
            if target == checker:
                continue
            if collision_check(checker, target, [0, 1]):
                colliding = True
                break

        if colliding:
            checker.falling = False
        else:
            checker.falling = True

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
   
    pygame.display.update()

pygame.quit()