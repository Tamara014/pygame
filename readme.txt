PLATFORMER HERO - Game README
=============================

PROJECT DESCRIPTION
-------------------
Platformer Hero is a 2D side-scrolling platformer game where the player must navigate 
through levels filled with enemies and collectibles. The game features sprite animations, 
sound effects, and background music.

REQUIRED LIBRARIES
------------------
The following Python libraries are required to run this game:
1. pgzero (Pygame Zero) - For game rendering and event handling
2. pygame - Required by pgzero (Rect class is used)
3. math - Python standard library (for calculations)
4. random - Python standard library (for random events)

INSTALLATION
------------
To install the required libraries, run the following command in your terminal/command prompt:

    pip install pgzero pygame

RUNNING THE GAME
----------------
To run the game, navigate to the project directory in your terminal and execute:

    python game.py

Or if you have pygame zero installed globally:

    pgzrun game.py

GAME CONTROLS
-------------
Main Menu:
- Click buttons with mouse to navigate
- START GAME: Begin playing
- SOUND: Toggle background music and sound effects on/off
- EXIT: Quit the game

During Gameplay:
- LEFT ARROW: Move left
- RIGHT ARROW: Move right
- SPACE: Jump
- ESC: Return to main menu (when paused)

GAME FEATURES
-------------
✓ Main menu with clickable buttons
✓ Sound toggle for music and effects
✓ Two different enemy types with unique behaviors:
  - Goblin: Small, fast, weak enemies
  - Golem: Large, slow, strong enemies
✓ Sprite animations:
  - Player walking animation (leg movement)
  - Player idle animation (breathing effect)
  - Goblin patrol animation (limb movement)
  - Golem idle animation (breathing and arm swinging)
✓ Background music and sound effects
✓ Multiple platforms and collectible coins
✓ Health system and invincibility frames after taking damage
✓ Score tracking
✓ Level completion and game over states

PROJECT STRUCTURE
-----------------
game.py        - Main game file with state management and main loop
character.py   - Player class with animation and movement
enemy.py       - Enemy classes (Goblin and Golem) with AI
menu.py        - Menu system with clickable buttons
level.py       - Level design and platform management
assets/        - Folder for game assets (sounds and sprites)
  ├─ sprites/  - Sprite image files
  ├─ sounds/   - Sound effect files
  └─ music/    - Background music files

FILE SIZES
----------
game.py        - ~280 lines
character.py   - ~210 lines
enemy.py       - ~170 lines
menu.py        - ~150 lines
level.py       - ~180 lines
Total: ~990 lines of original game code

GAMEPLAY TIPS
-------------
1. Collect coins to increase your score
2. Avoid or jump over enemies to survive
3. Reach the green goal flag at the end of the level to complete it
4. You have 100 health points - avoid taking damage when possible
5. Watch out for the slow but strong Golem!

TROUBLESHOOTING
---------------
If the game doesn't start:
1. Make sure you have Python 3.6+ installed
2. Verify pygame and pgzero are installed: pip list | grep -E "pgzero|pygame"
3. Try running with: python -m pgzero game.py
4. Check that all Python files are in the same directory

If sounds don't play:
1. Verify that the assets/sounds and assets/music directories exist
2. Check that audio files are in the correct format (WAV or OGG recommended)
3. Try toggling sound on/off in the menu

AUTHOR
------
This game was created as a programming project demonstrating:
- Object-Oriented Programming with custom classes
- Sprite animation systems
- Game state management
- Collision detection
- Enemy AI and patrolling behavior
- Sound and music integration

License: Original work - For educational purposes
