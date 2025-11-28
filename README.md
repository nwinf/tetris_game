# Tetris Game - Modern Design

A modern, user-friendly Tetris game built with Python and Pygame, featuring clean design principles and intuitive controls.

## 🎮 Features

- **Modern UI Design**: Clean, dark theme with high contrast for optimal visibility
- **Intuitive Controls**: Standard Tetris controls that feel natural
- **Real-time Scoring**: Dynamic scoring system with level progression
- **Next Piece Preview**: See what's coming next to plan your moves
- **Pause Functionality**: Take a break anytime with the pause feature
- **Responsive Design**: Smooth gameplay with consistent 60 FPS
- **Visual Feedback**: Clear visual indicators for game states

## 🚀 Installation

1. **Clone or download** this repository to your local machine
2. **Install Python** (version 3.7 or higher) if you haven't already
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 How to Play

### Controls
- **← →** Move piece left/right
- **↓** Soft drop (move piece down faster)
- **↑** Rotate piece clockwise
- **Space** Hard drop (instantly drop piece)
- **P** Pause/Unpause game
- **R** Restart game

### Game Rules
- Arrange falling tetromino pieces to create complete horizontal lines
- When a line is complete, it disappears and you earn points
- The game speeds up as you clear more lines and advance levels
- Game ends when pieces reach the top of the playing field

### Scoring System
- **Line Clear**: 100 points × current level
- **Level Progression**: Every 10 lines cleared increases your level
- **Speed Increase**: Higher levels mean faster falling pieces

## 🎨 Design Principles

This Tetris implementation follows modern web design principles:

- **Visual Hierarchy**: Clear distinction between game elements and UI
- **Color Psychology**: Strategic use of colors for different game states
- **Accessibility**: High contrast colors for better visibility
- **Responsive Feedback**: Immediate visual response to user actions
- **Clean Layout**: Uncluttered interface with logical information placement

## 🏃‍♂️ Running the Game

```bash
python tetris.py
```

## 🛠️ Technical Details

- **Framework**: Pygame 2.5.2
- **Language**: Python 3.7+
- **Architecture**: Object-oriented design with clear separation of concerns
- **Performance**: Optimized for 60 FPS gameplay
- **Cross-platform**: Works on Windows, macOS, and Linux

## 🎯 Game Features

### Visual Design
- Dark theme for reduced eye strain
- Colorful tetromino pieces for easy identification
- Smooth animations and transitions
- Clear game state indicators (pause, game over)

### User Experience
- Intuitive control scheme
- Real-time score and level display
- Next piece preview for strategic planning
- Pause functionality for breaks
- Easy restart option

### Game Mechanics
- Standard Tetris rules and piece rotation
- Progressive difficulty scaling
- Line clearing with visual feedback
- Collision detection and boundary checking

## 🐛 Troubleshooting

If you encounter any issues:

1. **Make sure Python is installed** and in your system PATH
2. **Verify Pygame installation**: `python -c "import pygame; print(pygame.version.ver)"`
3. **Check Python version**: `python --version` (should be 3.7+)
4. **Reinstall dependencies**: `pip install --upgrade -r requirements.txt`

## 📝 License

This project is open source and available under the MIT License.

---

**Enjoy playing Tetris!** 🎮✨ 