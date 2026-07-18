import sys


def tower_hanoi(n, state):
    peg_names = "ABC"
    position = [0] * (n + 1)

    for peg, disks in enumerate(state):
        for disk in disks:
            position[disk] = peg

    for peg, disks in enumerate(state):
        if len(disks) == n:
            return f"{peg_names[peg]} 0"

    def recover_moves(disk, start):
        if disk == 0:
            return 0


        if disk % 2 == 1:
            destination = (start - 1) % 3
        else:
            destination = (start + 1) % 3
        auxiliary = 3 - start - destination

        if position[disk] == start:
            return recover_moves(disk - 1, start)

        if position[disk] == destination:
            remaining_moves = recover_moves(disk - 1, auxiliary)
            if remaining_moves is None:
                return None
            return (1 << (disk - 1)) + remaining_moves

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
