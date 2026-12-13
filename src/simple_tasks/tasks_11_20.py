import math
from collections import Counter

#11 Просчитать кол-во слов в строке

def words_count(s: str) -> int:
    words_number = len(s.split())
    return words_number

#11.1 Просчитать кол-во слов в строке
def words_count2(s: str) -> int:
    if not s:  # пустая строка
        return 0
    count = 0
    for i in range(len(s)):
        if s[i] != " ":
            if i == 0 or s[i - 1] == " ":
                count += 1
    return count

#12 Удалить дубликаты
def without_duplicates(s: str) -> str:
    return " ".join(dict.fromkeys(s))

#12.1 Удалить дубликаты
def without_duplicates2(s: str) -> str:
    seen = set()
    result = []
    for char in s:
        if char not in seen:
            seen.add(char)
            result.append(char)
    return "".join(result)

#12.2 Удалить дубликаты
def without_duplicates3(s: str) -> str:
    unique = {char: None for char in s}
    return "".join(unique.keys())

#13 Сжатие строки

def short_string(s: str) -> str:
    if len(set(s)) * 2 >= len(s):
        return s
    else:
        count = 1
        short_string = ""
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                count += 1
            else:
                short_string = short_string + s[i - 1] + str(count)
                count = 1
        short_string = short_string + s[i] + str(count)
    return short_string

#14 Является ли строка перестановкой палиндрома

def is_palindrome_permutation(s: str) -> bool:
    counts = Counter(s)
    odd = 0
    for key, value in counts.items():
        if value % 2 == 0:
            continue
        else:
            if len(s) % 2 == 0:
                return False
            else:
                odd += 1
    return odd < 2

#14.1 Является ли строка перестановкой палиндрома

def is_palindrome_permutation2(s: str) -> bool:
    counts = Counter(s)
    # Считаем, сколько значений в словаре являются нечетными
    odd_count = sum(1 for value in counts.values() if value % 2 != 0)
    return odd_count <= 1

#15 Наиболее часто встречающейся символ
def most_common_char(s: str) -> str:
    if not s:
        return ""
    counts = Counter(s)
    return counts.most_common(1)[0][0]

#15.1 Наиболее часто встречающейся символ
def most_common_char2(s: str) -> str:
    if not s:
        return ""
    counts = {}
    for char in s:
        if char in counts:
            counts[char] += 1
        else:
            counts[char] = 1
    max_char = ""
    max_count = 0

    for char, count in counts.items():
        if count > max_count:
            max_count = count
            max_char = char
    return max_char

#15.2 Наиболее часто встречающейся символ
def most_common_char_short3(s: str) -> str:
    if not s:
        return ""
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1

    # key=counts.get говорит функции max: "сравнивай не сами буквы, а их значения из словаря"
    return max(counts, key=counts.get)

#16 Проверка на палиндром
def is_palindrome_clean(s: str) -> bool:
    cleaned = [s.lower() for char in s if char.isalpha()]
    return cleaned == cleaned[::-1]

#17 Проверка на анаграмму
def is_anagram(s1: str, s2: str) -> bool:
    if not s1 or not s2:
        return False
    counts1 = {}
    for char in s1.lower():
        if char not in counts1:
            counts1[char] = counts1.get(char, 0) + 1
    counts2 = {}
    for char in s2.lower():
        if char not in counts2:
            counts2[char] = counts2.get(char, 0) + 1
    return counts1 == counts2

#18 Найти первый неповторяющийся символ
def first_unique_char(s: str) -> int | None:
    if not s:
        return -1
    chars = {}
    for i, char in enumerate(s):
        if char not in chars:
            chars[char] = i
        else:
            chars[char] = -1
    for char, index in chars.items():
        if index != -1:
            return index
    return -1

#19 Проверить является ли число простым
def is_simple(num: int) -> bool:
    if num < 2 or num % 2 == 0:
        return False
    if num == 2:
        return True
    limit = int(math.sqrt(num)) + 1
    for i in range(3, limit, 2):
        if num % i == 0:
            return False
    return True

#20 Посчитать количество гласных букв в строке
def count_vowels(s: str) -> int:
    vow = "aeyuio"
    count = sum(1 for char in s.lower() if char in vow)
    return count


