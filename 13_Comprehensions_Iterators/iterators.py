# Iterators
# An iterator returns one item at a time using next().

colors = ["red", "green", "blue"]

color_iterator = iter(colors)

print(next(color_iterator))
print(next(color_iterator))
print(next(color_iterator))

# A for loop automatically gets an iterator and handles StopIteration.
print("\nUsing a for loop:")
for color in colors:
    print(color)
