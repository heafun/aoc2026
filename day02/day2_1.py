pattern = "roygbv"
index_dict = {char: pattern.index(char) for char in pattern}


def get_distance(start: str, end: str) -> int:
    distance = (index_dict[end] - index_dict[start]) % len(pattern)
    return distance if distance > 0 else len(pattern)


with open("day02/input1.txt") as file:
    program = next(x.strip() for x in file)

distance_sum = 0
current_color = "r"

for instruction in program:
    distance_sum = distance_sum + get_distance(current_color, instruction)
    current_color = instruction


print(distance_sum)
