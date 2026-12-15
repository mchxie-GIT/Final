import sys


def longest_run(mountain, rows, cols):
    cells = []
    for row in range(rows):
        for col in range(cols):
            cells.append((mountain[row][col], row, col))

    # Work from low to high so each downhill neighbor is already done.
    cells.sort()
    steps = [[0] * cols for row in range(rows)]
    directions = [(-1, -1), (-1, 0), (-1, 1),
                  (0, -1),           (0, 1),
                  (1, -1),  (1, 0),  (1, 1)]
    longest = 0

    for height, row, col in cells:
        best = 0
        for dr, dc in directions:
            r = row + dr
            c = col + dc
            if 0 <= r < rows and 0 <= c < cols:
                if mountain[r][c] < height:
                    best = max(best, 1 + steps[r][c])

        steps[row][col] = best
        longest = max(longest, best)

    return longest


def main(file):
    rows = int(file.readline())
    cols = int(file.readline())
    mountain = []
    for row in range(rows):
        mountain.append(list(map(int, file.readline().split())))

    print(longest_run(mountain, rows, cols))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as file:
            main(file)
    else:
        main(sys.stdin)
