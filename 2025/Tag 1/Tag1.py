from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
with input_path.open("r") as f:
    rotationList = f.read().splitlines()

print(len(rotationList))

dial_state = 50

def calcDialState(dial_state, rotation):
    if rotation[0] == True:
        new_dial_state = dial_state + (rotation[1] % 100)
        if new_dial_state > 99:
            new_dial_state = new_dial_state - 100
    else:
        new_dial_state = dial_state - (rotation[1] % 100)
        if new_dial_state < 0:
            new_dial_state = new_dial_state + 100

    return new_dial_state

rotationListCleaned =[]

for i in range(len(rotationList)):
    if "L" in rotationList[i]:
        clockwise = False
    elif "R" in rotationList[i]:
        clockwise = True
    #print(rotationList[i][1:])
    rotationCleaned = (clockwise, int(rotationList[i][1:]))
    rotationListCleaned.append(rotationCleaned)

#print(rotationListCleaned)
#print(len(rotationListCleaned))


def_not_password_counter = 0
counter = 0

for i in range(len(rotationListCleaned)):
    counter += 1
    dial_state = calcDialState(dial_state, rotationListCleaned[i])
    if dial_state == 0:
        def_not_password_counter += 1
    #print(dial_state)

print(f"definetly not the password: {def_not_password_counter})")
print(counter)




