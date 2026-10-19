import sys

length = len(sys.argv) 

try:
    command = sys.argv[1]
    if command not in ["last", "add"]:
        sys.exit(f"unknown command: {sys.argv[1]}")

except IndexError: 
    sys.exit("usage: python3 cclog.py <add/last> <exercise> <reps>") 

if command == "add" and (length == 2 or length == 3):
    sys.exit("usage: python3 cclog.py <add/last> <exercise> <reps>")


exercise = sys.argv[2]

reps = sys.argv[3:]

try: 
    a = [int(x) for x in reps]
except ValueError: 
    sys.exit("reps must be numbers") 

if command == "add": 
    print(f'Saved: {exercise} {" / ".join(reps)}')






