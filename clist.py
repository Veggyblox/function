# examples of list comprehensions

numbers = list(range(1, 11))

# mapping: squares
squares = [x * x for x in numbers]

# filtering: even numbers
evens = [x for x in numbers if x % 2 == 0]

# mapping + filtering: squares of evens
squares_of_evens = [x * x for x in numbers if x % 2 == 0]

# transform strings and filter by length
words = ["apple", "banana", "Cherry", "date", "fig", "grape"]
upper_long = [w.upper() for w in words if len(w) > 4]

# flatten a matrix
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [n for row in matrix for n in row]

# transpose using nested comprehensions
transpose = [[row[i] for row in matrix] for i in range(len(matrix[0]))]

# generate pairs excluding same-index pairs
pairs = [(i, j) for i in range(3) for j in range(3) if i != j]

# preserve order while removing duplicates (uses side-effect in comprehension)
seq = [1, 2, 2, 3, 1, 4, 3]
seen = set()
unique_preserve = [x for x in seq if x not in seen and not seen.add(x)]

# outputs
print("numbers:", numbers)
print("squares:", squares)
print("evens:", evens)
print("squares_of_evens:", squares_of_evens)
print("upper_long:", upper_long)
print("flattened:", flattened)
print("transpose:", transpose)
print("pairs:", pairs)
print("unique_preserve:", unique_preserve)
