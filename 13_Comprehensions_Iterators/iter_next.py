# iter() and next()
# iter() creates an iterator; next() gets its next value.

numbers = [10, 20, 30]
number_iterator = iter(numbers)

print("First:", next(number_iterator))
print("Second:", next(number_iterator))
print("Third:", next(number_iterator))

# Provide a default to avoid StopIteration when the iterator is exhausted.
print("Fourth:", next(number_iterator, "No more values"))
