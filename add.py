import sys
import csv
import datetime
from constants import headers, moves

def add(filepath, command_arguments):        
    if len(command_arguments) <= 3:
        print("usage: python3 cclog.py <add/last> <move> <step X (1 <= X <= 10)> <reps>")
        return

    move = command_arguments[0].replace("-", "").replace("_", "").lower()

    if move not in moves: 
        print(f"move must be one of the following: {" / ".join(moves)}")
        return


    
    if command_arguments[1] != "step":
        print("step missing")
        return
    
    step = command_arguments[2]
    
    try: 
        if not (1 <= int(step) <= 10):
            print("step must be between 1 and 10")
            return
        step = str(int(step))
        
    except ValueError:
        sys.exit("step must be a number")

    reps_text = command_arguments[3:]


    if not all(x.isdigit() for x in reps_text):
        print("reps must be numbers")
        return


    with open(filepath, "a") as f:

        writer = csv.DictWriter(f, fieldnames = headers)
        writer.writerow({"date": datetime.date.today(), "move": move, "reps": " ".join(reps_text), "step": step})

    return f'Saved: {move} step {step}, {" / ".join(reps_text)}'