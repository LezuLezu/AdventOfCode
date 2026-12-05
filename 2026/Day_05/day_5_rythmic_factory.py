
test_data = "AdventOfCode/2026/Day_05/test_data.txt"
real_data = "AdventOfCode/2026/Day_05/data.txt"

MULTIPLY = "*"
DIVIDE = "/"
REPLACE = "->"
OCT = "oct"
BACKSPACE = "[bksp]"

def getData(data_path):
    with open(data_path, "r") as file:
        data = file.read().split()
    return data

def find_button_action(button):
    if MULTIPLY in button:
        return "multiply"
    elif DIVIDE in button:
        return "divide"
    elif REPLACE in button:
        return "replace"
    elif OCT in button:
        return "oct"
    elif BACKSPACE in button:
        return "backspace"
    else:
        return "add"

def press_button(number, button):
    button_action = find_button_action(button)

    if button_action == "add":
        number = int(str(number) + button[1:-1])

    elif button_action == "multiply":
        number *= int(button[2:-1])

    elif button_action == "divide":
        number //= int(button[2:-1])

    elif button_action == "replace":
        old, new = button[1:-1].split("->")
        number = int(str(number).replace(old, new))

    elif button_action == "oct":
        number = int(oct(number)[2:])

    elif button_action == "backspace":
        number = int(str(number)[:-1]) if len(str(number)) > 1 else 0

    return number

def find_total_action_sum(data):
    reachable_numbers = {0}
    current_numbers = {0}

    for _ in range(3):
        new_numbers = set()

        for number in current_numbers:
            for button in data:
                new_number = press_button(number, button)
                new_numbers.add(new_number)

        reachable_numbers.update(new_numbers)
        current_numbers = new_numbers

    return sum(reachable_numbers)


def press_button_part2(number, button):
    original_number = number
    button_action = find_button_action(button)

    if button_action == "add":
        number = int(str(number) + button[1:-1])

    elif button_action == "multiply":
        number *= int(button[2:-1])

    elif button_action == "divide":
        number //= int(button[2:-1])

    elif button_action == "replace":
        old, new = button[1:-1].split("->")
        number = int(str(number).replace(old, new))

    elif button_action == "oct":
        number = int(oct(number)[2:])

    elif button_action == "backspace":
        number = int(str(number)[:-1]) if len(str(number)) > 1 else 0

    if number > 9999:
        return original_number

    return number


def find_total_action_sum_part2(data):
    reachable_numbers = {0}
    current_numbers = {0}

    while current_numbers:
        new_numbers = set()

        for number in current_numbers:
            for button in data:
                new_number = press_button_part2(number, button)

                if new_number not in reachable_numbers:
                    new_numbers.add(new_number)

        reachable_numbers.update(new_numbers)
        current_numbers = new_numbers

    return sum(reachable_numbers)


def main():
    print("Day 5; Rhythmic Factory")

    # data = getData(test_data)
    # print(data)

    print("Part 1:", find_total_action_sum(getData(real_data)))
    print("Part 2:", find_total_action_sum_part2(getData(real_data)))

if __name__ == "__main__":
    main()
