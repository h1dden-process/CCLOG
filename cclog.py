import sys

length = len(sys.argv) 

try:
    command = sys.argv[1]
    if command not in ["last", "add"]:
        sys.exit(f"unknown command: {sys.argv[1]}")

except IndexError: 
    sys.exit("usage: python3 cclog.py <add/last> <exercise> <reps>") 

if command == "last":
    sys.exit(0)


if len(sys.argv) <= 3:
    sys.exit("usage: python3 cclog.py <add/last> <exercise> <reps>")


exercise = sys.argv[2]

reps_text = sys.argv[3:]

try: 
    reps_numbers = [int(x) for x in reps_text]
except ValueError: 
    sys.exit("reps must be numbers") 

if command == "add": 
    print(f'Saved: {exercise} {" / ".join(reps_text)}')






