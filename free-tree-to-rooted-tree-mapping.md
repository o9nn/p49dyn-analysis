# The 11 Free Trees → 48 Rooted Trees Mapping
## Generating the Triadic Structure of Cosmos-System-6

**Date:** December 21, 2025  
**Version:** 1.1 (orbits and classification corrected; data from `tree_enumeration.py`)

---

## 1. Overview: The Generative Principle

The 48 rooted trees of A000081(7) are generated from the 11 free trees of A000055(7) through the **rooting operation**. Each free tree can be rooted at different nodes, but nodes that are equivalent under automorphism produce isomorphic rooted trees.

**The Formula:**
```
48 rooted trees = Σ (distinct rooting positions for each free tree)
                = Σ (number of automorphism orbits)
```

**The Triadic Classification:**
- **Objective (Secondness)**: 20 trees whose root has a leaf child (open)
- **Subjective (Firstness)**: 20 trees whose root has exactly one child (closed)
- **Coordination (Thirdness)**: 8 trees where neither holds (bridge)

---

## 2. The 11 Free Trees with 7 Nodes

### Tree Catalog

| ID | Name | Structure | Max Degree | Diameter | Rooted Variants |
|----|------|-----------|------------|----------|-----------------|
| T1 | Linear Chain | Path P₇ | 2 | 6 | 4 |
| T2 | End Branch | Near-linear | 3 | 5 | 6 |
| T3 | Mid Branch | Spider, arms 2,2,2 | 3 | 4 | 3 |
| T4 | Double Branch | Spider, arms 1,2,3 | 3 | 5 | 7 |
| T5 | Star-Tail | 4-star, two arms extended | 4 | 4 | 4 |
| T6 | Fork | 4-star with a 2-tail | 4 | 4 | 5 |
| T7 | Double Fork | Double-fork | 3 | 4 | 3 |
| T8 | Caterpillar | Caterpillar | 3 | 4 | 6 |
| T9 | Extended Star | 5-star, one arm extended | 5 | 3 | 4 |
| T10 | Double Star | Two adjacent hubs | 4 | 3 | 4 |
| T11 | 6-Star | Star S₆ | 6 | 2 | 2 |
| | | | | **Total:** | **48** |

---

## 3. Detailed Tree Analysis

### T1: Linear Chain (Path P₇)
```
0 — 1 — 2 — 3 — 4 — 5 — 6
```

**Automorphism:** Reflection (0↔6, 1↔5, 2↔4, 3 fixed); order 2

**Rooting Positions (4 orbits):**
| Orbit | Nodes | Classification |
|-------|-------|----------------|
| 1 | {0, 6} | Subjective |
| 2 | {1, 5} | Objective |
| 3 | {2, 4} | Coordination |
| 4 | {3} | Coordination |

**Generated Rooted Trees:** 4

---

### T2: End Branch
```
0 — 1 — 2 — 3 — 4 — 5
                |
                6
```

**Automorphism:** 5↔6; order 2

**Rooting Positions (6 orbits):**
| Orbit | Nodes | Classification |
|-------|-------|----------------|
| 1 | {0} | Subjective |
| 2 | {1} | Objective |
| 3 | {2} | Coordination |
| 4 | {3} | Coordination |
| 5 | {4} | Objective |
| 6 | {5, 6} | Subjective |

**Generated Rooted Trees:** 6

---

### T3: Mid Branch (Y-Extended)
```
0 — 1 — 2 — 3 — 4
        |
        5 — 6
```

**Automorphism:** Any permutation of the three equal arms; order 6

**Rooting Positions (3 orbits):**
| Orbit | Nodes | Classification |
|-------|-------|----------------|
| 1 | {0, 4, 6} | Subjective |
| 2 | {1, 3, 5} | Objective |
| 3 | {2} | Coordination |

**Generated Rooted Trees:** 3

---

### T4: Double Branch (Extended-Y)
```
0 — 1 — 2 — 3
        |
        4 — 5 — 6
```

**Automorphism:** Identity only. This is the only 7-node tree with no symmetry; order 1

**Rooting Positions (7 orbits):**
| Orbit | Nodes | Classification |
|-------|-------|----------------|
| 1 | {0} | Subjective |
| 2 | {1} | Objective |
| 3 | {2} | Objective |
| 4 | {3} | Subjective |
| 5 | {4} | Coordination |
| 6 | {5} | Objective |
| 7 | {6} | Subjective |

**Generated Rooted Trees:** 7

---

### T5: Star-Tail (3-Star with Extension)
```
        5
        |
0 — 1 — 2 — 3 — 4
        |
        6
```

**Automorphism:** 5↔6, and swapping the two long arms (0↔4 with 1↔3); order 4

**Rooting Positions (4 orbits):**
| Orbit | Nodes | Classification |
|-------|-------|----------------|
| 1 | {0, 4} | Subjective |
| 2 | {1, 3} | Objective |
| 3 | {2} | Objective |
| 4 | {5, 6} | Subjective |

**Generated Rooted Trees:** 4

---

### T6: Fork
```
    5
    |
0 — 1 — 2 — 3 — 4
    |
    6
```

**Automorphism:** Any permutation of 0, 5, 6; order 6

**Rooting Positions (5 orbits):**
| Orbit | Nodes | Classification |
|-------|-------|----------------|
| 1 | {0, 5, 6} | Subjective |
| 2 | {1} | Objective |
| 3 | {2} | Coordination |
| 4 | {3} | Objective |
| 5 | {4} | Subjective |

**Generated Rooted Trees:** 5

---

### T7: Double Fork
```
    0       4
     \     /
      1 — 3
     /     \
    6       5
```
(Actually: 0-1-2-3-4, 3-5, 1-6)

**Automorphism:** 0↔6, 4↔5, and swapping the two forks; order 8

**Rooting Positions (3 orbits):**
| Orbit | Nodes | Classification |
|-------|-------|----------------|
| 1 | {0, 4, 5, 6} | Subjective |
| 2 | {1, 3} | Objective |
| 3 | {2} | Coordination |

**Generated Rooted Trees:** 3

---

### T8: Caterpillar
```
4   5   6
|   |   |
0 — 1 — 2 — 3
```

**Automorphism:** 3↔6; order 2

**Rooting Positions (6 orbits):**
| Orbit | Nodes | Classification |
|-------|-------|----------------|
| 1 | {0} | Objective |
| 2 | {1} | Objective |
| 3 | {2} | Objective |
| 4 | {3, 6} | Subjective |
| 5 | {4} | Subjective |
| 6 | {5} | Subjective |

**Generated Rooted Trees:** 6

---

### T9: Extended Star
```
    2
    |
6 — 1 — 3
    |\
    0 4 — 5
```

**Automorphism:** Any permutation of 0, 2, 3, 6; order 24

**Rooting Positions (4 orbits):**
| Orbit | Nodes | Classification |
|-------|-------|----------------|
| 1 | {0, 2, 3, 6} | Subjective |
| 2 | {1} | Objective |
| 3 | {4} | Objective |
| 4 | {5} | Subjective |

**Generated Rooted Trees:** 4

---

### T10: Double Star
```
1       5
 \     /
2 — 0 — 4
 /     \
3       6
```
(Edges: 0-1, 0-2, 0-3, 0-4, 4-5, 4-6)

**Automorphism:** Any permutation of 1, 2, 3, and 5↔6; order 12

**Rooting Positions (4 orbits):**
| Orbit | Nodes | Classification |
|-------|-------|----------------|
| 1 | {0} | Objective |
| 2 | {1, 2, 3} | Subjective |
| 3 | {4} | Objective |
| 4 | {5, 6} | Subjective |

**Generated Rooted Trees:** 4

---

### T11: 6-Star (S₆)
```
    1   2
     \ /
  6 — 0 — 3
     / \
    5   4
```

**Automorphism:** Any permutation of the outer nodes (S₆); order 720

**Rooting Positions (2 orbits):**
| Orbit | Nodes | Classification |
|-------|-------|----------------|
| 1 | {0} | Objective |
| 2 | {1, 2, 3, 4, 5, 6} | Subjective |

**Generated Rooted Trees:** 2

---

## 4. The Triadic Distribution

### Summary by Classification

| Classification | Count | Percentage | ISR Category |
|----------------|-------|------------|--------------|
| **Objective** | 20 | 41.7% | Secondness |
| **Subjective** | 20 | 41.7% | Firstness |
| **Coordination** | 8 | 16.6% | Thirdness |
| **Total** | **48** | 100% | |

### The 20 Objective Trees (Secondness)

Objective trees are characterized by:
- **A leaf child at the root**: the root sits next to a tip of the free tree
- **System-5 plus one**: remove that leaf and one of the 20 System-5 trees remains

These correspond to the **efflux** mode in Campbell's system—the objective, third-person, ontological aspect.

**Source Free Trees** (orbits used as root):

- T1: {1, 5} — 1 tree
- T2: {1}, {4} — 2 trees
- T3: {1, 3, 5} — 1 tree
- T4: {1}, {2}, {5} — 3 trees
- T5: {1, 3}, {2} — 2 trees
- T6: {1}, {3} — 2 trees
- T7: {1, 3} — 1 tree
- T8: {0}, {1}, {2} — 3 trees
- T9: {1}, {4} — 2 trees
- T10: {0}, {4} — 2 trees
- T11: {0} — 1 tree

### The 20 Subjective Trees (Firstness)

Subjective trees are characterized by:
- **One child at the root**: the root is itself a tip of the free tree
- **System-5 enclosed**: remove the root and one of the 20 System-5 trees remains

These correspond to the **reflux** mode—the subjective, first-person, epistemological aspect.

**Source Free Trees** (orbits used as root):

- T1: {0, 6} — 1 tree
- T2: {0}, {5, 6} — 2 trees
- T3: {0, 4, 6} — 1 tree
- T4: {0}, {3}, {6} — 3 trees
- T5: {0, 4}, {5, 6} — 2 trees
- T6: {0, 5, 6}, {4} — 2 trees
- T7: {0, 4, 5, 6} — 1 tree
- T8: {3, 6}, {4}, {5} — 3 trees
- T9: {0, 2, 3, 6}, {5} — 2 trees
- T10: {1, 2, 3}, {5, 6} — 2 trees
- T11: {1, 2, 3, 4, 5, 6} — 1 tree

### The 8 Coordination Trees (Thirdness)

Coordination trees are characterized by:
- **Two or more children, none a leaf**: the root is neither a tip nor next to one
- **Not from System-5**: neither operation above produces them

These correspond to the **coordination** patterns—the methodological bridges between objective and subjective.

**Source Free Trees** (orbits used as root):

- T1: {2, 4}, {3} — 2 trees
- T2: {2}, {3} — 2 trees
- T3: {2} — 1 tree
- T4: {4} — 1 tree
- T6: {2} — 1 tree
- T7: {2} — 1 tree

---

## 5. The Rooting Operation as Triadic Generator

### 5.1 The Mathematical Principle

The rooting operation transforms a **free tree** (undirected, no distinguished node) into a **rooted tree** (directed, with root). This operation:

1. **Selects a perspective**: Choosing a root is choosing a viewpoint
2. **Induces direction**: All edges point away from root (or toward)
3. **Creates hierarchy**: Depth levels emerge from the root

### 5.2 The Triadic Interpretation

| Rooting Position | Tree Character | ISR Category | Cosmos Mode |
|------------------|----------------|--------------|-------------|
| At a leaf | Root has one child (closed) | Firstness | Subjective |
| Next to a leaf | Root has a leaf child (open) | Secondness | Objective |
| Anywhere else | Joins larger parts (bridge) | Thirdness | Coordination |

### 5.3 The Generation Formula

For each free tree F with automorphism group Aut(F):

```
Rooted trees from F = number of automorphism orbits of its nodes
                    = average number of nodes fixed by an element of Aut(F)   (Burnside)
```

The 11 free trees generate exactly 48 rooted trees because:

```
4 + 6 + 3 + 7 + 4 + 5 + 3 + 6 + 4 + 4 + 2 = 48
```

---

## 6. Mapping to Pattern Dynamics

### 6.1 The (1 + 6)² Expansion

The algebraic generation:
```
(1 + 6)² = 1 + 6 + 6 + 36 = 1 + 12 + 36
```

Maps to the combinatorial generation:
```
11 free trees → 48 rooted trees
```

Where:
- **1**: The Source × Source (Void) = the rooting operation itself
- **6 + 6 - 1 = 11**: The generator patterns (free trees)
- **48**: The generated patterns (rooted trees)

### 6.2 The 6 First-Order Patterns as Generators

The 6 first-order patterns (Rhythm, Polarity, Structure, Exchange, Creativity, Dynamics) correspond to 6 fundamental tree structures:

| Pattern | Tree Structure | Characteristic |
|---------|---------------|----------------|
| Rhythm | Linear (T1) | Sequential, temporal |
| Polarity | Branched (T2, T3) | Dual, oppositional |
| Structure | Star (T11) | Hierarchical, spatial |
| Exchange | Fork (T6) | Reciprocal, relational |
| Creativity | Extended (T9) | Emergent, generative |
| Dynamics | Complex (T7, T8, T10) | Systemic, processual |

### 6.3 The Additional 5 Generators

The remaining 5 free trees (11 - 6 = 5) represent **composite patterns**:
- T4: Polarity × Structure
- T5: Structure × Rhythm
- T7: Exchange × Polarity
- T8: Rhythm × Exchange
- T10: Creativity × Structure

These emerge at the second-order level, contributing to the 42 second-order patterns.

---

## 7. The Complete Mapping Table

### Free Tree → Rooted Trees → Classification

| Free Tree | Rooted Trees | Objective | Subjective | Coordination |
|-----------|--------------|-----------|------------|--------------|
| T1 (Linear Chain) | 4 | 1 | 1 | 2 |
| T2 (End Branch) | 6 | 2 | 2 | 2 |
| T3 (Mid Branch) | 3 | 1 | 1 | 1 |
| T4 (Double Branch) | 7 | 3 | 3 | 1 |
| T5 (Star-Tail) | 4 | 2 | 2 | 0 |
| T6 (Fork) | 5 | 2 | 2 | 1 |
| T7 (Double Fork) | 3 | 1 | 1 | 1 |
| T8 (Caterpillar) | 6 | 3 | 3 | 0 |
| T9 (Extended Star) | 4 | 2 | 2 | 0 |
| T10 (Double Star) | 4 | 2 | 2 | 0 |
| T11 (6-Star) | 2 | 1 | 1 | 0 |
| **Total** | **48** | **20** | **20** | **8** |

*Each free tree gives equal numbers of Objective and Subjective trees. The counts are exact; pairing open/closed with Objective/Subjective is an interpretation.*

---

## 8. Conclusion: The Unified Generative Principle

The mapping from 11 free trees to 48 rooted trees reveals the **unified generative principle** underlying Cosmos-System-6:

1. **Free trees** represent the **undifferentiated potential** (the 11 generator patterns)
2. **Rooting** represents the **act of perspective-taking** (choosing objective, subjective, or coordination mode)
3. **Rooted trees** represent the **actualized cognitive configurations** (the 48 terms)

The triadic distribution (20 + 20 + 8) emerges naturally from:
- The geometry of tree structures
- The symmetry of automorphism groups
- The position of rooting points

This is not imposed—it is **mathematically necessary**. The same principle that generates the 48 rooted trees from 11 free trees generates the 48 cognitive terms of System-6 from the 11 generator patterns (6 first-order + 5 composite).

**The +1 that makes 48 into 49** is the **rooting operation itself**—the Source × Source, the Void, the Global Telemetry Shell—the invariant context that makes all differentiation possible.
