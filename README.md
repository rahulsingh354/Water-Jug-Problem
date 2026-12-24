# Water Jug Problem: State Space Search

**Run:** `python water_jug.py` (Python 3.6+, no extra libraries)

## Problem formulation
- **State:** (a, b), the water in Jug A and Jug B
- **Initial state:** (0, 0)
- **Goal test:** a == target or b == target
- **Actions:** fill A/B, empty A/B, pour A to B, pour B to A
- **Path cost:** 1 per move

## BFS vs DFS
| | BFS | DFS |
|---|---|---|
| Frontier | Queue (FIFO) | Stack (LIFO) |
| Fewest moves guaranteed | Yes | No |
| Complete here (finite states, visited set) | Yes | Yes |

Both take O(m * n) time and space for capacities m and n, since there are at most (m+1)(n+1) states.

## Solvability
A positive target is reachable only if it is at most the larger capacity and divisible by gcd(m, n).

## Starting water
The jugs may start partly filled. The gcd rule above assumes an empty start.

Background: Wikipedia, "Water pouring puzzle".
