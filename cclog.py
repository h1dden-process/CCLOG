def main ():

    import sys
    import csv
    import datetime


    try:
        command = sys.argv[1]
        if command not in ["last", "add"]:
            sys.exit(f"unknown command: {sys.argv[1]}")

    except IndexError: 
        sys.exit("usage: python3 cclog.py <add/last> <exercise> <step X (1 <= X <= 10)> <reps>") 
 
    headers = ["date", "move", "step", "reps"]

    if command == "last":
        try: 
            with open("sessions.csv", "r") as f: 

                reader = csv.DictReader(f, fieldnames=headers)
                recent_sessions = {}

                for row in reader: 
                    recent_sessions[row["move"]] = row

                for move in recent_sessions: 
                    print(move, f'step {recent_sessions[move]["step"]}:', recent_sessions[move]["reps"].replace(" ", " / "))

                sys.exit(0)
        except FileNotFoundError: 
            sys.exit("no sessions yet")
            
    if len(sys.argv) <= 5:
        sys.exit("usage: python3 cclog.py <add/last> <exercise> <step X (1 <= X <= 10)> <reps>")

    exercise = sys.argv[2]
    
    if sys.argv[3] != "step":
        sys.exit("step missing")
    
    step = sys.argv[4]
    
    try: 
        if not (1 <= int(step)  <= 10):
            sys.exit("step must be between 1 and 10") 
        
    except ValueError:
        sys.exit("step must be a number")

    reps_text = sys.argv[5:]


    try: 
        reps_numbers = [int(x) for x in reps_text]
    except ValueError: 
        sys.exit("reps must be numbers")


    with open("sessions.csv", "a") as f:

        writer = csv.DictWriter(f, fieldnames = headers)
        writer.writerow({"date": datetime.date.today(), "move": exercise, "reps": " ".join(reps_text), "step": step})

    print(f'Saved: {exercise} step {step}, {" / ".join(reps_text)}')




main()


