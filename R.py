list1 = [20, 98, 62, 18.9]
list2 = [92, 71, 29, 99.2]

addition = map(lambda x,y: x+y, list1, list2)
print(f"Addition of two lists: {list(addition)}")

list3 = [5, 2, 29, 99, 72, 11, 2]

def sq(n):
    return n*n
square = list(map(sq,list3))

print(f"Square of numbers in lists {square}")