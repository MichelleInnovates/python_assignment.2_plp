my_list = []
print("After creating empty list:", my_list)

my_list.extend([10, 20, 30, 40])
print("After appending 10, 20, 30, 40:", my_list)

my_list.insert(1, 15)
print("After inserting 15 at index 1:", my_list)

my_list.extend([50, 60, 70])
print("After extending with [50, 60, 70]:", my_list)

my_list.pop()
print("After removing the last element:", my_list)

my_list.sort()
print("After sorting ascending:", my_list)

index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30) 