# CCLOG 

## Description
A workout tracker for the Convict Conditioning Programme by Wade.

## About
This workout tracker allows the user to log their workout sessions for each step and move of the programme as well as see when they are due to progress onto a move's next step according to Wade's progression standards. 


## Usage

Add a new workout session:
```bash
python3 cclog.py add <move> step <X> <reps>
```

Where `<move>` is one of the following: `pushups, pullups, legraises, bridges, handstand, squats`.

And `1 <= X <=10`.

`<reps>` is one number per set e.g. `25 25 25` represents three sets of 25 reps. 

Note: for the move `handstand` the `<reps>` are typed in seconds rather than individual reps for each set for only steps (1-3). From step 4 it's reps like the other moves. 

Print recent workouts: 
```bash
python3 cclog.py last
```

Example: 
```bash 
python3 cclog.py add bridges step 1 25 25 25
```

then running 

```bash 
python3 cclog.py add pullups step 6 10 10
```

would add the bridges move as a session completed at the first step with 3 sets of 25 reps and add the pullups move at the 6th step with 2 sets of 10 reps. Each session is saved as a single line in a csv file named `sessions.csv`. 

`sessions.csv` would now look like: 
```
2026-10-31,bridges,1,25 25 25
2026-10-31,pullups,6,10 10
``` 

```bash 
python3 cclog.py last
``` 
would use the CSV file to print the latest session for each move as well as if they are due to move up a step according to Wade's progression standard. In this case if the user ran that command, they would see: 
```
-----
bridges step 1: 25 / 25 / 25
-----
pullups step 6: 10 / 10
(2x10) met, move to step 7
```

Runs on Python 3.
