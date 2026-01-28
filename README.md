# Naruto vs Sasuke - Battle Game

A fun 2D fighting game inspired by the popular anime series *Naruto*, where you control Naruto and battle against Sasuke using keyboard controls.

## 📋 Description

This is a classic side-scrolling fighting game built with **Pygame**. You play as Naruto and must defeat Sasuke in an epic one-on-one battle. The game features real-time collision detection, health systems for both characters, jumping mechanics, and a projectile weapon system (throwing shurikens).

## 🎮 Game Features

- **Two Playable Characters**: Naruto (player-controlled) vs Sasuke (AI opponent)
- **Combat Mechanics**: 
  - Direct melee collision damage
  - Projectile weapon system (shurikens)
  - Health tracking for both characters
  - Hit cooldown system to prevent rapid damage
- **Player Movement**: 
  - Walk left and right
  - Jump mechanics with proper physics
  - Animated character sprites during movement
- **Visual Effects**:
  - Animated character sprites for walking and standing
  - Health bars for both characters
  - Character death animations
  - Game background

## 🕹️ Controls

| Key | Action |
|-----|--------|
| **LEFT ARROW** | Move Naruto left |
| **RIGHT ARROW** | Move Naruto right |
| **UP ARROW** | Jump |
| **SPACEBAR** | Throw shuriken (max 5 active at once) |

## 📦 Requirements

- Python 3.x
- Pygame

## 🚀 Installation

1. Clone or download this repository:
   ```bash
   git clone https://github.com/sandeepsidar1210-rgb/Naruto-Vs-Sasuke.git
   cd Naruto-Vs-Sasuke
   ```

2. Install the required package:
   ```bash
   pip install pygame
   ```

3. Run the game:
   ```bash
   python naruto.py
   ```

## 🎯 Game Mechanics

### Health System
- **Naruto (Player)**: Starts with 200 HP
  - Takes 10 damage when touching Sasuke
  - Damage cooldown: 20 frames
  
- **Sasuke (Enemy)**: Starts with 200 HP
  - Takes 20 damage when hit by a shuriken
  - Damage cooldown: 20 frames

### Winning
- Reduce Sasuke's health to 0 to win the battle
- If Naruto's health reaches 0, Sasuke wins

### Shuriken System
- Press SPACEBAR to throw a shuriken in the direction Naruto is facing
- Maximum of 5 shurikens can be active at once
- Shurikens travel across the screen and disappear when they go off-screen
- Each shuriken that hits Sasuke deals 20 damage

### Enemy AI
- Sasuke walks back and forth across the screen
- Automatically moves toward the right boundary and then reverses direction
- Has health and damage mechanics like the player character

## 📂 Project Structure

```
Naruto-Vs-Sasuke/
├── naruto.py           # Main game file
├── README.md           # This file
└── pics/               # Game assets directory
    ├── NL*.png        # Naruto left-facing sprites
    ├── NR*.png        # Naruto right-facing sprites
    ├── SL*.png        # Sasuke left-facing sprites
    ├── SR*.png        # Sasuke right-facing sprites
    ├── Nd.png         # Naruto death sprite
    ├── Sd.png         # Sasuke death sprite
    ├── Nh.png         # Naruto health icon
    ├── Sh.png         # Sasuke health icon
    ├── bg.webp        # Game background
    ├── shur.png       # Shuriken sprite
    ├── Nstanding.png  # Naruto standing sprite
    └── hit.wav        # Sound file
```

## 🎨 Code Structure

The game is built with three main classes:

1. **`player` class**: Handles Naruto's properties and actions
   - Movement and jumping logic
   - Drawing animated sprites
   - Health management
   - Collision detection

2. **`enemy` class**: Handles Sasuke's properties and actions
   - AI movement (back and forth patrol)
   - Animated sprite rendering
   - Health management
   - Collision detection

3. **`weapons` class**: Handles shuriken projectiles
   - Position and velocity tracking
   - Collision detection
   - Sprite rendering

## 🔧 Game Configuration

Game window size: 945 x 500 pixels  
Frame rate: 50ms delay (approximately 20 FPS)  
Movement speed: 10 units per frame  
Shuriken speed: 8 units per frame (relative to direction)

## 📝 Notes

- The game runs in a while loop until the user closes the window
- Collision detection is checked every frame
- Cooldown timers prevent instant repeated damage
- The game supports up to 5 active shurikens on screen simultaneously

## 🛠️ Future Enhancements

Possible improvements could include:
- Sound effects for hits and attacks
- Multiple levels or difficulty settings
- More characters to choose from
- Special abilities or power-ups
- Score/point system
- Combo system for multiple hits

## 📄 License

This project is open source and available for personal use and modification.

## 👤 Author

Created by [sandeepsidar1210-rgb](https://github.com/sandeepsidar1210-rgb)

---

**Enjoy the game and may the best ninja win!** 🥋
