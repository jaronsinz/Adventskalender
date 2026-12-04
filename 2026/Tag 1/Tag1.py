
#read input file
input = "input.txt"

with open(input, "r") as f:
    itemList = f.read().splitlines()

# count number of occurences of each type
types = {}

for item in itemList:
    if item not in types.keys():
        types.update({item: 1})
    else:
        types[item] += 1

#oder types by number of occurance
typeslist_descending = sorted(types.items(), key=lambda kv: kv[1], reverse=True)
typeslist_ascending = sorted(types.items(), key=lambda kv: kv[1])

#output the 3 most common and least common types
for i in range(3):
    print(f"{i+1}. most common type: {typeslist_descending[i][0]}")

for i in range(3):
    print(f"{i+1}. least common type: {typeslist_ascending[i][0]}")