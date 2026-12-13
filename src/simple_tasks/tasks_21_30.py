
#21 Найти второй по величине элемент в массиве

def second_max(nums: list[int]) -> int:
    max1 = max2 = nums[0]
    for num in nums:
        if num > max1:
            max2 = max1
            max1 = num
        elif num > max2:
            max2 = num
    return max2

#22 Посчитать количество слов в строке
def count_words(s: str) -> int:
    words = s.split()
    return len(words)

#23 Проверка элементов на уникальность
def unique_elements(s: str) -> bool:
    unique = set(s)
    return len(unique) == len(s)

#23.1 Проверка элементов на уникальность
def unique_elements2(lst: list) -> bool:
    elements = set()
    for element in lst:
        if element not in elements:
            elements.add(element)
        else:
            return False
    return True

#24 Фильтрация чисел. Только нечетные числа
def only_odd(nums: list[int]) -> list[int]:
    odds = [num for num in nums if num % 2 != 0]
    return odds

#25 Сбор строки
def join_words(s: list[str]) -> str:
    return " ".join(s)

# 26 Сортировка в списке
# Selection Sort
def selection_sort(s: list[str]) -> list[str]:
    n = len(s)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if len(s[j]) < len(s[min_idx]):
                min_idx = j
        if min_idx != i:
            s[i], s[min_idx] = s[min_idx], s[i]
    return s


# InsertionSort
def insertion_sort(s: list[str]) -> list[str]:
    for i in range(1, len(s)):
        key = s[i]
        j = i - 1
        while j >= 0 and len(s[j]) > len(key):
            s[j + 1] = s[j]
            j -= 1
        s[j + 1] = key


# QuickSort
def quick_sort(s: list[str]) -> list[str]:
    if len(s) <= 1:
        return s  # выход из рекурсии

    pivot = s[len(s) // 2]  # Выбираем средний элемент как опорный
    left = [x for x in s if len(x) < len(pivot)]
    middle = [x for x in s if len(x) == len(pivot)]
    right = [x for x in s if len(x) > len(pivot)]

    return quick_sort(left) + middle + quick_sort(right)


# MergeSort
def merge_sort(s: list[str]) -> list[str]:
    # Базовый случай рекурсии: список из 0 или 1 элемента уже отсортирован
    if len(s) <= 1:
        return s

    # 1. Разделение: находим середину и делим список на две части
    mid = len(s) // 2
    left_half = s[:mid]
    right_half = s[mid:]

    # 2. Рекурсивный вызов: сортируем каждую часть отдельно
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    # 3. Слияние: объединяем две отсортированные части в одну
    return merge(left_sorted, right_sorted)


def merge(left: list[str], right: list[str]) -> list[str]:
    result = []
    i = j = 0

    # Сравниваем элементы из левого и правого списков
    while i < len(left) and j < len(right):
        if len(left[i]) <= len(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Добавляем оставшиеся элементы (если один из списков закончился раньше)
    result.extend(left[i:])
    result.extend(right[j:])

    return result

#27 Сравнение строки
def comare_versions(s1: str, s2: str) -> str:
    v1 = list(map(int, s1.split('.')))
    v2 = list(map(int, s2.split('.')))
    if v1 < v2:
        return f"{v2} более новая версия"
    elif v1 > v2:
        return f"{v1} более новая версия"
    else:
        return f"{v1} и {v2} одна и та же версия"

#28 Удаление дубликатов
def remove_all_duplicates(s: list[str]) -> list[str]:
    return list(set(s))

#28.1 Удаление дубликатов
def remove_duplicates_loop(nums: list) -> list:
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result

#29 Сравнение массивов
def compare_arrays(nums1: list[str], nums2: list[str]) -> bool:
    lenth1 = len(nums1)
    lenth2 = len(nums2)
    if lenth1 != lenth2:
        return False
    i = 0
    while i < lenth1:
        if nums1[i] != nums2[i]:
            return False
        i += 1
    return True

#29.1 Сравнение массивов
def compare_arrays2(nums1: list[str], nums2: list[str]) -> bool:
    if nums1 == nums2 == '':
        return True
    if len(nums1) != len(nums2):
        return False
    result = (False for i in range(len(nums1)) if nums1[i] != nums2[i])
    return result if result else True

#29.2 Сравнение массивов
def compare_arrays3(nums1: list[str], nums2: list[str]) -> bool:
    return nums1 == nums2

#30 Найти минимальное число
def minimum(nums: list[int]) -> int:
    return min(nums)

#30.1 Найти минимальное число
def minimum_2(nums: list[int]) -> int | None:
    if nums:
        length = len(nums)
        i = 0
        min = nums[0]
        while i < length:
            if nums[i] < min:
                min = nums[i]
            i += 1
    else:
        return None
    return min