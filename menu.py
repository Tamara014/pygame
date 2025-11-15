from pygame import Rect

class Button:
    
    def __init__(self, x, y, width, height, text, button_id):
        self.rect = Rect(x, y, width, height)
        self.text = text
        self.button_id = button_id
        self.is_hovered = False
        self.color = "gray"
        self.text_color = "white"
    
    def draw(self):
        color = "light gray" if self.is_hovered else self.color
        screen.draw.filled_rect(self.rect, color)
        screen.draw.rect(self.rect, "white", 2)
        
        text_width = len(self.text) * 8
        text_x = self.rect.centerx - text_width // 2
        text_y = self.rect.centery - 10
        screen.draw.text(self.text, (text_x, text_y), 
                        color=self.text_color, fontsize=24)
    
    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)
    
    def update_hover(self, pos):
        self.is_hovered = self.rect.collidepoint(pos)

class Menu:
    
    def __init__(self, game_width, game_height):
        self.game_width = game_width
        self.game_height = game_height
        self.action = None
        
        button_width = 250
        button_height = 60
        button_x = (game_width - button_width) // 2
        
        self.start_button = Button(
            button_x, game_height // 3 - 50,
            button_width, button_height,
            "START GAME", "start"
        )
        
        self.sound_button = Button(
            button_x, game_height // 2 + 20,
            button_width, button_height,
            "SOUND: ON", "sound"
        )
        
        self.exit_button = Button(
            button_x, game_height // 2 + 100,
            button_width, button_height,
            "EXIT", "exit"
        )
        
        self.buttons = [self.start_button, self.sound_button, self.exit_button]
    
    def draw(self):
        screen.fill("navy")
        
        screen.draw.text("PLATFORMER HERO", 
                        (self.game_width // 2 - 220, 50),
                        color="yellow", fontsize=64)
        
        for button in self.buttons:
            button.draw()
    
    def handle_click(self, pos):
        if self.start_button.is_clicked(pos):
            self.action = "start"
        elif self.sound_button.is_clicked(pos):
            self.action = "toggle_sound"
        elif self.exit_button.is_clicked(pos):
            self.action = "exit"
    
    def handle_key(self, key):
        if key == "RETURN":
            self.action = "start"
        elif key == "s":
            self.action = "toggle_sound"
        elif key == "ESCAPE":
            self.action = "exit"
    
    def get_action(self):
        action = self.action
        self.action = None
        return action
    
    def update_sound_button(self, is_enabled):
        self.sound_button.text = "SOUND: ON" if is_enabled else "SOUND: OFF"
