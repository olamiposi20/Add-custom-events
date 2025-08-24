import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Color Changer")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
COLORS = [
    (255, 0, 0),    # Red
    (0, 255, 0),    # Green
    (0, 0, 255),    # Blue
    (255, 255, 0),  # Yellow
    (255, 0, 255),  # Magenta
    (0, 255, 255),  # Cyan
    (255, 165, 0),  # Orange
    (128, 0, 128)   # Purple
]

# Define custom event
CHANGE_COLOR_EVENT = pygame.USEREVENT + 1

class Sprite(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, color):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.color = color
        self.speed = 5
        
    def update(self, dx=0, dy=0):
        # Move the sprite
        self.rect.x += dx * self.speed
        self.rect.y += dy * self.speed
        
        # Keep sprite on screen
        self.rect.x = max(0, min(self.rect.x, WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, HEIGHT - self.rect.height))
    
    def change_color(self):
        # Select a new color different from the current one
        new_color = random.choice(COLORS)
        while new_color == self.color:
            new_color = random.choice(COLORS)
        self.color = new_color
        self.image.fill(self.color)

def main():
    clock = pygame.time.Clock()
    
    # Create sprites
    sprite1 = Sprite(100, 100, 50, 50, COLORS[0])
    sprite2 = Sprite(300, 300, 50, 50, COLORS[2])
    
    # Create sprite group
    all_sprites = pygame.sprite.Group()
    all_sprites.add(sprite1, sprite2)
    
    # Set a timer to trigger the color change event every 3 seconds
    pygame.time.set_timer(CHANGE_COLOR_EVENT, 3000)
    
    # Font for instructions
    font = pygame.font.SysFont(None, 24)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == CHANGE_COLOR_EVENT:
                # Change colors of both sprites
                sprite1.change_color()
                sprite2.change_color()
        
        # Handle keyboard input for movement
        keys = pygame.key.get_pressed()
        dx1, dy1, dx2, dy2 = 0, 0, 0, 0
        
        # Control sprite1 with arrow keys
        if keys[pygame.K_LEFT]:
            dx1 = -1
        if keys[pygame.K_RIGHT]:
            dx1 = 1
        if keys[pygame.K_UP]:
            dy1 = -1
        if keys[pygame.K_DOWN]:
            dy1 = 1
            
        # Control sprite2 with WASD
        if keys[pygame.K_a]:
            dx2 = -1
        if keys[pygame.K_d]:
            dx2 = 1
        if keys[pygame.K_w]:
            dy2 = -1
        if keys[pygame.K_s]:
            dy2 = 1
        
        # Update sprites
        sprite1.update(dx1, dy1)
        sprite2.update(dx2, dy2)
        
        # Draw everything
        screen.fill(BLACK)
        all_sprites.draw(screen)
        
        # Display instructions
        instructions = [
            "Use ARROW KEYS to move the red sprite",
            "Use WASD to move the blue sprite",
            "Sprites change color automatically every 3 seconds"
        ]
        
        for i, text in enumerate(instructions):
            text_surface = font.render(text, True, WHITE)
            screen.blit(text_surface, (10, 10 + i * 25))
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()