# FileAI Take-Home Assignment - Tower of Hanoi

My solution to the FileAI Tower of Hanoi question. Given a snapshot of disks sitting on three pegs, the program figures out which peg the disks started on
and how many moves it took to get to that snapshot, following the standard
"disk 1 cycles A->C->B" solving strategy. If the snapshot can't be reached
from any starting peg, it prints `impossible`.

## Files

- `FileAI_Assignment.pdf` - the assignment sheet
- `A1Q2.in` - sample input given in the assignment
- `A1Q2.py` - my solution

## Running it

```bash
python3 A1Q2.py < A1Q2.in
```

Should print:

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

which matches the sample output in the PDF.

## How I approached it

Simulating the moves was the obvious first idea, but with up to 64 disks
that's up to 2^64 - 1 moves, so that's out - the assignment hint says as
much too. The trick is that you don't need every move, just the largest
disk's position tells you almost everything.

Here's the key observation: in the optimal solution for n disks, the biggest
disk moves exactly once, right in the middle of the whole sequence. Before
that move, you're really just watching the (n-1)-disk sub-problem play out on
the starting peg. After that move, you're watching the same (n-1)-disk
sub-problem play out again, just relocated to a different peg. So:

- If disk n is still sitting on the assumed starting peg, it hasn't moved
  yet - recurse into disks 1..n-1 with the same starting peg, no moves to
  add.
- If disk n is on the peg it's supposed to end up on, it has already made
  its one move, and moving the (n-1) tower out of the way first cost exactly
  2^(n-1) moves. Recurse into disks 1..n-1, but now starting from the
  auxiliary peg, and add 2^(n-1) to whatever that recursion returns.
- If disk n is on the third peg (the auxiliary), that's not a position the
  biggest disk should ever be in for this starting peg - reject it.

Which peg is "the destination" for a given disk depends only on parity,
because disk 1 always cycles A -> C -> B -> A. That means every disk's
destination is one step counterclockwise from its start peg when the disk
number is odd, and one step clockwise when it's even.

Since we don't know the true starting peg ahead of time, the code just tries
all three (A, B, C) and keeps whichever one produces a valid move count
(0 to 2^n - 2). At most one should work; if none do, it's `impossible`.

The all-disks-on-one-peg case is called out separately per the assignment,
since it's ambiguous whether that's an initial or final state - I treat it
as initial (0 moves), matching the spec.

## Step by step

1. Read the state and split it into which peg each disk number is on.
2. Check if everything's on one peg - if so, that's the initial state, 0
   moves, done.
3. Otherwise, for each of the three candidate starting pegs, recursively walk
   down from disk n to disk 1, using the largest-disk-moves-once logic above
   to either descend into the first half, descend into the second half plus
   an offset, or bail out as impossible.
4. Take whichever starting peg gave a valid answer in the range
   [0, 2^n - 2]. If none did, print `impossible`.

## Complexity

For a single candidate starting peg, the recursion touches each disk exactly
once and does O(1) work per disk (a comparison, maybe a shift and an add), so
that's O(n). We repeat this for 3 candidate pegs, so O(3n) = O(n) overall.
Building the disk -> peg lookup at the start is also O(n). So total time is
O(n), which is the best you could hope for since you at least have to read
all n disk positions.

Space-wise, the lookup table is O(n), and the recursion goes n levels deep,
so O(n) auxiliary space as well (could be made O(1) extra by converting to a
loop, but n <= 64 makes that unnecessary).

## AI tool usage

I used ChatGPT while working through this. Roughly what it helped with:

- Confirming my instinct that simulating 2^n moves wouldn't work for n up to
  64, and talking through why looking at just the largest disk's position is
  enough to pin down the state.
- Double-checking edge cases I might've missed - empty pegs in the input,
  the all-on-one-peg special case, and what the valid move-count range
  should be.
- Proofreading this README.

I worked through the recursion and the parity argument myself and traced it
by hand against the sample input before trusting it; the code and the
reasoning behind it are mine.
