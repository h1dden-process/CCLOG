import sys
import csv
import datetime


try:
    command = sys.argv[1]
    if command not in ["last", "add"]:
        sys.exit(f"unknown command: {sys.argv[1]}")

except IndexError: 
    sys.exit("usage: python3 cclog.py <add/last> <exercise> <reps>") 
 
headers = ["date", "move", "reps"]

if command == "last":
    try: 
        with open("sessions.csv", "r") as f: 

            reader = csv.DictReader(f, fieldnames=headers)
            recent_sessions = {}

            for row in reader: 
                recent_sessions[row["move"]] = row

            for move in recent_sessions: 
                print(move, recent_sessions[move]["reps"].replace(" ", " / "))

            sys.exit(0)
    except FileNotFoundError: 
        sys.exit("no sessions yet")
            
if len(sys.argv) <= 3:
    sys.exit("usage: python3 cclog.py <add/last> <exercise> <reps>")


exercise = sys.argv[2]
reps_text = sys.argv[3:]


try: 
    reps_numbers = [int(x) for x in reps_text]
except ValueError: 
    sys.exit("reps must be numbers")


with open("sessions.csv", "a") as f:

    writer = csv.DictWriter(f, fieldnames = headers)
    writer.writerow({"date": datetime.date.today(), "move": exercise, "reps": " ".join(reps_text)})

print(f'Saved: {exercise} {" / ".join(reps_text)}')






