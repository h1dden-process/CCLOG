import csv
import sys

def is_progression(move, step, reps):
    
    
    ladder = {
        
        "pullups": {
            "1": "40 40 40",
            "2": "30 30 30",
            "3": "20 20 20",
            "4": "15 15",
            "5": "10 10", 
            "6": "10 10", 
            "7": "9 9",
            "8": "8 8", 
            "9": "7 7",
            "10": "6 6"
        },

        "legraises": {
            "1": "40 40 40",
            "2": "35 35 35",
            "3": "30 30 30",
            "4": "25 25 25",
            "5": "20 20",
            "6": "15 15",
            "7": "15 15", 
            "8": "15 15",
            "9": "15 15", 
            "10": "30 30"
        },

        "bridges": {
            "1": "50 50 50",
            "2": "40 40 40",
            "3": "30 30 30",
            "4": "25 25", 
            "5": "20 20", 
            "6": "15 15", 
            "7": "10 10", 
            "8": "8 8",
            "9": "6 6", 
            "10": "10 10"
        },

        "squats": {
            "1": "50 50 50",
            "2": "40 40 40",
            "3": "30 30 30", 
            "4": "50 50", 
            "5": "30 30",
            "6": "20 20", 
            "7": "20 20", 
            "8": "20 20",
            "9": "20 20",
            "10": "50 50"
        },

        "handstand": {
            "1": "120",
            "2": "60", 
            "3": "120", 
            "4": "20 20", 
            "5": "15 15", 
            "6": "12 12",
            "7": "10 10",
            "8": "8 8",
            "9": "6 6",
            "10": "5"
        },

        "pushups": {
            "1": "50 50 50",
            "2": "40 40 40", 
            "3": "30 30 30", 
            "4": "25 25", 
            "5": "20 20", 
            "6": "20 20", 
            "7": "20 20", 
            "8": "20 20", 
            "9": "20 20",
            "10": "100"
        }




    }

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
