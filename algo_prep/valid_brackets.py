def is_valid_config(s: str) -> bool:
    stack=[]
    pairs = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char not in pairs:
            stack.append(char)

        if char in pairs:
            if len(stack) == 0:
                return False

            if stack.pop() != pairs[char]:
                return False

    return len(stack) == 0
            

            
            

if __name__=="__main__":
    test1=is_valid_config("()")
    print(test1)

    test1=is_valid_config("()[]{}")
    print(test1)

    test1=is_valid_config("(]")
    print(test1)

    test1=is_valid_config("([)]")
    print(test1)

    test1=is_valid_config("{[]}")
    print(test1)

    test1=is_valid_config("")
    print(test1)

    test1=is_valid_config("]")
    print(test1)

    test1=is_valid_config("(((")
    print(test1)
    



    

    