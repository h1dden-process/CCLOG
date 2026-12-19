from constants import ladder, moves
from last import is_progression

from hypothesis import given, assume, strategies as st

# for any move, any step and any reps below that step's standard, is_progression never says to move up


@given(st.sampled_from(moves), st.integers(min_value=1, max_value=10).map(str))
def test_fewer_sets_than_standard_always_never_moves_up(move, step):
    
        
    progression_reps = ladder[move][step].split(" ")
    
    assume(len(progression_reps) >= 2)

    fewer_reps = " ".join(progression_reps[:-1])

    assert is_progression(move, step, fewer_reps) == (False, None)


@given(st.sampled_from(moves), st.integers(min_value=1, max_value=10).map(str), st.data())
def test_short_reps(move, step, data):

    progression_reps = ladder[move][step].split(" ")

    max_rep = int(progression_reps[0]) - 1

    failing_rep = data.draw(st.integers(min_value=1, max_value=max_rep))

    progression_reps[-1] = str(failing_rep)

    reps_list = " ".join(progression_reps)

    assert is_progression(move, step, reps_list) == (False, None)



