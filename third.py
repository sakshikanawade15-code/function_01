def factorialArray(arr):
    result = []
    for n in arr:
        fact = 1
        for i in range(1, n+1):
            fact = fact * i
        result.append(fact)
    return result

print(factorialArray([1, 2, 3, 4, 5]))
