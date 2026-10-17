import sys

if len(sys.argv) <= 1:
    sys.exit("Usage: python3 cclog.py <add> <exercise> <reps>")


command = sys.argv[1]
if command not in ["add", "last"]:
    sys.exit(f"Unknown command: {command}")


try: 
    exercise = sys.argv[2]
except IndexError:
    print("Usage: python3 cclog.py <add> <exercise> <reps>")
else: 
    
    try: 
        rest = sys.argv[3:]
    except IndexError: 
        print("Usage: python3 cclog.py <add> <exercise> <reps>")
    else:
        
        try: 
            reps = [int(x) for x in sys.argv[3:]]
        except ValueError: 
            print("Reps must be numbers")
        else:

            match command: 

                case "add":
                    print(f'Saved: {exercise} {" / ".join(sys.argv[3:])}')
