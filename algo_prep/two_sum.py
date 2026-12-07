from typing import List

def find_transaction_pair(amounts: List[int], target: int) -> List[int]:
    # Your logic goes here
    seen = {}
    for i, amount in enumerate(amounts):
        complement=target-amount
        if complement in seen:
            return [seen[complement], i]

        seen[amount] = i
    return []

    pass


if __name__ == "__main__":
    #Test Case 1: Standard pair
    test1=find_transaction_pair([20,70,110,150], 90)
    assert test1==[0, 1], f"Test Case 1 Failed: Expected [0, 1], got {test1}"

    #Test Case 2: Pair with duplicate values
    test2=find_transaction_pair([50,25,25,100], 50)
    assert test2==[1, 2], f"Test Case 2 Failed: Expected [1, 2], got {test2}"

    #Test Case 3: No valid pair
    test3=find_transaction_pair([10,20,30], 100)
    assert test3==[], f"Test Case 3 Failed: Expected [], got {test3}"

    print("All test cases passed!: 0(N) Hash Map verified.")
