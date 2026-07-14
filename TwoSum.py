"""
Question: Given an array of integers and a target sum, find two numbers that add up to the target.
"""
def getArray(FirstArray, Target, size):
    for i in range(size-1):
        A = FirstArray[i]
        if i > 0 and A == FirstArray[i-1]:
            continue
        for j in range(i+1, size):
            B = FirstArray[j]
            if A + B == Target:
                return A,B
def main():
    InputArray = input().strip().split()
    Target = int(input())
    FirstArray = list(map(int, InputArray))
    A, B = getArray(FirstArray, Target, len(FirstArray))
    print(A, B)
if __name__ == "__main__":
    main()
