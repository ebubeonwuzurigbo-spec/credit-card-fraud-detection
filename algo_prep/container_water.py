from typing import List


def max_bandwidth_area(height: List[int]) -> int:

    left = 0
    best=0
    right = len(height)-1

    while left < right:
        area= (right - left) * min(height[left], height[right])
        if area >best:
            best=area

        if height[left] < height[right]:
            left+=1

        else: 
            right-=1


    return best


if __name__ == "__main__":
    test1= max_bandwidth_area([1,8,6,2,5,4,8,3,7])
    print(test1)

    test1=max_bandwidth_area([1,1])
    print(test1)

    test1= max_bandwidth_area([4,3,2,1,4])
    print(test1)

    test1= max_bandwidth_area([1,2,1])
    print(test1)



        

