from last import last
from constants import headers
import csv

def test_no_sessions(capfd):

    filename = 'empty_session.csv'

    with open(filename, 'w') as f:
        
        last(filename, headers)
       
        expected_output, err = capfd.readouterr()

        assert expected_output.strip() == "no sessions logged yet"

def test_no_sessions_file(capfd):

    filename = 'dummy.csv'
    last(filename, headers)

    expected_output, err = capfd.readouterr()

    assert expected_output.strip() == "file not found"
