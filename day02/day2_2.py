pattern = "roygbv"
index_dict = {char: pattern.index(char) for char in pattern}


def get_distance(start: str, end: str) -> int:
    distance = (index_dict[end] - index_dict[start]) % len(pattern)
    return distance if distance > 0 else len(pattern)


with open("day02/input1.txt") as file:
    program = next(x.strip() for x in file)

count_dict = dict.fromkeys(index_dict, 0)

for instruction in program:
    count_dict[instruction] = count_dict[instruction] + 1

distance_sum = 0
current_color = "r"

while True:
    if count_dict[current_color] == 0:
        remaining_keys = [key for key in count_dict if count_dict[key] > 0]

        if len(remaining_keys) == 0:
            break

        next_color = max(
            remaining_keys,
            key=lambda key, current_color=current_color: get_distance(
                current_color,
                key,
            ),
        )

        distance_sum = distance_sum + get_distance(current_color, next_color)
        count_dict[next_color] = count_dict[next_color] - 1
        current_color = next_color
    else:
        distance_sum = distance_sum + len(pattern) * count_dict[current_color]
        count_dict[current_color] = 0

print(distance_sum)
