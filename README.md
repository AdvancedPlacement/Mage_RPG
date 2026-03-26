# Mage RPG #

A browser-based RPG built with a Python/Flask backend and vanilla JavaScript frontend.

## Overview ##

Mage RPG is a web application where players explore rooms and cast spells in a text-driven fantasy setting. Game data including rooms and spells are defined in JSON, making the world easy to extend without touching core logic.

## Features

- Room-based exploration with interconnected locations
- Spell system with data-driven spell definitions
- Flask backend serving game state and handling logic
- Browser-based UI with JavaScript, HTML, and CSS

## Tech Stack

- **Backend:** Python, Flask
- **Frontend:** JavaScript, HTML, CSS
- **Data:** JSON (rooms, spells) (rooms WIP)

## Run It
```
pip install flask
python app.py
```
Then open your browser to `http://localhost:5000`

## Project Structure
```
app.py          # Flask application and game logic
rooms.json      # Room definitions and connections
spells.json     # Spell data
templates/      # HTML templates
static/         # CSS and JavaScript
```
