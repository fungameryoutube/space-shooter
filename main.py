from pygame import *
from random import randint
from time import sleep
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, x, y, speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image),(player_x, player_y))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 640:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('bullet1.png', 15, 20, self.rect.centerx, self.rect.top, -15)
        bullets.add(bullet)


class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.x = randint(0, 640)
            self.rect.y = 0
            return True
        return False
class Asteroid(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.x = randint(0, 640)
            self.rect.y = 0



class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

monsters = sprite.Group()
bullets = sprite.Group()
asteroids = sprite.Group()

monster1 = Enemy('enemy1.png', 60, 60, randint(0,640), -20, randint(1,3))
monster2 = Enemy('enemy1.png', 60, 60, randint(0,640), -20, randint(1,3))
monster3 = Enemy('enemy2.png', 60, 60, randint(0,640), -20, randint(1,3))
monster4 = Enemy('enemy2.png', 60, 60, randint(0,640), -20, randint(1,3))
monster5 = Enemy('enemy3.png', 60, 60, randint(0,640), -20, randint(1,3))
monster6 = Enemy('enemy3.png', 60, 60, randint(0,640), -20, randint(1,3))
asteroid1 = Asteroid('asteroid.png', 60, 60, randint(0,640), -20, randint(2,4))
asteroid2 = Asteroid('asteroid.png', 60, 60, randint(0,640), -20, randint(2,4))
asteroids.add(asteroid1, asteroid2) 
monsters.add(monster1, monster2, monster3, monster4,monster5,monster6)

player = Player('rocket.png', 60, 60, 350, 400, 10)




window = display.set_mode((700,500))
display.set_caption('Space_shoot')

clock = time.Clock()
FPS = 60

bg = transform.scale(image.load('galaxy.jpg'),(700,500))
mixer.init()
mixer.music.load('space.ogg')
mixer.music.set_volume(0.3)
mixer.music.play()
bullet_sound = mixer.Sound('fire_bullet.mp3')
font.init()
font_style = font.Font(None, 36)
missed = 0
killed = 0
fires = 0
is_reloading = False
last_time = 0



game = True
finish = False
while game:
    window.blit(bg, (0,0))
    if not finish:

        player.update()
        player.reset()

        bullets.update()
        bullets.draw(window)
        for i in monsters:
            if i.update():
                missed += 1
        monsters.draw(window)
        asteroids.update()
        asteroids.draw(window)

        if fires >= 5 and not is_reloading:
            is_reloading = True
            last_time = time.get_ticks()

        if is_reloading:
            current_time = time.get_ticks()
            if current_time - last_time >= 3000:
                fires = 0
                is_reloading = False
            else:
                reload_text = font_style.render('Перезарядка...', True, (255, 255, 0))
                window.blit(reload_text, (260, 420))



    collides = sprite.groupcollide(monsters, bullets, True, True)

    for _ in collides:
        killed += 1
        monster = Enemy('enemy' + str(randint(1,3)) + '.png',  60, 60, randint(0,640), -20, randint(1,3))
        monsters.add(monster)

    if killed >= 10:
        finish = True
        winner = font_style.render('ПОБЕДА', True, (0, 255, 0))
        window.blit(winner, (275, 250))
        
    if missed >= 3 or sprite.spritecollide(player, monsters, False):
        finish = True
        losed = font_style.render('ПРОИГРЫШ', True, (255, 0, 0))
        window.blit(losed, (275, 250))
    if sprite.spritecollide(player, asteroids, False):
        finish = True
        losed = font_style.render('ПРОИГРЫШ', True, (255, 0, 0))
        window.blit(losed, (275, 250))

    missed_text = font_style.render('Пропущено: ' + str(missed), True, (255, 0, 0))
    killed_text = font_style.render('Сбито: ' + str(killed), True, (255, 255, 255))
    window.blit(missed_text, (10, 10))
    window.blit(killed_text, (10, 50))


    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_UP:
                if fires < 5 and not is_reloading:
                        
                    player.fire()
                    bullet_sound.play()
                    fires += 1
    display.update()
    time.delay(30)
