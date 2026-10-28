# CCLOG (Workout tracker for the Convict Conditioning programme by Paul Wade)

## About
This program aims to serve as a log for the various workouts within the Convict Conditioning programme by Wade. A user enters their workout for the day, for e.g.: a user has done 2 sets of 10 reps for pull ups and they are on step 6, they would log this workout and in this particular case when the user runs a subsequent command to print their most recent sessions they would see for this particular move they are prompted to move up to the next step because they've met Paul's progression standard (which for the pullups at step 6 is 2 sets of 10 reps). So yeah as you can tell, not only does the programme help log sessions, but it can also help prompt the user if they are due to move up a step, taking away the strain of looking up the progression table everytime.

## Useage

Add a new workout session:
```python3 cclog.py add <move> <step X (1 <= X <=10)> <reps>```

Print recent workouts: 
```python3 cclog.py last```

Example: 
```python3 cclog add bridges step 1 25 25 25``` would add the bridges move as a session completed at the first step with 3 sets of 25 reps. This would be saved as a single line in a csv file named ```sessions.txt```. 

```session.txt``` would now look like: 
```2026-10-27,bridges,1,25 25 25``` on a single line.

```python3 cclog last``` would use the CSV file to print all sessions the user has logged as well as if they are due to move up a step according to Wade's progression standard. In this case if the user ran that command, they would see: 
```bridges step 1: 25 / 25 / 25```
