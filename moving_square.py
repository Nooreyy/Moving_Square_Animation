import pygame
import sys

# Initialize Pygame
pygame.init()

# Set up the screen (width, height)
screen = pygame.display.set_mode((800, 600))

# Set the title of the window
pygame.display.set_caption("Moving Square Example")

# Define the color (R, G, B)
black = (0, 0, 0)
red = (255, 0, 0)

# Define the square's initial position and size
x, y = 100, 100
width, height = 50, 50
velocity = 5

# Main game loop
while True:
    # Handle events (like quitting)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Get the current key presses
    keys = pygame.key.get_pressed()

    # Move the square based on the key press
    if keys[pygame.K_LEFT]:
        x -= velocity
    if keys[pygame.K_RIGHT]:
        x += velocity
    if keys[pygame.K_UP]:
        y -= velocity
    if keys[pygame.K_DOWN]:
        y += velocity

    # Fill the screen with black color
    screen.fill(black)

    # Draw the square
    pygame.draw.rect(screen, red, (x, y, width, height))

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    pygame.time.Clock().tick(30)
