marks_list = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks_list)

print("List:", marks_list, "Type:", type(marks_list))
print("Tuple:", marks_tuple, "Type:", type(marks_tuple))

highest = max(marks_list)
lowest = min(marks_list)
print("Highest mark:", highest)
print("Lowest mark:", lowest)

pass_count = (
    int(marks_list[0] >= 40)
    + int(marks_list[1] >= 40)
    + int(marks_list[2] >= 40)
    + int(marks_list[3] >= 40)
    + int(marks_list[4] >= 40)
)
print("Number of students scoring at least 40:", pass_count)

is_valid = (
    (0 <= marks_list[0] <= 100)
    and (0 <= marks_list[1] <= 100)
    and (0 <= marks_list[2] <= 100)
    and (0 <= marks_list[3] <= 100)
    and (0 <= marks_list[4] <= 100)
)
print("All marks valid (0 to 100):", is_valid)

marks_list[1] = 45
print("Updated List:", marks_list)

# Observation: Lists are mutable so their elements can be changed, while tuples are immutable and raise a TypeError if modified.
