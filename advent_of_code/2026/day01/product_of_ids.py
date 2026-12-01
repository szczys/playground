def load_input(filename):
    with open(filename, 'r') as f:
        in_data = f.read().splitlines()

    return [int(x) for x in in_data]


def sort_and_multiply(filename, reverse=True):
    ids = load_input(filename)
    ids_unique = list(dict.fromkeys(ids))
    id_dict = {}

    for k in ids_unique:
        id_dict[k] = ids.count(k)

    dict_sorted = dict(sorted(id_dict.items(), key=lambda item: item[1], reverse=reverse))
    sorted_keys = list(dict_sorted)

    return (sorted_keys[0] * sorted_keys[1] * sorted_keys[2])


print("Product of 3 most common (test):", sort_and_multiply('test_input.txt'))
print("Product of 3 most common (puzzle):", sort_and_multiply('puzzle_input.txt'))
print("Product of 3 least common (test):", sort_and_multiply('test_input.txt', False))
print("Product of 3 least common (puzzle):", sort_and_multiply('puzzle_input.txt', False))
