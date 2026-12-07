from typing import List

def find_pair_sorted(amounts: List[int], target: int) -> List[int]:
    left=0
    right=len(amounts)-1
    while left<right:
        if amounts[left]+amounts[right]==target:
            return [left, right]
        elif amounts[left]+amounts[right]>target:
            right=right-1
        else:
            left+=1

    return []

        


if __name__=="__main__":
    test1=find_pair_sorted([10,25,40,75,110], 100)
    print(test1)

    test2=find_pair_sorted([-50,-10,0,10,60], 0)
    print(test2)

    test3=find_pair_sorted([5,15,25], 100)
    print(test3)

    test4=find_pair_sorted([10], 10)
    print(test4)

