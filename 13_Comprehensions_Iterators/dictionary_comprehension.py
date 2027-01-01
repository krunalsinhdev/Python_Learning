# Dictionary Comprehension
# Create dictionaries in a compact way.

squares = {number: number ** 2 for number in range(1, 6)}
print("Number and square:", squares)

# Create a dictionary from two lists using zip()
names = ["Aarav", "Diya", "Rohan"]
scores = [85, 92, 78]

student_scores = {name: score for name, score in zip(names, scores)}
print("Student scores:", student_scores)

# Keep only students scoring 80 or more
top_students = {
    name: score
    for name, score in student_scores.items()
    if score >= 80
}
print("Top students:", top_students)
