test_data = "2026/Day_03/test_data.txt"
real_data = "2026/Day_03/data.txt"

def getData(filepath):
    data = []
    with open(filepath, 'r') as f:

        for line in f:
            line=line.strip()
            data.append([])
            for element in line:
                data[-1].append(element)
    return data 

def findSquare(data):
    square_count = 0

    rows = len(data)
    cols = len(data[0])

    for row in range(rows):
        for col in range(cols):
            if data[row][col] == "#":
                for distance in range(1, min(rows-row, cols-col)):
                    if data[row+distance][col] == "#":
                        if data[row][col+distance] == "#":
                            if data[row+distance][col+distance] == "#":
                                square_count += 1

    return square_count

def findSquarePart2(data):
    square_count = 0

    rows = len(data)
    cols = len(data[0])

    for row in range(rows):
        for col in range(cols):
            if data[row][col] == "#":

                for dr in range(-rows, rows):
                    for dc in range(-cols, cols):

                        if dr < 0 or (dr == 0 and dc < 0):
                            continue

                        if dr == 0 and dc == 0:
                            continue

                        point2 = (row + dr, col + dc)
                        point3 = (row + dr - dc, col + dc + dr)
                        point4 = (row - dc, col + dr)

                        points = [(row, col), point2, point3, point4]

                        inside_grid = True

                        for r, c in points:
                            if r < 0 or r >= rows or c < 0 or c >= cols:
                                inside_grid = False

                        if not inside_grid:
                            continue

                        if (row, col) != min(points):
                            continue

                        if data[point2[0]][point2[1]] == "#":
                            if data[point3[0]][point3[1]] == "#":
                                if data[point4[0]][point4[1]] == "#":
                                    square_count += 1

    return square_count

def main():
    # data = getData(test_data)
    # print(data)
    # print(findSquare(data))

    print("Part 1: grid trees that can form a square:", findSquare(getData(real_data)))
    print("Part 2: trees that can form a square:", findSquarePart2(getData(real_data)))


if __name__ == "__main__":
    main()
