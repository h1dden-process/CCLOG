import csv
import sys
from constants import ladder

def is_progression(move, step, reps):
    
    
    if move not in ladder: 
        return (False, None)
    
    reps = [int(x) for x in reps.split(" ")]
    ladder_standard = [int(x) for x in ladder[move][step].split(" ")]
        
    for x in reps:
        if x < ladder_standard[0]: 
            return (False, None)

    if len(reps) >= len(ladder_standard):

        if move == "handstand" and (1 <= int(step) <= 3):

            return (True, f"({len(ladder_standard)}x{ladder_standard[0]}s)")
        else:
            
            return (True, f"({len(ladder_standard)}x{ladder_standard[0]})")

    return (False, None)

def last(filepath, headers):
    try: 
        with open(filepath, "r") as f: 

            reader = csv.DictReader(f, fieldnames=headers)
            recent_sessions = {}

            for row in reader: 
                recent_sessions[row["move"]] = row

            if len(recent_sessions) == 0: 
                
                return "no sessions logged yet"
            
            else:

                output = []

                for move in recent_sessions: 
                    output.append("-----")
                    step = recent_sessions[move]["step"]
                    reps = recent_sessions[move]["reps"]
                    output.append(f'{move} step {step}: {reps.replace(" ", " / ")}')
                    prog, val = is_progression(move, step, reps)
                    if not prog:
                        continue

                    if step == "10":
                        output.append("elite")
                        continue

                    output.append(f'{val} met, move to step {int(step) + 1}')
                        
                return "\n".join(output)

    except FileNotFoundError: 
        return "file not found"
