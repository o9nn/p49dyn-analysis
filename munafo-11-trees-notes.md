# Notes from Munafo's Page: The 11 Free Trees with 7 Nodes

## Source
URL: https://mrob.com/pub/seq/a005646.html#trees

## Key Finding: Relation to Tree Graphs

The rightmost term in each row of Franklin's Triangle forms sequence A000055, which counts unlabeled free (unrooted) trees:
- 1, 1, 1, 2, 3, 6, **11**, 23, 47, 106, 235, 551, 1301, 3159, 7741, ...

For N=7, there are exactly **11 free trees**.

## The 11 Free Trees for N=7 (from Munafo's diagrams)

Based on the classification patterns shown:

### Tree 1: Linear chain (path P7)
```
a-b-c-d-e-f-g (all in a line)
```
Pattern: (1-2-5-a-15-2a) - 5 rows

### Tree 2: Near-linear with end branch
```
f-d-b-a-c-e-g with branching
```
Pattern: (1-2-4-9-16-29)

### Tree 3: Y-extended
```
e---b---a with branches
```
Pattern: (1-2-4-8-13-2c)

### Tree 4: Fork structure
```
g-0-c-4-a-5-b-1-f
```
Pattern: (1-2-4-8-11-22)

### Tree 5: Double fork
```
g-0-c-4-a-5-b-1-f variant
```
Pattern: (1-2-4-8-11-26)

### Tree 6: Extended star
```
g-0-b-5-a-2-e
```
Pattern: (1-2-4-8-10-21)

### Tree 7: Caterpillar
```
b-5-a-3-d
```
Pattern: (1-2-4-8-10-23)

### Tree 8: Near-binary
```
g-0-a-3-d
```
Pattern: (1-2-4-8-10-20)

### Tree 9-11: Star variants and complex structures

## Key Insight from Munafo

"A clearer image of the trees themselves (without the labels) can be seen here. Note that these labels are arbitrary and sometimes interchangeable."

"Some patterns can be seen: any row that has only one * in it corresponds to an edge that has just one node at one end and the rest of the tree attached to its other end."

"Some higher-level patterns: when the tree is a star graph, the grid is a single diagonal line; when the tree is nonbranching, the grid is an empty triangle plus an equal-sized triangle filled with a checkerboard pattern."

## Connection to Rooted Trees

Each free tree can be rooted at different nodes to produce distinct rooted trees.
The number of distinct rooted trees from a free tree = number of automorphism orbits.

For the 11 free trees with 7 nodes:
- Total rooted trees generated = 48 (A000081(7) = 48)
- This matches Campbell's System-6 term count exactly
