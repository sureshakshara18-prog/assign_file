def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  
    return -1  

# Example
print(linear_search([1, 3, 5, 7], 5))  
print(linear_search([1, 3, 5, 7], 9))  