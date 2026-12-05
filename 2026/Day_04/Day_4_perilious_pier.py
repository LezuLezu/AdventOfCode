test_data = "AdventOfCode/2026/Day_04/test_data.txt"
real_data = "AdventOfCode/2026/Day_04/data.txt"

part_2_test_data = "rrovbrgogryybvro"

def getData(data_path):
    with open(data_path, "r") as file:
        data = file.readlines()

    data = [line.strip() for line in data]
    return data

def dataPartTwo(dataPath):
    data = []
    with open(dataPath, "r") as file:
        data = file.readlines()
    data = [line.strip() for line in data]
    data = "".join(data)
    return data

def findMinInstructions(barcode):
    length = len(barcode)

    for pattern_length in range(1, length + 1):
        pattern = ["?"] * pattern_length

        valid = True

        for position in range(length):
            pattern_position = position % pattern_length

            if barcode[position] != "?":
                if pattern[pattern_position] == "?":
                    pattern[pattern_position] = barcode[position]

                elif pattern[pattern_position] != barcode[position]:
                    valid = False
                    break

        if valid:
            return pattern_length

    return length



def totalInstructions(data):
    total = 0
    for barcode in data:
        total += findMinInstructions(barcode)
    return total

def main():    
    print("Day 4; Perilous Pier")

    data = getData(real_data)
    print("Part 1:", totalInstructions(data))

    data_part2 = dataPartTwo(real_data)
    print("Part 2:", findMinInstructions(data_part2))

if __name__ == "__main__":
    main()
