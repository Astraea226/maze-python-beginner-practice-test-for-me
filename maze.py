from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed

class Enemy(GameSprite):
    direction = "left"
    def update(self):
        if self.rect.x <= 450:
            self.direction = "right"
        if self.rect.x > win_width - 105:
            self.direction = "left"

        if self.direction == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.color_1 = color_1
        self.color_2 = color_2
        self.color_3 = color_3
        self.width = wall_width
        self.height = wall_height
        self.image = Surface((self.width, self.height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y

    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class WIN(sprite.Sprite):
    def __init__(self, font_color, font_size, font_x, font_y):
        super().__init__()
        self.font = font.Font(None, font_size)
        self.image = self.font.render('YOU WIN!', True, font_color)
        self.rect = self.image.get_rect()
        self.rect.x = font_x
        self.rect.y = font_y

class SUPERWIN(sprite.Sprite):
    def __init__(self, font_color, font_size, font_x, font_y):
        super().__init__()
        self.font = font.Font(None, font_size)
        self.image = self.font.render('SECRET WIN!!!', True, font_color)
        self.rect = self.image.get_rect()
        self.rect.x = font_x
        self.rect.y = font_y

class LOSE(sprite.Sprite):
    def __init__(self, font_color, font_size, font_x, font_y):
        super().__init__()
        self.font = font.Font(None, font_size)
        self.image = self.font.render('YOU LOSE!', True, font_color)
        self.rect = self.image.get_rect()
        self.rect.x = font_x
        self.rect.y = font_y


win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Maze")
background = transform.scale(image.load("background.jpg"), (win_width, win_height))

'''game character'''
spriteM = Player('hero.png', 5, win_height - 80, 5)
monster = Enemy('cyborg.png', win_width - 80, 200, 3)
wall1 = Wall(154, 205, 50, 100, 20, 450, 10)   
wall2 = Wall(154, 205, 50, 100, 480, 450, 10)  
wall3 = Wall(154, 205, 50, 100, 30, 10, 300) 
wall4 = Wall(154, 205, 50, 240, 200, 10, 300)
wall5 = Wall(154, 205, 50, 400, 25, 10, 300)
wall6 = Wall(154, 205, 50, 540, 30, 10, 110)
wall7 = Wall(154, 205, 50, 550, 20, 120, 10)  
wall8 = Wall(154, 205, 50, 660, 20, 10, 120)

final = GameSprite('treasure.png', win_width - 120, win_height - 450 , 0)
final2 = GameSprite('SecretTreasure.png', win_width - 270, win_height - 450 , 0)

game = True
finish = False
clock = time.Clock()
FPS = 100

#music
mixer.init()
font.init()
mixer.music.load('jungles.ogg')
mixer.music.play()

if spriteM.rect.colliderect(monster.rect):
    finish = True
    window.blit(LOSE((255, 0, 0), 80, win_width // 2 - 200, win_height // 2 - 100), (win_width // 2 - 200, win_height // 2 - 100))

elif spriteM.rect.colliderect(final.rect):
    finish = True
    window.blit(WIN((0, 255, 0), 80, win_width // 2 - 200, win_height // 2 - 100), (win_width // 2 - 200, win_height // 2 - 100))


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
        window.blit(background, (0, 0))
        spriteM.update()
        monster.update()

        spriteM.reset()
        monster.reset()
        final.reset()
        final2.reset()

        # Draw the walls
        wall1.draw_wall()
        wall2.draw_wall()
        wall3.draw_wall()
        wall4.draw_wall()
        wall5.draw_wall()
        wall6.draw_wall()
        wall7.draw_wall()
        wall8.draw_wall()

        if (spriteM.rect.colliderect(monster.rect) 
            or spriteM.rect.colliderect(wall1.rect) 
            or spriteM.rect.colliderect(wall2.rect) 
            or spriteM.rect.colliderect(wall3.rect)
            or spriteM.rect.colliderect(wall4.rect)
            or spriteM.rect.colliderect(wall5.rect)
            or spriteM.rect.colliderect(wall6.rect)
            or spriteM.rect.colliderect(wall7.rect)
            or spriteM.rect.colliderect(wall8.rect)):
            finish = True
            window.blit(LOSE((255, 0, 0), 80, win_width // 2 - 200, win_height // 2 - 100).image, (win_width // 2 - 200, win_height // 2 - 100))

        elif spriteM.rect.colliderect(final.rect):
            finish = True
            window.blit(WIN((0, 255, 0), 80, win_width // 2 - 200, win_height // 2 - 100).image, (win_width // 2 - 200, win_height // 2 - 100))
        
        elif spriteM.rect.colliderect(final2.rect):
            finish = True
            window.blit(SUPERWIN((0, 255, 0), 80, win_width // 2 - 270, win_height // 2 - 100).image, (win_width // 2 - 270, win_height // 2 - 100))

    display.update()
    clock.tick(FPS)
