#shell sort in python
A = [4, 8, 6, 3, 2, 7, 5, 1]
#initialising n
n = len(A)

#Rearrange elements at each n/2, n/4, ... intervals
interval = n//2
while interval > 0:
    for i in range(interval, n):
        temp = A[i]
        j = i
        while j >= interval and A[j - interval] > temp:
            A[j] = A[j - interval]
            j -= interval
        
        A[j] = temp
    interval //= 2
    
#driver code
print("Sorted array:")
print(A)