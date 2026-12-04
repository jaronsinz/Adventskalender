from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
with input_path.open("r") as f:
    mapList = f.read().splitlines()

#print(len(mapList))

def moveOneRight(lastSquareStart):
    return (lastSquareStart[0] + 1, lastSquareStart[1])

def getNextSquareStart(lastSquareStart):
    if lastSquareStart == (-1, -1):                         #jump to the start
        return (0, 0)
    elif lastSquareStart[1] <= len(cleanedMap) - 2:         #check if row is smaller than the last
        if lastSquareStart[0] <= len(cleanedMap[0]) - 2:    #check if column is smaller than the last
            return moveOneRight(lastSquareStart)
        else:
            return (0, lastSquareStart[1] + 1)
    elif lastSquareStart[0] <= len(cleanedMap[0]) - 2:      #if in last row check if column is smaller than last
        return moveOneRight(lastSquareStart)
    else:                                                   #no more squares to be checked
        return None

# (row + 1) is the distance between the square start and the currently checked square corner. it increases by 1 each iteration
def calcAlignedSquares(lastSquareStart):
    alignedSquareCount = 0
    for row in range(len(cleanedMap) - lastSquareStart[1] - 1):
                if cleanedMap[(row + 1) + lastSquareStart[1]][lastSquareStart[0]] == "#" and (row + 1) <= len(cleanedMap[0]) - 1 - lastSquareStart[0]:
                    #if lastSquareStart[0] == 12 and lastSquareStart[1] == 0:
                        #print("das ist schlecht")
                    if cleanedMap[(row + 1) + lastSquareStart[1]][lastSquareStart[0] + (row + 1)] == "#":
                        if cleanedMap[lastSquareStart[1]][lastSquareStart[0] + (row + 1)] == "#":
                            alignedSquareCount += 1
                            square = [lastSquareStart, (lastSquareStart[0] + (row + 1), lastSquareStart[1]), (lastSquareStart[0], lastSquareStart[1] + (row + 1)), (lastSquareStart[0] + (row + 1), lastSquareStart[1] + (row + 1))]
                            checkSquare(square)
                        else: 
                            continue
                    else:
                        continue
                else:
                    continue
    return alignedSquareCount

def calcRotatedSquares(lastSquareStart):
    rotatedSquareCount = 0
    distanceRightMapBorder = len(cleanedMap[0]) - lastSquareStart[0] - 1
    distanceLeftMapBorder = lastSquareStart[0]
    distanceBottomMapBorder = len(cleanedMap) - lastSquareStart[1] - 1

    distances = (distanceLeftMapBorder, distanceBottomMapBorder, distanceRightMapBorder)
    #print(distances)

    max_steps = 0

    if distanceRightMapBorder >= distanceBottomMapBorder:
        max_steps = distanceBottomMapBorder
    else:
        max_steps = distanceRightMapBorder + 1

    max_horizontal_steps = distanceLeftMapBorder

    for horizontal_steps in range(1, max_horizontal_steps):
        for vertical_steps in range(1, max_steps - horizontal_steps):
            if cleanedMap[lastSquareStart[1] + vertical_steps][lastSquareStart[0] - horizontal_steps] == "#":
                if lastSquareStart[1] + vertical_steps == 14 and lastSquareStart[0] - horizontal_steps == 25:
                    print("test")
                if cleanedMap[lastSquareStart[1] + horizontal_steps][lastSquareStart[0] + vertical_steps] == "#":
                    if cleanedMap[lastSquareStart[1] + horizontal_steps + vertical_steps][lastSquareStart[0] + vertical_steps - horizontal_steps] == "#":
                        rotatedSquareCount += 1
                        square = [lastSquareStart, (lastSquareStart[0] - horizontal_steps, lastSquareStart[1] + vertical_steps), (lastSquareStart[0] + vertical_steps, lastSquareStart[1] + horizontal_steps), (lastSquareStart[0] + vertical_steps - horizontal_steps, lastSquareStart[1] + horizontal_steps + vertical_steps)]
                        checkSquare(square)
                    else:
                        continue
                else:
                    continue
            else:
                continue
    return rotatedSquareCount

confSquares = 0
imposterSquares = 0

def checkSquare(square):
    global confSquares
    global imposterSquares
    isSquare = False
    for i in range(len(square)):
        if cleanedMap[square[i][1]][square[i][0]] == "#":
            isSquare = True
        else:
            isSquare = False

    if isSquare:
        confSquares += 1
        print("square confirmed")
        print(square)
    else:
        imposterSquares += 1
        print("imposter #######################################################################################################")
        print(square)

cleanedMap = []
for row in range(len(mapList)):
    rowList = []
    for column in range(len(mapList[0])):
        rowList.append(mapList[row][column])
    cleanedMap.append(rowList)

#print(len(cleanedMap))

#print(cleanedMap[0][12])
#print(cleanedMap)

lastSquareStart = (-1, -1)
squareCount = 0
alignedSquareCount = 0
rotatedSquareCount = 0
checkedSquaresCounter = 0

while getNextSquareStart(lastSquareStart) != None:
    newSquareStart = getNextSquareStart(lastSquareStart)
    #print(lastSquareStart)
    checkedSquaresCounter += 1
    #if lastSquareStart == (14, 0):
                #print("test")
    #if lastSquareStart == (35, 0):
                    #print("test")
    if cleanedMap[newSquareStart[1]][newSquareStart[0]] == "#":
        amountAlignedSquares = calcAlignedSquares(newSquareStart)
        amountRotatedSquares = calcRotatedSquares(newSquareStart)
    else:
         lastSquareStart = newSquareStart
         continue

    alignedSquareCount += amountAlignedSquares
    rotatedSquareCount += amountRotatedSquares
    squareCount += amountAlignedSquares + amountRotatedSquares

    lastSquareStart = newSquareStart

print(f"Amount of square starts checked: {checkedSquaresCounter}")
print(f"Amount of aligned squares found: {alignedSquareCount}")
print(f"Amount of rotated squares found: {rotatedSquareCount}")
print(f"Amount of squares found: {squareCount}")
print(f"Amount of confirmed squares: {confSquares}")
print(f"Amount of imposter squares: {imposterSquares}")
            
