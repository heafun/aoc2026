with open("day01/input1.txt") as file:
    lines = [int(x.strip()) for x in file]

id_counts = {}

for item_id in lines:
    id_counts[item_id] = id_counts.get(item_id, 0) + 1

item_tuple_list = [(key, id_counts[key]) for key in id_counts]

most_common = sorted(item_tuple_list, key=lambda tpl: tpl[1])[-3:]

print(most_common[0][0] * most_common[1][0] * most_common[2][0])
