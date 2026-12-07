def load_input(filename) -> dict:
    with open(filename, 'r') as f:
        in_data = f.read().splitlines()

    nodes = {}
    for l in in_data:
        data = l.split('-')
        nodes[int(data[0])] = {int(x) for x in data[1].split(',')}
 
    return nodes

TOP = 0
RIGHT = 1
BOTTOM = 2
LEFT = 3

class Node:
    def __init__(
        self,
        id,
        top: int | None = None,
        right: int | None = None,
        left: int | None = None,
        bottom: int | None = None,
    ):
        self.id = id
        self.n = [top, right, bottom, left]

    def __eq__(self, other):
        return self.id == other

    def __str__(self) -> str:
        return f"id: {self.id} top: {self.n[TOP]} right: {self.n[RIGHT]} bottom: {self.n[BOTTOM]} left: {self.n[LEFT]}"

    def neighbor_count(self):
        return 4 - self.n.count(None)


def find_common(hub: int, neighbor: int, n: dict) -> list:
    routes = []
    x = [x for x in n[neighbor] if x != hub]
    for a in x:
        y = [y for y in n[a] if y != neighbor]
        # print(y)
        for b in y:
            if hub in n[b]:
                routes.append([hub, neighbor, a, b])
    return routes


def opposite(idx):
    return (idx + 2) % 4


def get_turns_idx(idx):
    back = (idx + 1) % 4
    forth = opposite(back)
    return (back, forth)


def set_neighbors(node_l: list, route_l: list, dir1: int, dir2: int):
    for i in range(1, len(route_l)):
        if route_l[i] not in node_l:
            node_l.append(Node(route_l[i]))

    node0 = node_l[node_l.index(route_l[0])]
    node1 = node_l[node_l.index(route_l[1])]
    node2 = node_l[node_l.index(route_l[2])]
    node3 = node_l[node_l.index(route_l[3])]

    assert node0.n[dir1] in (None, node1.id)
    node0.n[dir1] = node1.id
    assert node1.n[opposite(dir1)] in (None, node0.id)
    node1.n[opposite(dir1)] = node0.id
    assert node3.n[dir1] in (None, node2.id)
    node3.n[dir1] = node2.id
    assert node2.n[opposite(dir1)] in (None, node3.id)
    node2.n[opposite(dir1)] = node3.id

    assert node0.n[dir2] in (None, node3.id)
    node0.n[dir2] = node3.id
    assert node3.n[opposite(dir2)] in (None, node0.id)
    node3.n[opposite(dir2)] = node0.id
    assert node1.n[dir2] in (None, node2.id)
    node1.n[dir2] = node2.id
    assert node2.n[opposite(dir2)] in (None, node1.id)
    node2.n[opposite(dir2)] = node1.id


def process_neighbors(instr: dict, node_l: list, id: int):
    hub = node_l[node_l.index(id)]

    while hub.neighbor_count() != len(instr[hub.id]):
        for idx in range(4):
            if None == hub.n[idx]:
                continue

            if hub.n[idx] not in node_l:
                node_l.append(Node(hub.n[idx], left = hub.id))
            else:
                node_l[node_l.index(hub.n[idx])].n[opposite(idx)] = hub.id

            routes = find_common(hub.id, hub.n[idx], instr)

            t_idx = get_turns_idx(idx)
            spoke = node_l[node_l.index(hub.n[idx])]
            turns = [spoke.n[t_idx[0]], spoke.n[t_idx[1]]]

            # if both hub and neighbor positions are unset, randomly assign both
                # I think the first pass should be the only time that both are unset
            if len(routes) == 2 and turns.count(None) == 2:
                set_neighbors(node_l, routes[0], idx, t_idx[0])
                set_neighbors(node_l, routes[1], idx, t_idx[1])

            for i, r in enumerate(routes):
                if hub.n[t_idx[0]] == r[3] or spoke.n[t_idx[0]] == r[2]:
                    set_neighbors(node_l, r, idx, t_idx[0])
                elif hub.n[t_idx[1]] == r[3] or spoke.n[t_idx[1]] == r[2]:
                    set_neighbors(node_l, r, idx, t_idx[1])
                elif hub.n[t_idx[0]] is None and spoke.n[t_idx[0]] is None:
                    set_neighbors(node_l, r, idx, t_idx[0])
                else:
                    set_neighbors(node_l, r, idx, t_idx[1])


def get_next_incomplete(node_l: list, instr: dict) -> Node | None:
    for n in node_l:
        if n.neighbor_count() != len(instr[n.id]):
            return n
    return None


def find_center(node_l: list):
    #find top left
    for n in node_l:
        if n.n[TOP] is None and n.n[LEFT] is None:
            top_left = n
            print("Top-left:", top_left.id)
            break;
    #iterate to bottom
    y=0
    next_y = top_left.n[BOTTOM]
    while(next_y is not None):
        next_y = node_l[node_l.index(next_y)].n[BOTTOM]
        y += 1
    print("Height:", y)

    #iterate to middle
    middle_y = top_left.id
    for i in range(int(y / 2)):
        middle_y = node_l[node_l.index(middle_y)].n[BOTTOM]
    print("Middle-left:", middle_y)

    #We can skip because the grid is square:
        #iterate to right

    #iterate to middle
    middle_x = middle_y
    for i in range(int(y / 2)):
        middle_x = node_l[node_l.index(middle_x)].n[RIGHT]
    print("Center: ", middle_x)

    #return answer
    return middle_x

def find_coords(node_l: list, n: int):
    x = 0
    left = node_l[node_l.index(n)].n[LEFT]
    while left is not None:
        left = node_l[node_l.index(left)].n[LEFT]
        x += 1

    y = 0
    top = node_l[node_l.index(n)].n[TOP]
    while top is not None:
        top = node_l[node_l.index(top)].n[TOP]
        y += 1

    return (x, y)





def build_matrix(filename: str):
    test_input = load_input(filename)

    bootstrap_n = None
    keys = list(test_input.keys())
    for k in keys:
        for i in test_input[k]:
            if i not in test_input:
                test_input[i] = {k}
            else:
                if k != i:
                    test_input[i].add(k)

            if bootstrap_n is None and len(test_input[i]) == 4:
                # Algorithm requires starting with a node whose neighbors have both
                # perpendicular nodes present. Starting with an interior node guarantees it.
                bootstrap_n = i


    assert bootstrap_n != None
    node_l = [Node(bootstrap_n, right = list(test_input[bootstrap_n])[RIGHT])]

    while(True):
        next = get_next_incomplete(node_l, test_input)
        if next is None:
            break;
        process_neighbors(test_input, node_l, next.id)

    find_center(node_l)
    for i in [1,2,3,7]:
        print(i, find_coords(node_l, i))
    if 2026 in node_l:
        p = find_coords(node_l, 2026)
        print(2026, p)


build_matrix('test_input.txt')
print()
build_matrix('puzzle_input.txt')
