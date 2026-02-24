import json
from old_files.mage_engine import run_rhythm_engine
#example spells 
spells_db = {
    "magic_missile": {
        "name": "Magic Missile",
        "base_damage": 20,
        "beats": [0.5, 1.0],
        "window": 0.15
    },
    "arcane_barrage": {
        "name": "Arcane Barrage",
        "base_damage": 40,
        "beats": [0.8, 1.2, 1.6, 2.0],
        "window": 0.12
    }
}

def practice_mode():
    print("Welcome to the Mage's Practice Hall.")
    print("1. Magic Missile (Easy)")
    print("2. Arcane Barrage (Hard)")
    
    choice = input("Select a spell to practice: ")
    
    if choice == "1":
        run_rhythm_engine(spells_db["magic_missile"])
    elif choice == "2":
        run_rhythm_engine(spells_db["arcane_barrage"])
    else:
        print("Invalid choice, Mage.")

if __name__ == "__main__":
    practice_mode()