import sys
import csv
import datetime
import pathlib
from constants import headers, moves
from last import last




def main():

    filepath = f"{pathlib.Path(__file__).parent}/sessions.csv"

    try:
        command = sys.argv[1]
        if command not in ["last", "add"]:
            sys.exit(f"unknown command: {sys.argv[1]}")

    except IndexError: 
        sys.exit("usage: python3 cclog.py <add/last> <move> <step X (1 <= X <= 10)> <reps>") 
 

    if command == "last":
        last(filepath, headers)
        return
           
    if len(sys.argv) <= 5:
        sys.exit("usage: python3 cclog.py <add/last> <move> <step X (1 <= X <= 10)> <reps>")

    move = sys.argv[2].replace("-", "").replace("_", "").lower()

    if move not in moves: 
        sys.exit(f'move must be one of the following: {" / ".join(moves)}')


    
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


    with open(filepath, "a") as f:

        writer = csv.DictWriter(f, fieldnames = headers)
        writer.writerow({"date": datetime.date.today(), "move": move, "reps": " ".join(reps_text), "step": step})

    print(f'Saved: {move} step {step}, {" / ".join(reps_text)}')



main()


