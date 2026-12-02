
test_data = "2026/Day_02/test_data.txt"
real_data = "2026/Day_02/data.txt"

colors = "roygbv"

def getData(data_path):
    with open(data_path, "r") as file:
        data = file.read().strip()
    return data

def move(data):
    step_count = 0
    current_position = 0

    for char in data:
        target_position = colors.index(char)

        steps = (target_position - current_position) % 6

        if steps == 0:
            steps = 6

        step_count += steps
        current_position = target_position

    return step_count


def countColors(data):
    counts = {}

    for char in data:
        if char in counts:
            counts[char] += 1
        else:
            counts[char] = 1

    return counts


def findBestColor(counts, current_position):
    best_color = None
    max_steps = -1

    for color in counts:
        if counts[color] > 0:
            target_position = colors.index(color)
            steps = (target_position - current_position) % 6

            if steps == 0:
                steps = 6
            
            if steps > max_steps:
                max_steps = steps
                best_color = color

    return best_color, max_steps

def movePart2(data):
    counts = countColors(data)
    step_count = 0
    current_position = 0

    while sum(counts.values()) > 0:
        best_color, max_steps = findBestColor(counts, current_position)
        step_count += max_steps
        current_position = colors.index(best_color)
        counts[best_color] -= 1

    return step_count


def part1():
    data = getData(real_data)
    return move(data)


def main():
    # print("Test:", move(getData(test_data)))
    print("Part 1:", part1())

    # print("Test part 2:", movePart2(getData(test_data)))
    print("Part 2:", movePart2(getData(real_data)))

if __name__ == "__main__":
    main()
