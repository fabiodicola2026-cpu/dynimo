#!/usr/bin/env python3
"""
Auto Dino Game - A console-based automated Chrome Dino game clone.
The dino automatically jumps over cacti. Watch it play forever!
"""

import os
import time
import random
import sys

# Game settings
WIDTH = 70
HEIGHT = 8  # lines for the play area
DINO_X = 8  # fixed x position for dino
GRAVITY = 1.5
JUMP_VEL = 12
OBSTACLE_SPEED = 1.5  # initial, increases
MIN_OBSTACLE_DIST = 15
MAX_OBSTACLE_DIST = 35

# Unicode chars
DINO_RUN1 = "🦕"
DINO_RUN2 = "🦖"
DINO_JUMP = "🦕"
CACTUS = "🌵"
BIRD = "🦅"
GROUND = "═"
SKY = " "

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_dino_art(y_pos, frame):
    """Return dino art based on jump height and run frame"""
    if y_pos > 0:
        return DINO_JUMP
    else:
        return DINO_RUN1 if frame % 2 == 0 else DINO_RUN2

def main():
    print("🦕 AUTO DINO GAME - Watch the dino play automatically! 🦕")
    print("Press Ctrl+C to quit.\n")
    time.sleep(2)
    
    # Game state
    dino_y = 0.0
    dino_vel = 0.0
    is_jumping = False
    score = 0
    frame = 0
    speed = OBSTACLE_SPEED
    obstacles = []  # list of (x_pos, type)  type: 'cactus' or 'bird'
    next_obstacle = random.randint(MIN_OBSTACLE_DIST, MAX_OBSTACLE_DIST)
    game_over = False
    high_score = 0
    
    try:
        while not game_over:
            frame += 1
            score += 1
            
            # Increase difficulty
            if score % 200 == 0:
                speed = min(speed + 0.3, 4.0)
            
            # Update dino physics
            if is_jumping:
                dino_y += dino_vel
                dino_vel -= GRAVITY
                if dino_y <= 0:
                    dino_y = 0
                    dino_vel = 0
                    is_jumping = False
            
            # Auto jump logic: check if obstacle is approaching and dino on ground
            for obs_x, obs_type in obstacles:
                dist = obs_x - DINO_X
                if 3 < dist < 12 and dino_y == 0:  # obstacle in jump range
                    # Jump!
                    dino_vel = JUMP_VEL
                    is_jumping = True
                    break  # only one jump decision per frame
            
            # Move obstacles
            new_obstacles = []
            for obs_x, obs_type in obstacles:
                new_x = obs_x - speed
                if new_x > 0:
                    new_obstacles.append((new_x, obs_type))
                else:
                    # Passed obstacle, bonus points
                    score += 5
            obstacles = new_obstacles
            
            # Spawn new obstacle
            next_obstacle -= speed
            if next_obstacle <= 0:
                obs_type = random.choice(['cactus', 'cactus', 'bird'])  # more cacti
                obstacles.append((WIDTH - 5, obs_type))
                next_obstacle = random.randint(MIN_OBSTACLE_DIST, MAX_OBSTACLE_DIST)
            
            # Collision detection
            for obs_x, obs_type in obstacles:
                if abs(obs_x - DINO_X) < 3:  # close horizontally
                    if obs_type == 'cactus':
                        if dino_y < 2:  # not high enough
                            game_over = True
                            break
                    elif obs_type == 'bird':
                        if 1 < dino_y < 4:  # bird height
                            game_over = True
                            break
            
            # Render
            clear_screen()
            print("╔" + "═" * (WIDTH - 2) + "╗")
            print("║" + f" AUTO DINO  |  Score: {score:5d}  |  High: {high_score:5d}  |  Speed: {speed:.1f}x ".center(WIDTH - 2) + "║")
            print("╠" + "═" * (WIDTH - 2) + "╣")
            
            # Draw game area (HEIGHT lines)
            for row in range(HEIGHT):
                line = [" "] * (WIDTH - 2)
                
                # Ground line
                if row == HEIGHT - 1:
                    for i in range(WIDTH - 2):
                        line[i] = GROUND
                
                # Draw obstacles
                for obs_x, obs_type in obstacles:
                    obs_col = int(obs_x)
                    if 0 <= obs_col < WIDTH - 2:
                        if obs_type == 'cactus':
                            if row == HEIGHT - 2:
                                line[obs_col] = CACTUS
                            elif row == HEIGHT - 3 and random.random() > 0.5:
                                line[obs_col] = "🌵"  # double height sometimes
                        elif obs_type == 'bird':
                            if row == HEIGHT - 4:  # flying height
                                line[obs_col] = BIRD
                
                # Draw dino
                dino_col = DINO_X
                dino_row = HEIGHT - 2 - int(dino_y / 2)  # scale y to rows
                if 0 <= dino_row < HEIGHT - 1 and 0 <= dino_col < WIDTH - 2:
                    dino_char = get_dino_art(dino_y, frame)
                    line[dino_col] = dino_char
                
                print("║" + "".join(line) + "║")
            
            print("╚" + "═" * (WIDTH - 2) + "╝")
            print("\n🦕 The dino is playing automatically - jumping over obstacles!")
            print("   (Jumps when obstacles are 3-12 units away)")
            
            # Update high score
            if score > high_score:
                high_score = score
            
            # Frame rate ~15-20 fps
            time.sleep(0.06)
            
            if game_over:
                break
                
    except KeyboardInterrupt:
        print("\n\nGame stopped by user.")
    
    print("\n" + "=" * 50)
    print(f"  GAME OVER! Final Score: {score}")
    print(f"  High Score: {high_score}")
    print("=" * 50)
    print("\nThanks for watching the auto-dino play! 🦕")

if __name__ == "__main__":
    main()
