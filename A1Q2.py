import sys


def tower_hanoi(n, state):
    """Recover the initial peg and move number for a Hanoi state.

    The deterministic solution is examined from the largest disk downwards.
    For each disk, its location tells us whether the sequence is before or
    after that disk's single move.  A disk on the third peg makes the state
    unreachable for the assumed starting peg.
    """
    peg_names = "ABC"
    position = [0] * (n + 1)

    for peg, disks in enumerate(state):
        for disk in disks:
            position[disk] = peg

    # The specification treats a state with all disks on one peg as an
    # initial state, even though it can also be a completed Hanoi solution.
    for peg, disks in enumerate(state):
        if len(disks) == n:
            return f"{peg_names[peg]} 0"

    def recover_moves(disk, start):
        """Return the move number, or None when the state is unreachable."""
        if disk == 0:
            return 0

        # Disk 1 follows A -> C -> B -> A.  In the recursive solution, the
        # largest disk moves counterclockwise for odd n and clockwise for
        # even n.
        if disk % 2 == 1:
            destination = (start - 1) % 3
        else:
            destination = (start + 1) % 3
        auxiliary = 3 - start - destination

        if position[disk] == start:
            # This disk has not moved: we are in the first half.
            return recover_moves(disk - 1, start)

        if position[disk] == destination:
            # This disk has moved.  Moving the smaller tower and then this
            # disk accounts for exactly 2 ** (disk - 1) moves.
            remaining_moves = recover_moves(disk - 1, auxiliary)
            if remaining_moves is None:
                return None
            return (1 << (disk - 1)) + remaining_moves

        # The largest disk never occupies the auxiliary peg.
        return None

    for start in range(3):
        moves = recover_moves(n, start)
        if moves is not None and moves <= (1 << n) - 2:
            return f"{peg_names[start]} {moves}"

    return "impossible"


def main():
    num_case = int(sys.stdin.readline())
    for _ in range(num_case):
        state = [
            [int(token) for token in peg.split()]
            for peg in sys.stdin.readline().split(",")
        ]
        n = sum(len(peg) for peg in state)
        print(tower_hanoi(n, state))


if __name__ == "__main__":
    main()
