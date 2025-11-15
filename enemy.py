import random
from pygame import Rect

class Enemy:
    
    def __init__(self, x, y, min_x, max_x, enemy_type="goblin"):
        self.x = x
        self.y = y
        self.min_x = min_x
        self.max_x = max_x
        self.enemy_type = enemy_type
        self.width = 40
        self.height = 45
        self.rect = Rect(x, y, self.width, self.height)
        
        self.velocity_x = 2 if random.choice([True, False]) else -2
        self.animation_frame = 0
        self.animation_counter = 0
        self.animation_speed = 6
        self.walk_frames = 4
        self.idle_frames = 3
        self.is_moving = True
        
        self.attack_cooldown = 0
        self.attack_range = 80
    
    def update(self):
        self.x += self.velocity_x
        
        if self.x <= self.min_x:
            self.x = self.min_x
            self.velocity_x = abs(self.velocity_x)
        elif self.x + self.width >= self.max_x:
            self.x = self.max_x - self.width
            self.velocity_x = -abs(self.velocity_x)
        
        self.rect.x = self.x
        self.rect.y = self.y
        
        self.update_animation()
        
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
    
    def update_animation(self):
        self.animation_counter += 1
        
        if self.animation_counter >= self.animation_speed:
            self.animation_counter = 0
            self.animation_frame = (self.animation_frame + 1) % self.walk_frames
    
    def draw(self):
        pass
    
    def take_damage(self, damage):
        pass

class Goblin(Enemy):
    
    def __init__(self, x, y, min_x, max_x):
        super().__init__(x, y, min_x, max_x, "goblin")
        self.health = 30
        self.velocity_x = 3 if self.velocity_x > 0 else -3
        self.color = "green"
    
    def draw(self):
        screen.draw.filled_rect(
            Rect(self.x + 8, self.y + 8, 24, 20),
            self.color
        )
        
        screen.draw.filled_circle(
            (self.x + 20, self.y + 5),
            5,
            self.color
        )
        
        screen.draw.filled_circle(
            (self.x + 17, self.y + 3),
            1,
            "red"
        )
        screen.draw.filled_circle(
            (self.x + 23, self.y + 3),
            1,
            "red"
        )
        
        leg_offset = (self.animation_frame % 2) * 4
        screen.draw.line(
            (self.x + 13, self.y + 28),
            (self.x + 13 - leg_offset, self.y + 40),
            self.color
        )
        screen.draw.line(
            (self.x + 27, self.y + 28),
            (self.x + 27 + leg_offset, self.y + 40),
            self.color
        )
        
        arm_offset = (self.animation_frame % 2) * 3
        screen.draw.line(
            (self.x + 10, self.y + 15),
            (self.x + 8 - arm_offset, self.y + 20),
            self.color
        )
        screen.draw.line(
            (self.x + 30, self.y + 15),
            (self.x + 32 + arm_offset, self.y + 20),
            self.color
        )
    
    def take_damage(self, damage):
        self.health -= damage

class Golem(Enemy):
    
    def __init__(self, x, y, min_x, max_x):
        super().__init__(x, y, min_x, max_x, "golem")
        self.health = 80
        self.width = 50
        self.height = 55
        self.rect = Rect(x, y, self.width, self.height)
        self.velocity_x = 1.5 if self.velocity_x > 0 else -1.5
        self.color = "gray"
        self.walk_frames = 3
    
    def draw(self):
        bob = 2 if (self.animation_frame % 2) == 0 else 0
        screen.draw.filled_rect(
            Rect(self.x + 5, self.y + 10 - bob, 40, 30),
            self.color
        )
        
        screen.draw.filled_rect(
            Rect(self.x + 10, self.y + 3 - bob, 30, 15),
            self.color
        )
        
        screen.draw.filled_circle(
            (self.x + 15, self.y + 8 - bob),
            2,
            "red"
        )
        screen.draw.filled_circle(
            (self.x + 35, self.y + 8 - bob),
            2,
            "red"
        )
        
        screen.draw.filled_rect(
            Rect(self.x + 10, self.y + 40 - bob, 10, 15),
            self.color
        )
        screen.draw.filled_rect(
            Rect(self.x + 30, self.y + 40 - bob, 10, 15),
            self.color
        )
        
        arm_swing = (self.animation_frame % 3) - 1
        screen.draw.line(
            (self.x + 8, self.y + 20 - bob),
            (self.x + 3 + (arm_swing * 2), self.y + 30 - bob),
            self.color
        )
        screen.draw.line(
            (self.x + 42, self.y + 20 - bob),
            (self.x + 47 - (arm_swing * 2), self.y + 30 - bob),
            self.color
        )
    
    def take_damage(self, damage):
        self.health -= damage // 2
