def main ():

    import sys
    import csv
    import datetime


    try:
        command = sys.argv[1]
        if command not in ["last", "add"]:
            sys.exit(f"unknown command: {sys.argv[1]}")

    except IndexError: 
        sys.exit("usage: python3 cclog.py <add/last> <step X (1 <= X <= 10)> <exercise> <reps>") 
 
    headers = ["date", "move", "step", "reps"]

    if command == "last":
        try: 
            with open("sessions.csv", "r") as f: 

                reader = csv.DictReader(f, fieldnames=headers)
                recent_sessions = {}

                for row in reader: 
                    recent_sessions[row["move"]] = row

                for move in recent_sessions: 
                    print(move, f"{recent_sessions[move]["step"]}:", recent_sessions[move]["reps"].replace(" ", " / "))

                sys.exit(0)
        except FileNotFoundError: 
            sys.exit("no sessions yet")
            
    if len(sys.argv) <= 4:
        sys.exit("usage: python3 cclog.py <add/last> <step X (1 <= X <= 10)> <exercise> <reps>")
    
    if "step" not in sys.argv:
        sys.exit("step is missing")

    exercise = sys.argv[2]
    step = sys.argv[3:5]
    try: 
        if not (1 <= int(step[1]) <= 10):
            sys.exit("step must be between 1 and 10") 
        
    except ValueError:
        sys.exit("step must be a number")

    reps_text = sys.argv[5:]


    try: 
        reps_numbers = [int(x) for x in reps_text]
    except ValueError: 
        sys.exit("reps must be numbers")


    step_text = " ".join(step)


    with open("sessions.csv", "a") as f:

        writer = csv.DictWriter(f, fieldnames = headers)
        writer.writerow({"date": datetime.date.today(), "move": exercise, "reps": " ".join(reps_text), "step": step_text})

    print(f'Saved: {exercise} {step_text}, {" / ".join(reps_text)}')




main()


