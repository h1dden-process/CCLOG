import datetime
from last import last, is_progression
from add import add
from constants import headers, moves


def test_handstand_step_1_3_timed_holds():

    result = is_progression("handstand", "1", "120")
    
    expected_output = (True, "(1x120s)")

    assert result == expected_output

def test_handstand_beyond_step_3_no_seconds():
    
    result = is_progression("handstand", "4", "20 20")

    expected_output = (True, "(2x20)")

    assert result == expected_output 

def test_unknown_move():

    result = is_progression("burpees", "6", "10 10")

    expected_output = (False, None)
    
    assert result == expected_output 

def test_more_reps_still_moves_up():

    result = is_progression("pullups", "6", "12 11")
    
    expected_output = (True, "(2x10)")

    assert result == expected_output

def test_extra_set_still_moves_up():

    result = is_progression("pullups", "6", "10 10 10")

    expected_output = (True, "(2x10)")
    
    assert result == expected_output



def test_too_few_sets_doesnt_meet_standard():

    result = is_progression("pullups", "6", "10")

    expected_output = (False, None)

    assert result == expected_output 

def test_at_standard_moves_up():

    result = is_progression("pullups", "6", "10 10")

    expected_output = (True, "(2x10)")

    assert result == expected_output 


def test_progression_standard_not_met_one_rep_under(): 

    result = is_progression("pullups", "6", "10 9")
    
    expected_output = (False, None)
    
    assert result == expected_output

def test_no_sessions(tmp_path):

    filename = tmp_path / 'empty_session.csv'

    with open(filename, 'w') as f:
        
        result = last(filename, headers)

        assert result == "no sessions logged yet"

def test_no_sessions_file(tmp_path):

    filename = tmp_path / 'dummy.csv'
    result = last(filename, headers)

    assert result == "file not found"

def test_fewer_than_four_arguments(tmp_path):

    filename = tmp_path / 'dummy.csv'

    mock_list = ["pullups"]
    
    result = add(filename, mock_list)

    assert result == "usage: python3 cclog.py <add/last> <move> <step X (1 <= X <= 10)> <reps>"

def test_invalid_move(tmp_path):

    filename = tmp_path / 'dummy.csv'

    mock_list = ["pulups", "step", "1", "10"]

    result = add(filename, mock_list)

    assert result == f'move must be one of the following: {" / ".join(moves)}'

def test_successful_add(tmp_path):
    
    filename = tmp_path / "dummy.csv"

    mock_list = ["pullups", "step", "1", "10"]

    add(filename, mock_list) 
        
    date_t = datetime.date.today()


    with open(filename, "r") as f:

        content = f.read()

        assert content.strip() == f'{date_t},pullups,1,10' 


def test_invalid_step(tmp_path):

    filename = tmp_path / "dummy.csv"

    mock_list = ["pullups", "step", "a", "10"]

    result = add(filename, mock_list)

    assert result == "step must be a number" 

def test_invalid_reps(tmp_path):

    filename = tmp_path / "dummy.csv" 
    
    mock_list = ["pullups", "step", "1", "a"]

    result = add(filename, mock_list)

    assert result == "reps must be numbers"


def test_step_missing(tmp_path):

    filename = tmp_path / "dummy.csv" 

    mock_list = ["pullups", "1", "10", "10"]

    result = add(filename, mock_list) 

    assert result == "step missing"

def test_step_out_of_range(tmp_path):

    filename = tmp_path / "dummy.csv" 

    mock_list = ["pullups", "step", "100", "10", "10"]

    result = add(filename, mock_list)

    assert result == "step must be between 1 and 10"
