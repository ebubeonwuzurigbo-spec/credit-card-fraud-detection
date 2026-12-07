from typing import List
def max_window_spend(transactions: List[int], k: int) -> int:
    if len(transactions)<k or k<=0:
        return 0
    window_sum = sum(transactions[:k])
    max_sum = window_sum
    for i in range(k, len(transactions)):
        window_sum -= transactions[i-k]
        window_sum += transactions[i]
        max_sum = max(max_sum, window_sum)
            

        
    return max_sum

if __name__ == "__main__":
    test1 = max_window_spend([10,50,20,80,90,15], 3)
    print(test1)

    test2=max_window_spend([10,20,30,1000], 3)
    print(test2)
