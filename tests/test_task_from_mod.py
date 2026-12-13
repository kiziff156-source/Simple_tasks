import pytest

from src.simple_tasks.tasks_1_10 import isValid, add_one, zero_to_end, words_count, words_count2, exist_double, \
    delete_double, target_nums_index, reverse_word_chars, move_right, arrays_intersection, \
    union_list


@pytest.mark.parametrize("input_brackets, exp_response", [
    ("[]{}()", True),
    ("({[]})", True),
    (")[]{}", False),
    ("([]{}", False)
])
def test_isValid(input_brackets, exp_response):
    assert exp_response == isValid(input_brackets)
