s1 = {4, 7, 5, 10}
s2 = {"Tundra", "Savana", "Forest", "Plains"}
s3 = list(zip(s1, s2))
print(s3)

list1 = [20, 98, 62, 18.9]
list2 = [92, 71, 29, 99.2]
for x, y in zip(list1, list2[::-1]):
    print(x, y)

students = ["Jhon", "Michel", "Dwane"]
results = [98, 87, 80]
new_dict = {students:results for students, results in zip(students, results)}
print("\n{}".format(new_dict))