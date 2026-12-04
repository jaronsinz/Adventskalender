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

sumDistance = 0
    
for i in range(len(program)-1):
    position = program[i]
    instruction = program[i+1]
    distance = calcDistance(position, instruction)
    sumDistance += distance

sumDistance += calcDistance("r", program[0])
print(calcDistance("r", program[0]))

print(f"Total distance: {sumDistance}")

            

    

    
