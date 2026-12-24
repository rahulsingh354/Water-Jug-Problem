"""Water Jug Problem solved with state space search (BFS and DFS).

State: (a, b) = litres currently in Jug A and Jug B.
"""
from collections import deque
from math import gcd


def successors(state, cap_a, cap_b):
    """Yield (action, next_state) for every move that changes the state."""
    a, b = state
    a_to_b = min(a, cap_b - b)
    b_to_a = min(b, cap_a - a)
    moves = [
        ("Fill A", (cap_a, b)),
        ("Fill B", (a, cap_b)),
        ("Empty A", (0, b)),
        ("Empty B", (a, 0)),
        ("Pour A -> B", (a - a_to_b, b + a_to_b)),
        ("Pour B -> A", (a + b_to_a, b - b_to_a)),
    ]
    for action, nxt in moves:
        if nxt != state:
            yield action, nxt


def search(cap_a, cap_b, target, method="bfs", start=(0, 0)):
    """Return (path, states_expanded). path is None if there is no solution."""
    frontier = deque([start])
    parent = {start: None}          # state -> (previous_state, action)
    expanded = 0

    while frontier:
        # BFS takes the oldest state (queue), DFS the newest (stack)
        state = frontier.popleft() if method == "bfs" else frontier.pop()
        expanded += 1

        if target in state:         # goal: either jug holds the target
            path = []
            while parent[state]:
                previous, action = parent[state]
                path.append((action, state))
                state = previous
            path.append(("Start", start))
            return path[::-1], expanded

        for action, nxt in successors(state, cap_a, cap_b):
            if nxt not in parent:   # skip visited states
                parent[nxt] = (state, action)
                frontier.append(nxt)

    return None, expanded


def is_solvable(cap_a, cap_b, target):
    if target == 0:
        return True
    return target <= max(cap_a, cap_b) and target % gcd(cap_a, cap_b) == 0


def show(method, path, expanded):
    print(f"\n=== {method.upper()} ===")
    print(f"{'Step':<6}{'Action':<14}(A, B)")
    for step, (action, state) in enumerate(path):
        print(f"{step:<6}{action:<14}{state}")
    print(f"Moves: {len(path) - 1} | States expanded: {expanded}")


def read_int(prompt, minimum):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f"Enter a whole number >= {minimum}.")


def main():
    print("Water Jug Problem")
    cap_a = read_int("Capacity of Jug A: ", 1)
    cap_b = read_int("Capacity of Jug B: ", 1)
    target = read_int("Target quantity: ", 0)

    a = read_int("Starting water in Jug A (0 = empty): ", 0)
    b = read_int("Starting water in Jug B (0 = empty): ", 0)
    if a > cap_a or b > cap_b:
        print("Starting water cannot exceed the jug capacity.")
        return
    start = (a, b)

    # The gcd rule below applies to an empty start; otherwise let search decide
    if start == (0, 0) and not is_solvable(cap_a, cap_b, target):
        print("No solution: the target must fit in a jug and be a "
              f"multiple of gcd = {gcd(cap_a, cap_b)}.")
        return

    for method in ("bfs", "dfs"):
        path, expanded = search(cap_a, cap_b, target, method, start)
        if path is None:
            print(f"{method.upper()}: no solution.")
        else:
            show(method, path, expanded)


if __name__ == "__main__":
    main()
