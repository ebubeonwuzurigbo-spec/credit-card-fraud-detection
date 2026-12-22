def length_of_longest_unique_stream(s: str) -> int:
    if len(s) == 0:
        return 0

    seen = set()
    best = 0
    left = 0
    
    for right in range(0, len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left+=1


        
        seen.add(s[right])
        current_length = right-left+1
        if current_length>best:
            best=current_length
            
                

    return best

if __name__== "__main__":
    test1=length_of_longest_unique_stream("abcabcbb")
    print(test1)

    test1=length_of_longest_unique_stream("bbbbb")
    print(test1)

    test1=length_of_longest_unique_stream("pwwkew")
    print(test1)

    test1=length_of_longest_unique_stream("dvdf")
    print(test1)

    test1=length_of_longest_unique_stream("")
    print(test1)









