import pytest

from src.simple_tasks.tasks_1_10 import add_one, exist_double, delete_double, target_nums_index, move_right, \
    arrays_intersection, zero_to_end, reverse_word_string, unique_num


# 1


@pytest.mark.parametrize("input_number, e_list, lenght", [
    ([1, 2, 3], [1, 2, 4], 3),
    ([9, 5, 9], [9, 6, 0], 3),
    ([9, 9, 9], [1, 0, 0, 0], 4)
])
def test_add_one(input_number, e_list, lenght):
    assert add_one(input_number) == e_list
    # если нужно поменять исходный список
    assert input_number == e_list

    # 2


@pytest.mark.parametrize("lst, expected_result", [
    ([1, 2, 3], False),
    ([1, 1, 2, 3], True),
    ([1, 2, 3, 2], True)
])
def test_exist_double(lst: list[int], expected_result: bool):
    assert exist_double(lst) == expected_result

    # 3


@pytest.mark.parametrize("lst, without_double_length", [
    ([1, 2, 3], 3),
    ([1, 2, 3, 3], 3),
    ([1, 1, 1], 1)

])
def test_delete_double(lst: list[int], without_double_length: int):
    assert delete_double(lst) == without_double_length

    # 4


@pytest.mark.parametrize("n,target,index_sum", [
    ([1, 2, 3], 3, [0, 1]),
    ([1, 2, 2], 5, None),
    ([1, 1, 6, 5, 2, 2, 3, ], 5, [4, 6]),
])
def test_target_nums_index(n: list[int], target: int, index_sum: list[int]):
    assert target_nums_index(n, target) == index_sum

    # 5


@pytest.mark.parametrize("nums,k, move_nums", [
    ([1, 2, 3], 1, [3, 1, 2]),
    ([1, 2, 3], 2, [2, 3, 1]),
    ([1, 2, 3, 4, 5], 5, [1, 2, 3, 4, 5])
])
def test_move_right(nums: list[int], k: int, move_nums: list[int]):
    assert move_right(nums, k) == nums

    # 6


@pytest.mark.parametrize("nums1,nums2, inter_nums", [
    ([1, 2, 3], [2, 3, 4, 5], [2, 3]),
    ([1, 2, 2, 1, 1], [2, 2, 1], [1, 2]),
    ([1], [2, 2, 2], []),
])
def test_arrays_intersection(nums1: list[int], nums2: list[int], inter_nums: list[int]):
    assert arrays_intersection(nums1, nums2) == inter_nums

    # 7


@pytest.mark.parametrize("nums, expected", [
    ([4, 1, 2, 1, 2], 4),
    ([1, 2, 1, 2, 5], 5),
    ([1, 1, 2, 6, 1, 2, 3, 3, 3, 3, 3, 1, 3], 6)
])
def test_unique_num(nums: list[int], expected: int):
    assert unique_num(nums) == expected

    # 8


@pytest.mark.parametrize("nums, nums_zero", [
    ([1, 2, 0, 3], [1, 2, 3, 0]),
    ([0, 0, 0, 1, 2, 3], [1, 2, 3, 0, 0, 0]),
    ([0, 1, 2, 0, 3], [1, 2, 3, 0, 0])
]
                         )
def test_zero_to_end(nums: list[int], nums_zero: list[int]):
    assert zero_to_end(nums) == nums_zero

    # 9


@pytest.mark.parametrize("sort_list1, sort_list2, sort_union_lst", [
    ([1, 2, 3], [4, 5, 6], [1, 2, 3, 4, 5, 6]),
    ([1, 3, 6], [2, 3, 4], [1, 2, 3, 3, 4, 6]),
    ([1, 3, 6], [2, 3, 4, 8], [1, 2, 3, 3, 4, 6, 8])
])
def test_union_list(sort_list1: list[int], sort_list2: list[int], sort_union_lst):
    assert union_list(sort_list1, sort_list2) == sort_union_lst

    # 10


@pytest.mark.parametrize("s, reversed_s", [
    ("world hello", "hello world")
])
def test_reverse_word_string(s: str, reversed_s: str):
    assert reverse_word_string(s) == reversed_s


@pytest.mark.parametrize("s, reversed_s", [
    ("world", "dlrow"),
    ("ABC", "CBA")
])
def test_reverse_word_chars(s: str, reversed_s: str):
    assert reverse_word_chars(s) == reversed_s
