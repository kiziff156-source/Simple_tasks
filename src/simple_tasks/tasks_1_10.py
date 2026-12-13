import math

from shlex import split

#1 Проверка на дубликаты

def add_one(num: list[int]) -> list[int]:
    number = num.copy()
    for i in range(len(number) - 1, -1, -1):
        number[i] = number[i] + 1
        if number[i] > 9:
            number[i] = 0
        else:
            return number

    return [1] + number

#2 Проверка на дубликаты

def exist_double(n: list[int]) -> bool:
    unique = set()
    unique.add(n[0])
    for i in range(1, len(n)):
        if n[i] not in unique:
            unique.add(n[i])
        else:
            return True
    return False

#3 Удалить дубликаты из массива

def delete_double(n: list[int]) -> int:
    i = 1
    while i < len(n):
        if n[i] == n[i - 1]:
            n.pop(i)
            i = i - 1
        i += 1
    return len(n)

#4 Найти два числа с заданной суммой
def target_nums_index(n: list[int], target: int) -> list[int] | None:
    index = []
    for i in range(len(n)):
        for j in range(i, len(n)):
            if target - n[i] == n[j]:
                index.append(i)
                index.append(j)
                return index
    return None

#5 Сдвинуть массив вправо

def move_right(nums: list[int], k)-> list[int]:
    pass

#6 Найти пересечение двух массивов

def arrays_intersection(nums1: list[int], nums2: list[int]) -> list[int]:
    pass

#7 Найти число встречающееся один раз в массив

def unique_num(nums: list[int]) -> list[int]:
    pass

#8 Переставить нули в конец массива

def zero_to_end(nums: list[int]) -> list[int]:
    for i, num in enumerate(nums):
        if nums[i] != 0:
            continue
        else:
            for j in range(i, len(nums)):
                if nums[j] != 0:
                    nums[i] = nums[j]
                    nums[j] = 0
                    break
    return nums

#9 Объединить два отсортированных массива в ручную

def union_list(nums1: list[int], nums2: list[int]) -> list[int]:
    sorted_nums = []
    j = 0
    i = 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] <= nums2[j]:
            sorted_nums.append(nums1[i])
            i += 1
        else:
            sorted_nums.append(nums2[j])
            j += 1
    sorted_nums.extend(nums1[i:])
    sorted_nums.extend(nums2[j:])
    return sorted_nums

#10 Переворот строки
def reverse_word_string(s: str) -> str:
    return s[::-1]


