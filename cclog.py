import sys
import csv
import datetime
import pathlib


exercises = ["pullups", "legraises", "bridges", "squats", "handstand", "pushups"]

def main ():


    filepath = __file__
    folder = pathlib.Path(filepath).parent

    print(folder)
    try:
        command = sys.argv[1]
        if command not in ["last", "add"]:
            sys.exit(f"unknown command: {sys.argv[1]}")

    except IndexError: 
        sys.exit("usage: python3 cclog.py <add/last> <exercise> <step X (1 <= X <= 10)> <reps>") 
 
    headers = ["date", "move", "step", "reps"]

    if command == "last":
        try: 
            with open(f"{folder}/sessions.csv", "r") as f: 

                reader = csv.DictReader(f, fieldnames=headers)
                recent_sessions = {}

                for row in reader: 
                    recent_sessions[row["move"]] = row

                for move in recent_sessions: 
                    print("-----")
                    step = recent_sessions[move]["step"]
                    reps = recent_sessions[move]["reps"]
                    print(move, f'step {step}:', reps.replace(" ", " / "))
                    prog, val = is_progression(move, step, reps)
                    if not prog:
                        continue

                    if step == "10":
                        print("elite")
                        continue

                    print(f'{val} met, move to step {int(step) + 1}')
                        

                sys.exit(0)
        except FileNotFoundError: 
            sys.exit("no sessions yet")
            
    if len(sys.argv) <= 5:
        sys.exit("usage: python3 cclog.py <add/last> <exercise> <step X (1 <= X <= 10)> <reps>")

    exercise = sys.argv[2].replace("-", "").replace("_", "").lower()

    if exercise not in exercises: 
        sys.exit("exercise must be one of - 'handstand', 'pushups', 'pullups', 'bridges', 'legraises', 'squats'")


    
    if sys.argv[3] != "step":
        sys.exit("step missing")
    
    step = sys.argv[4]
    
    try: 
        if not (1 <= int(step) <= 10):
            sys.exit("step must be between 1 and 10")

        step = str(int(step))
        
    except ValueError:
        sys.exit("step must be a number")

    reps_text = sys.argv[5:]


    try: 
        reps_numbers = [int(x) for x in reps_text]
    except ValueError: 
        sys.exit("reps must be numbers")


    with open(f"{folder}/sessions.csv", "a") as f:

        writer = csv.DictWriter(f, fieldnames = headers)
        writer.writerow({"date": datetime.date.today(), "move": exercise, "reps": " ".join(reps_text), "step": step})

    print(f'Saved: {exercise} step {step}, {" / ".join(reps_text)}')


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

main()


