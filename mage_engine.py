import time
import sys
import msvcrt
from colorama import Fore, Style, init

init(autoreset=True)

def run_rhythm_engine(spell_data):
    beats = spell_data["beats"]
    window = spell_data["window"]
    base_dmg = spell_data["base_damage"]
    
    duration = beats[-1] + 0.5
    start_time = time.time()
    hits = 0
    total_beats = len(beats)
    
    consumed_beats = [False] * total_beats #can't hit the same beat twice

    print(f"\n--- Casting {spell_data['name'].upper()} ---")
    
    while True:
        elapsed = time.time() - start_time
        if elapsed > duration:
            break

        bar_width = 40
        progress = int((elapsed / duration) * bar_width)
        bar = ["-"] * bar_width
        
        for i, b in enumerate(beats):
            target_pos = int((b / duration) * bar_width)
            if 0 <= target_pos < bar_width:
                color = Fore.GREEN if not consumed_beats[i] else Style.DIM + Fore.WHITE
                bar[target_pos] = f"{color}|{Style.RESET_ALL}"

        if progress < bar_width:
            bar[progress] = f"{Fore.YELLOW}O{Style.RESET_ALL}"
            
        sys.stdout.write(f"\r[{''.join(bar)}] Time: {elapsed:.2f}s ")
        sys.stdout.flush()

        if msvcrt.kbhit():
            key = msvcrt.getch()
            if key == b' ':  #spacebar
                for i, b in enumerate(beats):
                    if not consumed_beats[i] and abs(elapsed - b) <= window:
                        hits += 1
                        consumed_beats[i] = True
                        sys.stdout.write(f"{Fore.CYAN} PERFECT!{Style.RESET_ALL}")
                        break
        time.sleep(0.02)

    multiplier = 1.0 + (hits * 0.11)
    final_dmg = base_dmg * multiplier
    
    print(f"\n\nResults: {hits}/{total_beats} hits!")
    print(f"Multiplier: {multiplier:.2f}x | Total Damage: {final_dmg:.2f}")
    return final_dmg