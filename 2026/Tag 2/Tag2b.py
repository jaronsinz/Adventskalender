input = "input.txt"

with open(input, "r") as f:
    program = f.read()

pattern = ("r","o", "y", "g", "b", "v")

def calcDistance(position, instruction):

    if position == instruction:
        return len(pattern)
    else:
        position_index = pattern.index(position)
        instruction_index = pattern.index(instruction)
        if position_index < instruction_index:
            distance = instruction_index - position_index
        else:
            distance = len(pattern) - position_index + instruction_index

        return distance

instruction_count = []

for i in range(len(pattern)):
    instruction_count.append(program.count(pattern[i]))

sumDistance = 0
sumDistance += instruction_count[0] * len(pattern)

last_instruction_index = 0
index = len(pattern) - 1

for i in range(len(pattern)-1):

    if instruction_count[index] == 0:
        index -= 1
        continue
    
    sumDistance += calcDistance(pattern[last_instruction_index], pattern[index])
    sumDistance += (instruction_count[index] - 1) * len(pattern)

    last_instruction_index = index
    index -= 1
    
print(f"maximum Distance: {sumDistance}")
