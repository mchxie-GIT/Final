import heapq
import sys


def main(file):
    unread = int(file.readline())
    threshold = int(file.readline())
    drain = int(file.readline())

    cracks = []
    time = 0
    flow = 0
    water = 0
    peak = 0

    if unread > 0:
        start, size = map(int, file.readline().split())

    while unread > 0 or cracks:
        # With no open cracks, only drainage happens before the next arrival.
        if not cracks and time < start:
            water = max(0, water - (start - time) * drain)
            time = start

        while unread > 0 and start == time:
            # A crack's size at time t is t - (start - size).
            heapq.heappush(cracks, start - size)
            flow += size
            unread -= 1
            if unread > 0:
                start, size = map(int, file.readline().split())

        largest = time - heapq.heappop(cracks)
        flow -= largest
        water = max(0, water + flow - drain)
        if water >= threshold:
            print("FLOOD")
            print(time)
            print(water)
            return

        peak = max(peak, water)
        flow += len(cracks)  # Each open crack grows by one.
        time += 1

    print("SAFE")
    print(peak)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as file:
            main(file)
    else:
        main(sys.stdin)
