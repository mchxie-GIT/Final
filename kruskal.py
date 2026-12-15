import sys


def find(parent, site):
    while parent[site] != site:
        # Skip one level on the way to the root.
        parent[site] = parent[parent[site]]
        site = parent[site]
    return site


def union(parent, size, a, b):
    root_a = find(parent, a)
    root_b = find(parent, b)
    if root_a == root_b:
        return False

    # Attach the smaller group to the larger one.
    if size[root_a] < size[root_b]:
        root_a, root_b = root_b, root_a
    parent[root_b] = root_a
    size[root_a] += size[root_b]
    return True


def main(file):
    sites = file.readline().split()
    if len(sites) == 1:
        print("Trails to pave:")
        print("Total cost: 0")
        return

    parent = {}
    size = {}
    for site in sites:
        parent[site] = site
        size[site] = 1

    trails = []
    for line in file:
        if line.strip():
            a, b, cost = line.split()
            trails.append((int(cost), a, b, line.strip()))

    # Sorting by cost alone keeps tied trails in their input order.
    trails.sort(key=lambda trail: trail[0])
    chosen = []
    total = 0
    for cost, a, b, line in trails:
        if union(parent, size, a, b):
            chosen.append(line)
            total += cost
            if len(chosen) == len(sites) - 1:
                break

    if len(chosen) != len(sites) - 1:
        print("Cannot connect all sites")
        return

    print("Trails to pave:")
    for line in chosen:
        print("  " + line)
    print("Total cost:", total)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as file:
            main(file)
    else:
        main(sys.stdin)
