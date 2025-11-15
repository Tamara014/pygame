from pygame import Rect

class Player:
    
    def __init__(self, x, y, game_width, game_height, gravity):
        self.x = x
        self.y = y
        self.game_width = game_width
        self.game_height = game_height
        self.width = 40
        self.height = 50
        self.rect = Rect(x, y, self.width, self.height)
        
        self.velocity_y = 0
        self.velocity_x = 0
        self.gravity = gravity
        self.max_speed = 5
        self.jump_power = 15
        self.is_jumping = False
        self.is_on_ground = False
        
        self.animation_frame = 0
        self.animation_counter = 0
        self.animation_speed = 5
        self.idle_frames = 4
        self.walk_frames = 6
        self.is_moving = False
        self.facing_right = True
        
        self.health = 100
        self.score = 0
        self.invincible_counter = 0
        self.invincible_time = 60
    
    def handle_input(self, key):
        if key == "LEFT":
            self.velocity_x = -self.max_speed
            self.facing_right = False
            self.is_moving = True
        elif key == "RIGHT":
            self.velocity_x = self.max_speed
            self.facing_right = True
            self.is_moving = True
        elif key == "SPACE":
            if self.is_on_ground:
                self.velocity_y = -self.jump_power
                self.is_jumping = True
                self.is_on_ground = False
    
    def handle_key_up(self, key):
        if key in ["LEFT", "RIGHT"]:
            self.velocity_x = 0
            self.is_moving = False
    
    def update(self):
        if not self.is_on_ground:
            self.velocity_y += self.gravity
        
        self.y += self.velocity_y
        self.x += self.velocity_x
        
        if self.x < 0:
            self.x = 0
        elif self.x + self.width > self.game_width:
            self.x = self.game_width - self.width
        
        if self.y + self.height >= self.game_height - 50:
            self.y = self.game_height - 50 - self.height
            self.velocity_y = 0
            self.is_on_ground = True
            self.is_jumping = False
        else:
            self.is_on_ground = False
        
        self.rect.x = self.x
        self.rect.y = self.y
        
        self.update_animation()
        
        if self.invincible_counter > 0:
            self.invincible_counter -= 1
    
    def update_animation(self):
        self.animation_counter += 1
        
        if self.animation_counter >= self.animation_speed:
            self.animation_counter = 0
            
            if self.is_moving:
                self.animation_frame = (self.animation_frame + 1) % self.walk_frames
            else:
                self.animation_frame = (self.animation_frame + 1) % self.idle_frames
    
    def draw(self):
        if self.is_moving:
            leg_offset = (self.animation_frame % 2) * 5
            screen.draw.filled_rect(
                Rect(self.x + 10, self.y + 5, 20, 25),
                "blue"
            )
            screen.draw.filled_circle(
                (self.x + 20, self.y + 2),
                6,
                "yellow"
            )
            screen.draw.line(
                (self.x + 15, self.y + 30),
                (self.x + 15 - leg_offset, self.y + 45),
                "blue"
            )
            screen.draw.line(
                (self.x + 25, self.y + 30),
                (self.x + 25 + leg_offset, self.y + 45),
                "blue"
            )
        else:
            bob = 2 if (self.animation_frame % 2) == 0 else 0
            screen.draw.filled_rect(
                Rect(self.x + 10, self.y + 5 - bob, 20, 25),
                "blue"
            )
            screen.draw.filled_circle(
                (self.x + 20, self.y + 2 - bob),
                6,
                "yellow"
            )
            eye_offset = 2 if (self.animation_frame % 2) == 0 else -2
            screen.draw.filled_circle(
                (self.x + 17 + eye_offset, self.y - bob),
                1,
                "black"
            )
            screen.draw.filled_circle(
                (self.x + 23 + eye_offset, self.y - bob),
                1,
                "black"
            )
            screen.draw.line(
                (self.x + 15, self.y + 30 - bob),
                (self.x + 15, self.y + 45 - bob),
                "blue"
            )
            screen.draw.line(
                (self.x + 25, self.y + 30 - bob),
                (self.x + 25, self.y + 45 - bob),
                "blue"
            )
        
        if self.invincible_counter > 0 and (self.invincible_counter // 5) % 2 == 0:
            return
    
    def take_damage(self, damage):
        if self.invincible_counter <= 0:
            self.health -= damage
            self.invincible_counter = self.invincible_time
    
    def heal(self, amount):
        self.health = min(self.health + amount, 100)
