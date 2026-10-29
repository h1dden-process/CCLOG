# CCLOG 

## Description
A workout tracker for the Convict Conditioning Programme by Wade.

## About
This workout tracker allows the user to log their workout sessions for each step and move of the programme as well as see when they are due to progress onto a move's next step according to Wade's progression standards. 


## Usage

Add a new workout session:
```python3 cclog.py add <move> step <X> <reps>```

Where `<move>` is one of the following: `pushups, pullups, legraises, bridges, handstand, squats`.

And `1 <= X <=10`.

Note: for the move `handstand` the `<reps>` are typed in seconds rather than individual reps for each set.

Print recent workouts: 
```python3 cclog.py last```

Example: 
```python3 cclog.py add bridges step 1 25 25 25``` would add the bridges move as a session completed at the first step with 3 sets of 25 reps. This would be saved as a single line in a csv file named ```sessions.csv```. 

```session.csv``` would now look like: 
```2026-10-27,bridges,1,25 25 25``` on a single line.

```python3 cclog last``` would use the CSV file to print the latest session for each move as well as if they are due to move up a step according to Wade's progression standard. In this case if the user ran that command, they would see: 
```bridges step 1: 25 / 25 / 25```.

Runs on Python 3. CCLOG should be run from the cclog folder, as sessions.csv is read and written in whatever folder you're in. 
