# FileAI Tower of Hanoi Assignment

This repository contains my solution to the FileAI take-home assignment. Given
a state of a deterministic Tower of Hanoi solution, the program identifies the
peg on which all disks started and the number of moves used to reach that
state. It prints `impossible` when the state cannot occur from any starting
peg.

## Files

- `FileAI_Assignment.pdf` - the original assignment specification
- `A1Q2.in` - the provided sample input
- `A1Q2.py` - the completed Python solution

## Running the solution

Python 3 is required. From the repository directory, run:

```bash
python3 A1Q2.py < A1Q2.in
```

The expected sample output is:

```text
A 5
B 2
A 2
impossible
A 4
A 13
C 1245
B 31029
B 218220
C 301733
```

## Solution explanation

The program does not simulate the moves. Such a simulation could require up to
`2^n - 1` moves, which is impractical when `n` can be 64.

Instead, it uses the recursive structure of the optimal Tower of Hanoi
sequence. Consider the largest disk in a tower containing disks `1..n`:

1. The smaller tower `1..n-1` is moved from the starting peg to the auxiliary
   peg.
2. Disk `n` is moved from the starting peg to its destination.
3. The smaller tower is moved from the auxiliary peg to the destination.

Disk `n` therefore moves exactly once. Its current position identifies which
part of the sequence contains the supplied state:

- If disk `n` is on the starting peg, it has not moved, so the state is in the
  first half. Recursively inspect disks `1..n-1` with the same starting peg.
- If disk `n` is on its destination peg, its move and the preceding movement
  of the smaller tower account for `2^(n-1)` moves. Recursively inspect disks
  `1..n-1`, now starting from the auxiliary peg, and add that offset.
- If disk `n` is on the auxiliary peg, the state is unreachable for the
  assumed starting peg.

The smallest disk follows the fixed counterclockwise cycle `A -> C -> B -> A`.
Consequently, the largest disk's destination is counterclockwise from its
starting peg when `n` is odd and clockwise when `n` is even.

The algorithm tries `A`, `B`, and `C` as the initial peg. A result is accepted
only if its move count is in the required range `0..2^n - 2`. As required by
the specification, a state with all disks on one peg is interpreted as an
initial state and returns zero moves.

## Step-by-step approach

1. Parse the three comma-separated peg descriptions.
2. Build a lookup table mapping each disk number to its current peg.
3. Handle the special case in which all disks are on one peg.
4. For each possible initial peg, recursively examine disks from largest to
   smallest.
5. Use each disk's position to select the first half, select the second half
   and add its mathematical offset, or reject the state.
6. Return the first valid initial peg and move count; otherwise return
   `impossible`.

## Complexity analysis

For one assumed initial peg, the recursive function examines each disk once
and does constant work at every level:

```text
T(n) = T(n - 1) + O(1) = O(n)
```

There are only three possible starting pegs, so the total running time is
`O(3n) = O(n)`. Building the disk-position lookup also takes `O(n)` time.

The position lookup uses `O(n)` memory, and the recursion has at most `n`
stack frames, so the auxiliary space complexity is `O(n)`.

## Use of AI tools

I used OpenAI Codex/ChatGPT as a development assistant during this assignment.
It helped me:

- interpret the assignment and identify that simulating up to `2^n - 1` moves
  would be too slow;
- derive and explain the largest-disk recursive recurrence;
- review the implementation for boundary cases, including empty pegs, all
  disks on one peg, impossible states, and the allowed move-count range;
- organize this README and clearly state the time and space complexity; and
- run the supplied sample input to verify the output.

I reviewed the recursive reasoning, code, and complexity analysis and take
responsibility for the submitted solution.
