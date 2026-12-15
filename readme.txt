CS526 Final

Run these commands from the Final folder with Python 3. The screenshots
folder has one PNG for each input file.


Problem 1 - The Longest Ski Run

Each cell is a vertex with a one-way edge to every lower neighbor.
I check all eight directions in the grid, including the diagonals.

I sort a list of (height, row, column) from lowest to highest. That way,
when I get to a cell, the steps table already has the longest run from
each lower neighbor. I add one move to the best of those runs. If I
can't go downhill, I record zero. The largest number in the table is
the answer.

python3 ski.py ski-inputs/ski_input1.txt
python3 ski.py ski-inputs/ski_input2.txt
python3 ski.py ski-inputs/ski_input3.txt
python3 ski.py ski-inputs/ski_input4.txt
python3 ski.py ski-inputs/ski_input5.txt
python3 ski.py ski-inputs/ski_input6.txt
python3 ski.py ski-inputs/ski_input7.txt
python3 ski.py ski-inputs/ski_input8.txt


Problem 2 - Save the Village from Flooding

Each turn I add the new cracks and fix the largest one that's open.
Suppose I fixed a smaller crack now and a larger one later. Since both
grow at the same rate, switching those two repairs lets in less water
each turn until both are fixed. After that, the same cracks are open
either way.

I store start - size in a min-heap. At time t, the current size is
t - (start - size), so the smallest entry gives me the largest crack.
I subtract that crack's size from the total flow before updating the
water level and checking for flooding.

I account for growth by adding the number of open cracks to the flow
once per turn. When the heap is empty, I subtract the drainage for the
whole gap at once. In flood_11.txt, this lets me jump from the first
repair to time 987654321.

python3 flood.py flood_inputs/flood_1.txt
python3 flood.py flood_inputs/flood_2.txt
python3 flood.py flood_inputs/flood_3.txt
python3 flood.py flood_inputs/flood_4.txt
python3 flood.py flood_inputs/flood_5.txt
python3 flood.py flood_inputs/flood_6.txt
python3 flood.py flood_inputs/flood_7.txt
python3 flood.py flood_inputs/flood_8.txt
python3 flood.py flood_inputs/flood_9.txt
python3 flood.py flood_inputs/flood_10.txt
python3 flood.py flood_inputs/flood_11.txt
python3 flood.py flood_inputs/flood_12.txt


Problem 3 - Paving the Park Trails Using Kruskal's Algorithm

I sort the trails by cost, cheapest first. Ties stay in input order.

In my union-find, each site starts as its own parent. The find function
follows the parent links to the root. If two sites have the same root,
there's already a path between them, so adding the trail would create a
cycle. For example, in park_input3.txt I skip South North because South
and North are already connected through East.

If the roots differ, I keep the trail and link the smaller group to the
larger one. Each accepted trail reduces the number of groups by one.
For n sites, I stop at n - 1 trails. If I run out before then, the park
can't be fully connected.

python3 kruskal.py park_resources/park_input1.txt
python3 kruskal.py park_resources/park_input2.txt
python3 kruskal.py park_resources/park_input3.txt
python3 kruskal.py park_resources/park_input4.txt
python3 kruskal.py park_resources/park_input5.txt
python3 kruskal.py park_resources/park_input6.txt
python3 kruskal.py park_resources/park_input7.txt
python3 kruskal.py park_resources/park_input8.txt
