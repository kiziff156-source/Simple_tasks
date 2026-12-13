

def isValid(s) -> bool:
    """
    :type s: str
    :rtype: bool
    """
    brackets = {")": "(", "]": "[", "}": "{"}
    b_list = []
    for bracket in s:
        if bracket not in brackets:
            b_list.append(bracket)
            continue
        else:
            if b_list and b_list[-1] == brackets[bracket]:
                b_list.pop()
            else:
                return False
    return not b_list