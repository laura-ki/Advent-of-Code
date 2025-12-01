rotations = []

with open('day1_input.txt', 'r') as file:
    for line in file:
        rotations.append(line)

def get_pass(rotations):
    current_pos = 50
    count = 0


    for rot in rotations:
        dir = rot[0]
        num = int(rot[1:])

        if dir == "R":
            current_pos = (current_pos + num) % 100

        if dir == "L":
            temp = (current_pos - num) % 100
            if temp < 0:
                current_pos = temp + 100
            else: current_pos = temp

        if current_pos == 0:
            count += 1

    return count

result = get_pass(rotations)
print(result)