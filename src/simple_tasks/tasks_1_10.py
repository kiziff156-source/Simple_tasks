

# 1 Увеличить число как массив

def add_one(num: list[int]) -> list[int]:
    for i in range(len(num) - 1, -1, -1):
        if num[i] != 9:
            num[i] += 1
            return num
        else:
            num[i] = 0
    num[:] = [1] + num
    return num


# 2 Проверка на дубликаты

def exist_double(n: list[int]) -> bool:
    return len(n) != len(set(n))


# 3 Удалить дубликаты из отсортированного массива

def delete_double(n: list[int]) -> int:
    i = 1
    while i < len(n):
        if n[i] == n[i - 1]:
            n.pop(i)
            i -= 1
        i += 1
    return len(n)


# 4 Найти два числа с заданной суммой
def target_nums_index(n: list[int], target: int) -> list[int] | None:
    for n1 in range(len(n) - 1):
        for n2 in range(n1, len(n)):
            if target - n[n1] == n[n2]:
                return [n1, n2]
    return None


# 5 Сдвинуть массив вправо [1,2,3,4,5,6,7], k=3 → [5,6,7,1,2,3,4]

def move_right(nums: list[int], k) -> list[int]:
    def reverse_list(left, right):
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left, right = left + 1, right - 1

    left, right = 0, len(nums) - 1
    reverse_list(left, right)
    left, right = 0, k - 1
    reverse_list(left, right)
    left, right = k, len(nums) - 1
    reverse_list(left, right)
    return nums


# 6 Найти пересечение двух массивов

def arrays_intersection(nums1: list[int], nums2: list[int]) -> list[int]:
    return list(set(nums1) & set(nums2))


# 7 Найти число встречающееся один раз в массиве

def unique_num(nums: list[int]) -> int | None:
    if not nums:
        return None
    nums = sorted(nums)
    found_pair = False
    for i in range(len(nums) - 1):
        if nums[i] == nums[i + 1]:
            found_pair = True
        else:
            if not found_pair:
                return nums[i]
            found_pair = False
    return nums[-1] if not found_pair else None


# 8 Переставить нули в конец массива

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


# 9 Объединить два отсортированных массива в ручную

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


# 10 Переворот строки
def reverse_word_string(s: str) -> str:
    words = s.split(' ')
    r_string =" ".join(reversed(words))
    return r_string
