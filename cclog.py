import sys

if len(sys.argv) <= 2:
    sys.exit("Too few commands")

command = sys.argv[1]

exercise = sys.argv[2]


match command: 

    case "add":
        print(f"Saved: {exercise} {" / ".join(sys.argv[3:])}")
    case _:
        sys.exit(f"unknown command: {command}")
