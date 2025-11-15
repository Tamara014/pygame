from enemy import Goblin, Golem

class Level:
    
    def __init__(self, game_width, game_height):
        self.game_width = game_width
        self.game_height = game_height
        self.platforms = []
        self.coins = []
        self.enemies = []
        self.goal_rect = None
        self.background_color = "light blue"
    
    def create_level_1(self):
        self.platforms.append({
            'x': 0,
            'y': self.game_height - 50,
            'width': self.game_width,
            'height': 50,
            'color': 'brown'
        })
        
        self.platforms.append({
            'x': 150,
            'y': self.game_height - 150,
            'width': 200,
            'height': 20,
            'color': 'saddle brown'
        })
        
        self.platforms.append({
            'x': 450,
            'y': self.game_height - 200,
            'width': 200,
            'height': 20,
            'color': 'saddle brown'
        })
        
        self.platforms.append({
            'x': 750,
            'y': self.game_height - 150,
            'width': 200,
            'height': 20,
            'color': 'saddle brown'
        })
        
        self.platforms.append({
            'x': 300,
            'y': self.game_height - 300,
            'width': 150,
            'height': 20,
            'color': 'saddle brown'
        })
        
        coin_positions = [
            (200, self.game_height - 180),
            (300, self.game_height - 190),
            (500, self.game_height - 230),
            (600, self.game_height - 240),
            (800, self.game_height - 180),
            (900, self.game_height - 190),
            (350, self.game_height - 330),
            (400, self.game_height - 340),
        ]
        
        for x, y in coin_positions:
            self.coins.append({
                'x': x,
                'y': y,
                'rect': self._create_rect(x, y, 15, 15)
            })
        
        self.enemies.append(Goblin(150, self.game_height - 200, 150, 350))
        self.enemies.append(Golem(450, self.game_height - 250, 300, 600))
        self.enemies.append(Goblin(750, self.game_height - 200, 700, 950))
        
        self.goal_rect = self._create_rect(950, self.game_height - 100, 40, 40)
    
    def _create_rect(self, x, y, width, height):
        from pygame import Rect
        return Rect(x, y, width, height)
    
    def draw(self):
        screen.fill(self.background_color)
        
        for platform in self.platforms:
            screen.draw.filled_rect(
                (platform['x'], platform['y'], 
                 platform['width'], platform['height']),
                platform['color']
            )
            screen.draw.rect(
                (platform['x'], platform['y'],
                 platform['width'], platform['height']),
                "black",
                2
            )
        
        for coin in self.coins:
            screen.draw.filled_circle(
                (coin['x'] + 7, coin['y'] + 7),
                7,
                "gold"
            )
            screen.draw.circle(
                (coin['x'] + 7, coin['y'] + 7),
                7,
                "orange",
                2
            )
        
        if self.goal_rect:
            screen.draw.filled_rect(
                self.goal_rect,
                "lime"
            )
            screen.draw.rect(
                self.goal_rect,
                "dark green",
                3
            )
            screen.draw.text("★", 
                           (self.goal_rect.x + 8, self.goal_rect.y + 8),
                           color="dark green", fontsize=24)
    
    def check_platform_collision(self, player_rect, velocity_y):
        if player_rect.y + player_rect.height >= self.game_height - 50:
            return True
        
        for platform in self.platforms:
            platform_rect = self._create_rect(
                platform['x'], platform['y'],
                platform['width'], platform['height']
            )
            if (velocity_y >= 0 and
                player_rect.colliderect(platform_rect) and
                player_rect.bottom <= platform_rect.top + 10):
                return True
        
        return False
