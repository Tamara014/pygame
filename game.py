import pgzrun
import math
import random
from pygame import Rect
from character import Player
from enemy import Enemy, Goblin, Golem
from menu import Menu
from level import Level

GAME_WIDTH = 1000
GAME_HEIGHT = 600
GRAVITY = 0.6

STATE_MENU = 0
STATE_PLAYING = 1
STATE_GAME_OVER = 2
STATE_LEVEL_COMPLETE = 3

current_state = STATE_MENU
current_level = 1
player = None
level = None
menu = None
music_enabled = True
sound_enabled = True

def init_game():
    global player, level, menu
    player = Player(100, GAME_HEIGHT - 150, GAME_WIDTH, GAME_HEIGHT, GRAVITY)
    level = Level(GAME_WIDTH, GAME_HEIGHT)
    level.create_level_1()

def init_menu():
    global menu
    menu = Menu(GAME_WIDTH, GAME_HEIGHT)
    if music_enabled:
        music.play('background_menu')

def draw():
    global current_state
    
    if current_state == STATE_MENU:
        menu.draw()
    elif current_state == STATE_PLAYING:
        level.draw()
        player.draw()
        for enemy in level.enemies:
            enemy.draw()
        
        screen.draw.text(f"Level: {current_level}", (10, 10), color="white", fontsize=20)
        screen.draw.text(f"Score: {player.score}", (10, 40), color="white", fontsize=20)
        screen.draw.text(f"Health: {player.health}", (10, 70), color="white", fontsize=20)
        
    elif current_state == STATE_GAME_OVER:
        screen.fill("black")
        screen.draw.text("GAME OVER", (GAME_WIDTH // 2 - 150, GAME_HEIGHT // 2 - 100), 
                        color="red", fontsize=72)
        screen.draw.text(f"Final Score: {player.score}", (GAME_WIDTH // 2 - 150, GAME_HEIGHT // 2), 
                        color="white", fontsize=40)
        screen.draw.text("Press SPACE to return to menu", (GAME_WIDTH // 2 - 200, GAME_HEIGHT // 2 + 100), 
                        color="white", fontsize=24)
        
    elif current_state == STATE_LEVEL_COMPLETE:
        screen.fill("black")
        screen.draw.text("LEVEL COMPLETE!", (GAME_WIDTH // 2 - 200, GAME_HEIGHT // 2 - 100), 
                        color="green", fontsize=72)
        screen.draw.text(f"Score: {player.score}", (GAME_WIDTH // 2 - 150, GAME_HEIGHT // 2), 
                        color="white", fontsize=40)
        screen.draw.text("Press SPACE to continue", (GAME_WIDTH // 2 - 200, GAME_HEIGHT // 2 + 100), 
                        color="white", fontsize=24)

def update():
    global current_state, current_level, player, level
    
    if current_state == STATE_PLAYING:
        player.update()
        
        for enemy in level.enemies:
            enemy.update()
        
        for coin in level.coins[:]:
            if player.rect.colliderect(coin['rect']):
                level.coins.remove(coin)
                player.score += 10
                if sound_enabled:
                    sounds.coin_collect.play()
        
        for enemy in level.enemies:
            if player.rect.colliderect(enemy.rect):
                player.take_damage(10)
                if sound_enabled:
                    sounds.enemy_hit.play()
        
        if player.rect.colliderect(level.goal_rect):
            current_state = STATE_LEVEL_COMPLETE
            if music_enabled:
                music.stop()
        
        if player.rect.y > GAME_HEIGHT + 100:
            current_state = STATE_GAME_OVER
            if music_enabled:
                music.stop()
        
        if player.health <= 0:
            current_state = STATE_GAME_OVER
            if music_enabled:
                music.stop()

def on_key_down(key):
    global current_state, current_level, music_enabled, sound_enabled
    
    if current_state == STATE_MENU:
        menu.handle_key(key)
        action = menu.get_action()
        if action == "start":
            current_state = STATE_PLAYING
            init_game()
            if music_enabled:
                music.play('background_game')
        elif action == "toggle_sound":
            sound_enabled = not sound_enabled
            music_enabled = not music_enabled
            menu.update_sound_button(music_enabled)
        elif action == "exit":
            exit()
    
    elif current_state == STATE_PLAYING:
        player.handle_input(key)
    
    elif current_state == STATE_GAME_OVER or current_state == STATE_LEVEL_COMPLETE:
        if key == keys.SPACE:
            current_state = STATE_MENU
            init_menu()

def on_key_up(key):
    if current_state == STATE_PLAYING:
        player.handle_key_up(key)

def on_mouse_down(pos):
    if current_state == STATE_MENU:
        menu.handle_click(pos)
        action = menu.get_action()
        if action == "start":
            current_state = STATE_PLAYING
            init_game()
            if music_enabled:
                music.play('background_game')
        elif action == "toggle_sound":
            sound_enabled = not sound_enabled
            music_enabled = not music_enabled
            menu.update_sound_button(music_enabled)
        elif action == "exit":
            exit()

WIDTH = GAME_WIDTH
HEIGHT = GAME_HEIGHT
TITLE = "Platformer Hero"

init_menu()
pgzrun.go()
