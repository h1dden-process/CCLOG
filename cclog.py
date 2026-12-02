import sys
import csv
import datetime
import pathlib
from constants import headers, moves
from last import last
from add import add




def main():

    filepath = f"{pathlib.Path(__file__).parent}/sessions.csv"

    try:
        command = sys.argv[1]
        command_arguments = sys.argv[2:]
        if command not in ["last", "add"]:
            sys.exit(f"unknown command: {sys.argv[1]}")

    except IndexError: 
        sys.exit("usage: python3 cclog.py <add/last> <move> <step X (1 <= X <= 10)> <reps>") 
 

    if command == "last":
        last(filepath, headers)
        return
    else: 
        result = add(filepath, command_arguments)
        print(result)

    
   



main()


