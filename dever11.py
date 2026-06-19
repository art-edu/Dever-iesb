import random

def find_subset_sum(numbers, target):
    dp = {0: []}  

    for num in numbers:
        for s, subset in list(dp.items()):
            new_sum = s + num

            if new_sum not in dp:
                dp[new_sum] = subset + [num]
            if new_sum == target:
                return subset + [num]

    return None

numbers = [2,4,6,10]
target = 16
result = find_subset_sum(numbers, target)
if result is not None:
    print("Subconjunto encontrado:", result)
else:
    print("Subconjunto não foi encontrado.")
print()

numbers = [-5,-2,1,3,7,12,15,21]
target = 0
result = find_subset_sum(numbers, target)
if result is not None:
    print("Subconjunto encontrado:", result)
else:
    print("Subconjunto não foi encontrado.")
print()

numbers = random.sample(range(10000, 100000), 30)
target = 500000
result = find_subset_sum(numbers, target)
if result is not None:
    print("Subconjunto encontrado:", result)
else:
    print("Subconjunto não foi encontrado.")
print()

