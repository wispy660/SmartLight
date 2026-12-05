# SmartLight

A Python-based T-junction traffic light simulator that manages three lanes in a T-junction (`A`, `B`, and `C`) using nested dictionary queues. Instead of relying solely on a fixed timer, the system evaluates real-time lane congestion, emergency vehicles, and roadblocks (like crashes) to decide which lane gets the green light next.

The program runs interactively in the terminal. You start by configuring the intersection—setting the number of cars, moving vehicles between lanes, and flagging any police cars, ambulances, or crashes-before handing control over to the automated traffic algorithms and an optional performance benchmark.

## How It Works

* **Interactive Setup:** Evenly distributes cars across lanes `A`, `B`, and `C`, with options to manually move cars, add priority vehicles (`police` or `ambulance`), and flag lane crashes.

* **Algorithm B (Dynamic Priority and Equilibrium):** Calculates a Chaos Score for each lane (`+100` ambulance, `+80` police, `+1` per waiting car, `-999` crash). It always gives the green light to the highest-scoring lane—clearing emergency vehicles first and up to 3 cars per turn into the other lanes' exit (`opp`) queues—until total active chaos drops below `15`.

* **Algorithm A (Standard Traffic Cycle):** Takes over once congestion is low, cycling green lights in a fixed `A -> B -> C` order (clearing 2 cars per turn) while skipping any crashed lane.

* **Benchmark:** Uses Python's `timeit` module to compare the execution speed of both algorithms over 10 runs on a standardized 90-car intersection (30 cars per lane) with sleep timers disabled.

## Running the Program

Requires Python 3 (uses these standard libraries: `random`, `time`, and `timeit`).

Instructions are given once the program is run.

```
python SmartLight.py

```



