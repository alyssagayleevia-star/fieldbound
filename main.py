import pygame
import random
import math


pygame.init()

#game window
bottom_panel = 200
screen_width = 1500
screen_height = 700 + bottom_panel

pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Fieldbound")
clock = pygame.time.Clock()
FPS = 60

#background image
background_img = pygame.image.load('images/background.png').convert_alpha()

new_icon = pygame.image.load('images/game icon.png')
pygame.display.set_icon(new_icon)

#panel image
panel_img = pygame.image.load('images/blocks.png').convert_alpha()




def draw_bg():
    screen.blit(background_img, (0, 0))

#function for drawing panel
def draw_panel():
    screen.blit(panel_img, (0, screen_height - bottom_panel))

#fighter class
class knight():
    def __init__(self, x, y, name, max_hp, strength, potions):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.strength = strength
        self.start_potions = potions
        self.potions = potions
        self.alive = True
        self.animation_list = []
        self.frame_index = 0
        self.action = 0 #0:idle, #1:jump, 2#run, 3#attack
        self.update_time = pygame.time.get_ticks()
        #load idle images
        temp_list = []
        for i in range(8):
            img = pygame.image.load(f'assets/idle/{i}.png')
            img = pygame.transform.scale(img, (300,300))
            temp_list.append(img)
        self.animation_list.append(temp_list)
        #load jump images
        temp_list = []
        for i in range(8):
            img = pygame.image.load(f'assets/jump/{i}.png')
            img = pygame.transform.scale(img, (300,300))
            temp_list.append(img)
        self.animation_list.append(temp_list)
        #load run images
        temp_list = []
        for i in range(8):
            img = pygame.image.load(f'assets/run/{i}.png')
            img = pygame.transform.scale(img, (300,300))
            temp_list.append(img)
        self.animation_list.append(temp_list)
        #load attack images
        temp_list = []
        for i in range(18):
            img = pygame.image.load(f'assets/attack/{i}.png')
            img = pygame.transform.scale(img, (300,300))
            temp_list.append(img)
        self.animation_list.append(temp_list)
        self.image = self.animation_list[self.action][self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        self.image = self.animation_list
        self.direction =  0
        self.on_ground = True
        self.flip = False
        self.vel_y = 0
        self.coil_count = 0
        self.run_speed = 100


    def update(self):
        animation_cooldown = 70
    #handle animation
    #update image
        self.image = self.animation_list[self.action][self.frame_index]
    #check if enought time has passed since the last update
        if pygame.time.get_ticks() - self.update_time > animation_cooldown:
            self.update_time = pygame.time.get_ticks()
            self.frame_index += 1
    #if the list has run out then reset back to the start
        if self.frame_index >= len(self.animation_list[self.action]):
            self.frame_index = 0
    def move(self):
        Speed = 4.5
        run_multi = 10
        dx = 0
        dy = 0
        moving = False

        keys = pygame.key.get_pressed()

        #movement
        if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
           Speed = run_multi
        if keys[pygame.K_LEFT]:
            dx = -Speed
            self.flip = True
            self.direction = -1
            moving = True
        if keys[pygame.K_RIGHT]:
            dx = Speed
            self.flip = False
            self.direction = 1
            moving = True
        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel_y = -20
            self.on_ground = False
            self.set_action(1)
        if keys[pygame.K_z]:
            self.set_action(3)
        elif moving:
            self.set_action(2)
        else:
            self.set_action(0)

        if self.rect.centerx + dx < 0:
            dx = -self.rect.centerx
        if self.rect.centerx + dx > screen_width:
            dx = screen_width - self.rect.centerx
        

        self.vel_y += 1
        self.rect.y += self.vel_y
        if self.rect.bottom >= 755:
            self.rect.bottom = 755
            self.vel_y = 0
            self.on_ground = True

 

        self.rect.x += dx
        self.rect.y += dy


    def draw(self, surface):
        flipped_img = pygame.transform.flip(self.image, self.flip, False)
        surface.blit(flipped_img, self.rect)
    
    def set_action(self, new_action):
        if self.action != new_action:
            self.action = new_action
            self.frame_index = 0
            self.update_time = pygame.time.get_ticks()

knight = knight(50, 605, 'knight.png', 30, 10, 3)


class Loot(pygame.sprite.Sprite):
    def __init__(self, x, y, loot_type):
        super().__init__()
        self.loot_type = loot_type
        self.image = pygame.image.load(f'loot/{loot_type}.png')
        self.image = pygame.transform.scale(self.image, (55,55))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.vel_y = 0
        self.falling = True
        
    def update(self):
        if self.falling:
            self.vel_y += 1
            self.rect.y += self.vel_y

            if self.rect.bottom >= 700:  # ground level
                self.rect.bottom = 700
                self.falling = False
                self.vel_y = 0

    def draw(self, surface):
        surface.blit(self.image, self.rect)


loot_group = pygame.sprite.Group()

# Load this once before the main loop
coil_icon = pygame.image.load('loot/coil.png')
coil_icon = pygame.transform.scale(coil_icon, (60, 60))  # Resize as needed

pygame.font.init()
font = pygame.font.SysFont(None, 70)


pickup_radius = 100
MAX_LOOT = 5
spawn_interval = 10000
last_spawn_time = pygame.time.get_ticks()



run = True
while run:

    clock.tick(FPS)

    #background
    draw_bg()
    
    #draw panel
    draw_panel()
    
    knight.move()
    #Knight
    knight.update()
    knight.draw(screen)

  

    # Render the coil count text
    coil_text = font.render(str(knight.coil_count), True, (255, 255, 255))

    # Position icon at upper right corner (20 px from right and top)
    icon_rect = coil_icon.get_rect(topright=(screen_width - 40, 20))  # Leave space for text

    # Position text just right of the icon (a few pixels gap)
    text_rect = coil_text.get_rect(topleft=(icon_rect.right + 0, 30))  

    # Draw icon and text
    screen.blit(coil_icon, icon_rect)
    screen.blit(coil_text, text_rect)


    loot_group.update()
    for loot_item in loot_group:
        loot_item.draw(screen)

    for loot in loot_group.copy():
        dx = knight.rect.centerx - loot.rect.centerx
        dy = knight.rect.centery - loot.rect.centery
        distance = math.hypot(dx,dy)

        if distance < pickup_radius:
            if loot.loot_type == 'health':
                knight.hp = min(knight.max_hp, knight.hp + 10)
            elif loot.loot_type == 'coil':
                knight.coil_count += 1
            elif loot.loot_type == 'attack':
                knight.strength += 1
            
            loot_group.remove(loot)
             
                    

    current_time = pygame.time.get_ticks()
    if current_time - last_spawn_time >= spawn_interval and len(loot_group) < MAX_LOOT:
        for _ in range(5):
            loot_type = random.choices(['health', 'coil', 'attack'], weights=[1,6,1], k=1)[0]
            x = random.randint(50, screen_width - 50)
            loot = Loot(x, -50, loot_type)
            loot_group.add(loot)
        last_spawn_time = current_time  # reset spawn timer


    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        
    pygame.display.update()


    
pygame.quit()