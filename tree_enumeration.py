#!/usr/bin/env python3
"""
Enumerate the 11 free trees with 7 nodes (A000055(7))
and map them to the 48 rooted trees (A000081(7))
showing the triadic structure of System-6.
"""

from collections import defaultdict
import json
from pathlib import Path

# The 11 free trees with 7 nodes, represented as edge lists
# Each tree is labeled by its structure type

FREE_TREES_7 = {
    # Tree 1: Linear chain (path graph P7)
    # o-o-o-o-o-o-o
    "T1_linear": {
        "edges": [(0,1), (1,2), (2,3), (3,4), (4,5), (5,6)],
        "description": "Linear chain (path P7)",
        "max_degree": 2,
        "diameter": 6,
        "structure": "chain"
    },
    
    # Tree 2: One branch at end
    # o-o-o-o-o-o
    #           |
    #           o
    "T2_end_branch": {
        "edges": [(0,1), (1,2), (2,3), (3,4), (4,5), (4,6)],
        "description": "Chain with one branch at position 4",
        "max_degree": 3,
        "diameter": 5,
        "structure": "near-linear"
    },
    
    # Tree 3: One branch in middle
    # o-o-o-o-o
    #     |
    #     o-o
    "T3_mid_branch": {
        "edges": [(0,1), (1,2), (2,3), (3,4), (2,5), (5,6)],
        "description": "Three arms of length 2 (spider 2,2,2)",
        "max_degree": 3,
        "diameter": 4,
        "structure": "Y-extended"
    },
    
    # Tree 4: Two branches same node
    # o-o-o-o
    #     |
    #     o
    #     |
    #     o-o
    "T4_double_branch": {
        "edges": [(0,1), (1,2), (2,3), (2,4), (4,5), (5,6)],
        "description": "Three arms of length 1, 2, 3 (spider 1,2,3)",
        "max_degree": 3,
        "diameter": 5,
        "structure": "extended-Y"
    },
    
    # Tree 5: Star with tail
    #     o
    #     |
    # o-o-o-o-o
    #     |
    #     o
    "T5_star_tail": {
        "edges": [(0,1), (1,2), (2,3), (3,4), (2,5), (2,6)],
        "description": "4-star with two arms extended",
        "max_degree": 4,
        "diameter": 4,
        "structure": "star-chain"
    },
    
    # Tree 6: Fork
    # o-o
    #   |
    # o-o-o-o
    #   |
    # o
    "T6_fork": {
        "edges": [(0,1), (1,2), (2,3), (3,4), (1,5), (1,6)],
        "description": "Fork structure",
        "max_degree": 4,
        "diameter": 4,
        "structure": "fork"
    },
    
    # Tree 7: Double fork
    # o   o
    #  \ /
    #   o
    #   |
    #   o
    #  / \
    # o   o-o
    "T7_double_fork": {
        "edges": [(0,1), (1,2), (2,3), (3,4), (3,5), (1,6)],
        "description": "Two forks connected",
        "max_degree": 3,
        "diameter": 4,
        "structure": "double-fork"
    },
    
    # Tree 8: Caterpillar
    # o o o
    # | | |
    # o-o-o-o
    "T8_caterpillar": {
        "edges": [(0,1), (1,2), (2,3), (0,4), (1,5), (2,6)],
        "description": "Caterpillar with 3 legs",
        "max_degree": 3,
        "diameter": 4,
        "structure": "caterpillar"
    },
    
    # Tree 9: 5-star with one arm extended
    #   2 3
    #   |/
    # 0-1-4-5
    #   |
    #   6
    "T9_extended_star": {
        "edges": [(0,1), (1,2), (1,3), (1,4), (4,5), (1,6)],
        "description": "5-star with one extension",
        "max_degree": 5,
        "diameter": 3,
        "structure": "extended-star"
    },
    
    # Tree 10: Double star (two adjacent hubs)
    # 1       5
    #  \     /
    # 2-0---4
    #  /     \
    # 3       6
    "T10_double_star": {
        "edges": [(0,1), (0,2), (0,3), (0,4), (4,5), (4,6)],
        "description": "Two adjacent hubs with 3 and 2 leaves",
        "max_degree": 4,
        "diameter": 3,
        "structure": "double-star"
    },
    
    # Tree 11: 6-star (maximum branching)
    #   o o
    #    \|
    # o-o-o-o
    #    /|
    #   o o
    "T11_6star": {
        "edges": [(0,1), (0,2), (0,3), (0,4), (0,5), (0,6)],
        "description": "6-star (central hub)",
        "max_degree": 6,
        "diameter": 2,
        "structure": "star"
    }
}

def get_node_degrees(edges, n=7):
    """Calculate degree of each node."""
    degrees = defaultdict(int)
    for u, v in edges:
        degrees[u] += 1
        degrees[v] += 1
    return dict(degrees)

def canonical_form(edges, root, parent=None):
    """Nested-tuple form of the tree seen from root; equal iff isomorphic."""
    neighbors = [v if u == root else u for u, v in edges if root in (u, v)]
    return tuple(sorted(canonical_form(edges, nb, root) for nb in neighbors if nb != parent))

def get_automorphism_orbits(edges, n=7):
    """
    Group nodes that are equivalent under automorphism.
    
    Two nodes are equivalent exactly when rooting the tree at either one
    gives the same rooted tree, so nodes are grouped by canonical form.
    """
    orbits = defaultdict(list)
    for node in range(n):
        orbits[canonical_form(edges, node)].append(node)
    return list(orbits.values())

def count_rooted_trees_from_free(tree_data):
    """
    Count how many distinct rooted trees can be generated
    by rooting a free tree at different nodes.
    
    Returns: number of distinct rooted trees (= number of automorphism orbits)
    """
    orbits = get_automorphism_orbits(tree_data["edges"])
    return len(orbits), orbits

def classify_rooted_tree(root_node, edges, n=7):
    """
    Classify a rooted tree by what is attached to its root.
    
    - Objective (Secondness), open: the root has a leaf child
    - Subjective (Firstness), closed: the root has exactly one child
    - Coordination (Thirdness), bridge: neither
    
    For n=7 this splits the 48 trees exactly 20/20/8.
    """
    degrees = get_node_degrees(edges, n)
    children = [v if u == root_node else u for u, v in edges if root_node in (u, v)]
    if any(degrees[child] == 1 for child in children):
        return "objective"
    if len(children) == 1:
        return "subjective"
    return "coordination"

def analyze_all_trees():
    """Analyze all 11 free trees and their rooted variants."""
    results = {
        "free_trees": {},
        "rooted_trees": [],
        "summary": {
            "total_free": 0,
            "total_rooted": 0,
            "objective": 0,
            "subjective": 0,
            "coordination": 0
        }
    }
    
    total_rooted = 0
    
    for tree_name, tree_data in FREE_TREES_7.items():
        num_rooted, orbits = count_rooted_trees_from_free(tree_data)
        
        results["free_trees"][tree_name] = {
            "description": tree_data["description"],
            "structure": tree_data["structure"],
            "max_degree": tree_data["max_degree"],
            "diameter": tree_data["diameter"],
            "num_rooted_variants": num_rooted,
            "automorphism_orbits": orbits
        }
        
        # Generate each rooted variant
        for orbit_idx, orbit in enumerate(orbits):
            root_node = orbit[0]  # Representative of the orbit
            classification = classify_rooted_tree(root_node, tree_data["edges"])
            
            rooted_tree = {
                "id": total_rooted + 1,
                "source_free_tree": tree_name,
                "root_node": root_node,
                "orbit_size": len(orbit),
                "classification": classification,
                "structure": tree_data["structure"]
            }
            results["rooted_trees"].append(rooted_tree)
            
            results["summary"][classification] += 1
            total_rooted += 1
        
        results["summary"]["total_free"] += 1
    
    results["summary"]["total_rooted"] = total_rooted
    
    return results

def print_detailed_analysis(results):
    """Print detailed analysis of the tree mapping."""
    print("=" * 80)
    print("MAPPING: 11 FREE TREES (A000055(7)) → 48 ROOTED TREES (A000081(7))")
    print("=" * 80)
    print()
    
    print("PART 1: THE 11 FREE TREES")
    print("-" * 40)
    
    for tree_name, data in results["free_trees"].items():
        print(f"\n{tree_name}:")
        print(f"  Description: {data['description']}")
        print(f"  Structure type: {data['structure']}")
        print(f"  Max degree: {data['max_degree']}, Diameter: {data['diameter']}")
        print(f"  Rooted variants: {data['num_rooted_variants']}")
        print(f"  Automorphism orbits: {data['automorphism_orbits']}")
    
    print("\n" + "=" * 80)
    print("PART 2: ROOTED TREE CLASSIFICATION")
    print("-" * 40)
    
    # Group by classification
    by_class = {"objective": [], "subjective": [], "coordination": []}
    for rt in results["rooted_trees"]:
        by_class[rt["classification"]].append(rt)
    
    for classification in ["objective", "subjective", "coordination"]:
        trees = by_class[classification]
        print(f"\n{classification.upper()} ({len(trees)} trees):")
        for rt in trees:
            print(f"  [{rt['id']:2d}] From {rt['source_free_tree']}, root at node {rt['root_node']}")
    
    print("\n" + "=" * 80)
    print("PART 3: SUMMARY")
    print("-" * 40)
    print(f"Total free trees: {results['summary']['total_free']}")
    print(f"Total rooted trees: {results['summary']['total_rooted']}")
    print(f"  - Objective (Secondness): {results['summary']['objective']}")
    print(f"  - Subjective (Firstness): {results['summary']['subjective']}")
    print(f"  - Coordination (Thirdness): {results['summary']['coordination']}")
    

if __name__ == "__main__":
    results = analyze_all_trees()
    
    # All 11 trees must differ, and rooting them must give all 48 rooted trees
    rooted = {canonical_form(t["edges"], node) for t in FREE_TREES_7.values() for node in range(7)}
    assert len(rooted) == results["summary"]["total_rooted"] == 48
    
    print_detailed_analysis(results)
    
    # Save results to JSON
    output = Path(__file__).with_name("tree_mapping_results.json")
    output.write_text(json.dumps(results, indent=2))
    
    print(f"\n\nResults saved to {output}")
