import os
import msvcrt
from colorama import Fore, Back, Style, init

init(autoreset=True)

def draw_main_hub(selection):
    os.system('cls' if os.name == 'nt' else 'clear')
    options = [["CAST", "ITEM"], ["VIEW", "EXIT"]]
    
    print(f"{Fore.MAGENTA}=== MAGE OVERWORLD ==={Style.RESET_ALL}\n")

    for y in range(2):
        row_parts = []
        for x in range(2):
            label = options[y][x]
            if selection == [x, y]:
                formatted_opt = f"{Back.WHITE}{Fore.BLACK}[{label.center(10)}]{Style.RESET_ALL}"
            else:
                formatted_opt = f" {label.center(10)} "
            
            row_parts.append(formatted_opt)
        
        print("    ".join(row_parts) + "\n")
    
    print("-" * 40)
    print("Use WASD to move, SPACE to select.")

def main_loop():
    pos = [0, 0]
    while True:
        draw_main_hub(pos)
        key = msvcrt.getch().lower()

        if key == b'w': pos[1] = 0
        elif key == b's': pos[1] = 1
        elif key == b'a': pos[0] = 0
        elif key == b'd': pos[0] = 1
        elif key == b' ':
            if pos == [0, 0]:
                import practice_hall 
                practice_hall.spells_db() #I should be importing from spells.json here
            elif pos == [1, 1]:
                break
        elif key == b'q':
            break

if __name__ == "__main__":
    main_loop()