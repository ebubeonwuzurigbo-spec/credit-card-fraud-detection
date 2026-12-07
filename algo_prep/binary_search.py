from typing import List

def find_blacklisted_account(account_ids: List[int], target_id: int) -> int:
    left = 0
    right = len(account_ids)-1

    while left <= right:
        mid = (left+right)//2

        if account_ids[mid]==target_id:
            return mid

        elif account_ids[mid]>target_id:
            right = mid-1
            

        elif account_ids[mid]<target_id:
            left = mid+1
            

    return -1

    
if __name__ == "__main__":
    test1=find_blacklisted_account([101,204,309,450,882,991], 450)
    print(test1)

    test2=find_blacklisted_account([101,204,309,450,882,991], 101)
    print(test2)

    test3=find_blacklisted_account([101,204,309,450,882,991], 991)
    print(test3)

    test4=find_blacklisted_account([101, 204, 309, 450, 882, 991], 500)
    print(test4)

    test5=find_blacklisted_account([42], 42)
    print(test5)

    test6=find_blacklisted_account([], 42)
    print(test6)

