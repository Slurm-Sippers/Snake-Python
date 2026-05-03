# Snake (Python + PyGame)

A simple Snake clone built using PyGame.

## Setup

### macOS

#### 1. Install Homebrew (if not already installed)

You’ll need Homebrew to install dependencies.

#### 2. Install required system packages

```zsh
brew install sdl2 sdl2_image sdl2_mixer sdl2_ttf
```

#### 3. Create a virtual environment

```zsh
python3 -m venv env
```

#### 4. Activate the virtual environment

```zsh
source env/bin/activate
```

#### 5. Install Python dependencies

```zsh
pip install -r requirements.txt
```

#### 6. Run the game

```zsh
python3 game/main.py
```

## Notes

* Make sure you're inside the `Snake-Python` directory before running commands.
* If you run into issues with PyGame, double-check that all SDL packages installed correctly.