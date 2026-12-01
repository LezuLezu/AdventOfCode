test_data = "2026/Day_01/test_data.txt"
real_data = "2026/Day_01/data.txt"

def getData(data_path):
    with open(data_path, "r") as file:
        data = file.read().splitlines()
    return data

def makeDict(data):
    dict = {}
    for item in data:
        if item in dict:
            dict[item] += 1
        else:
            dict[item] = 1
    return dict

def findMostCommons(dict):
    most_commons = sorted(dict.items(), key=lambda x: x[1], reverse=True)
    return most_commons[:3]

def findLeastCommons(dict):
    least_commons = sorted(dict.items(), key=lambda x: x[1], reverse=False)
    return least_commons[:3]

def calcScore(most_commons):
    score = 1
    for item in most_commons:
        score *= int(item[0])
    return score

def part1(): 
    data = getData(real_data)
    dict = makeDict(data)
    most_commons = findMostCommons(dict)
    score = calcScore(most_commons)
    return score

def part2():
    data = getData(real_data)
    dict = makeDict(data)
    least_commons = findLeastCommons(dict)
    score = calcScore(least_commons)
    return score

def main():
    part1_score = part1()
    print(("Part one, most commons total: %s"%(part1_score)))
    part2_score = part2()
    print(("Part two, least commons total: %s"%(part2_score)))

if __name__ == "__main__":
    main()