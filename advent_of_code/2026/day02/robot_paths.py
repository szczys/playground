def load_input(filename: str) -> list:
    inputs = []
    with open(filename, 'r') as f:
        inputs = f.read().splitlines()

    return inputs


def find_unique_waypoints(waypoints_s: str):
    limit = len(waypoints_s)
    sub_len = 1;
    idx = sub_len;

    while True:
        if idx + sub_len >= limit:
            return waypoints_s[:sub_len]
        if waypoints_s[:sub_len] != waypoints_s[idx:idx+sub_len]:
            sub_len += 1
            idx = sub_len
        else:
            idx += sub_len


def wp_int_dict(unique_waypoints_s) -> dict:
    wp_dict = {}
    for i, e in enumerate(unique_waypoints_s):
        wp_dict[e] = i
    return wp_dict


def seg_distance(a, b, waypoints: dict):
    wrap_b = waypoints[b]
    if waypoints[b] <= waypoints[a]:
        wrap_b += len(waypoints.keys())

    return wrap_b - waypoints[a]


def calc_path(wp_d: dict, path_s: str, starting_node: chr) -> int:
    dist = 0
    p = [starting_node] + [c for c in path_s]

    for i in range(1,len(p)):
        dist += seg_distance(p[i-1], p[i], wp_d)

    return dist


wp_s = find_unique_waypoints('roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv')
wp_d = wp_int_dict(wp_s)

print("Waypoints:", wp_s)
print("Waypoint dict:", wp_d)

for line in load_input('test_input.txt'):
    dist = calc_path(wp_d, line, 'r')
    print("Test distance:", dist)

print()


for line in load_input('puzzle_input.txt'):
    dist = calc_path(wp_d, line, 'r')
    print("Puzzle distance:", dist)


