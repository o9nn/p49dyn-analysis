#!/usr/bin/env python3
"""
Enumerate the 11 free trees with 7 nodes (A000055(7))
and map them to the 48 rooted trees (A000081(7))
showing the triadic structure of System-6.
"""

from collections import defaultdict
from itertools import combinations
import json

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
        "description": "Chain with branch at center extending",
        "max_degree": 3,
        "diameter": 5,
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
        "description": "Double branch from center",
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
        "description": "3-star with extended tail",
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
        "diameter": 5,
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
    
    # Tree 9: 4-star with 2 extensions
    #   o
    #   |
    # o-o-o
    #   |
    #   o-o
    #   |
    #   o
    "T9_extended_star": {
        "edges": [(0,1), (1,2), (1,3), (1,4), (4,5), (1,6)],
        "description": "4-star with one extension",
        "max_degree": 5,
        "diameter": 4,
        "structure": "extended-star"
    },
    
    # Tree 10: Binary tree shape
    #     o
    #    /|\
    #   o o o
    #  /|
    # o o
    "T10_binary": {
        "edges": [(0,1), (0,2), (0,3), (1,4), (1,5), (3,6)],
        "description": "Near-binary tree",
        "max_degree": 3,
        "diameter": 4,
        "structure": "binary"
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

def get_automorphism_orbits(edges, n=7):
    """
    Determine which nodes are equivalent under automorphism.
    Returns groups of equivalent nodes.
    """
    degrees = get_node_degrees(edges, n)
    
    # Group nodes by degree first
    degree_groups = defaultdict(list)
    for node in range(n):
        degree_groups[degrees.get(node, 0)].append(node)
    
    # Further refine by neighborhood structure
    # (simplified - full automorphism detection would need more)
    orbits = []
    for deg, nodes in degree_groups.items():
        if len(nodes) == 1:
            orbits.append(nodes)
        else:
            # Check if nodes have same neighborhood degree sequence
            node_signatures = {}
            for node in nodes:
                neighbors = [v for u, v in edges if u == node] + [u for u, v in edges if v == node]
                neighbor_degrees = sorted([degrees[nb] for nb in neighbors])
                sig = tuple(neighbor_degrees)
                if sig not in node_signatures:
                    node_signatures[sig] = []
                node_signatures[sig].append(node)
            orbits.extend(node_signatures.values())
    
    return orbits

def count_rooted_trees_from_free(tree_data):
    """
    Count how many distinct rooted trees can be generated
    by rooting a free tree at different nodes.
    
    Returns: number of distinct rooted trees (= number of automorphism orbits)
    """
    orbits = get_automorphism_orbits(tree_data["edges"])
    return len(orbits), orbits

def classify_rooted_tree(tree_name, root_node, edges, n=7):
    """
    Classify a rooted tree into objective, subjective, or coordination
    based on its structural properties.
    
    Classification criteria:
    - Objective (Secondness): Trees with external/outward branching structure
    - Subjective (Firstness): Trees with internal/nested structure  
    - Coordination (Thirdness): Trees with balanced/mediating structure
    """
    degrees = get_node_degrees(edges, n)
    root_degree = degrees.get(root_node, 0)
    
    # Calculate tree depth from root
    def get_depth(node, parent, depth):
        max_d = depth
        for u, v in edges:
            if u == node and v != parent:
                max_d = max(max_d, get_depth(v, node, depth + 1))
            elif v == node and u != parent:
                max_d = max(max_d, get_depth(u, node, depth + 1))
        return max_d
    
    depth = get_depth(root_node, -1, 0)
    
    # Calculate branching factor at root
    root_children = sum(1 for u, v in edges if u == root_node or v == root_node)
    
    # Calculate balance (ratio of subtree sizes)
    def subtree_size(node, parent):
        size = 1
        for u, v in edges:
            if u == node and v != parent:
                size += subtree_size(v, node)
            elif v == node and u != parent:
                size += subtree_size(u, node)
        return size
    
    subtree_sizes = []
    for u, v in edges:
        if u == root_node:
            subtree_sizes.append(subtree_size(v, root_node))
        elif v == root_node:
            subtree_sizes.append(subtree_size(u, root_node))
    
    if subtree_sizes:
        balance = min(subtree_sizes) / max(subtree_sizes) if max(subtree_sizes) > 0 else 1
    else:
        balance = 1
    
    # Classification logic
    # High depth, low branching at root -> Subjective (nested, internal)
    # Low depth, high branching at root -> Objective (spread, external)
    # Balanced structure -> Coordination (mediating)
    
    if balance > 0.7 and root_children >= 2:
        return "coordination"
    elif depth >= 4 and root_children <= 2:
        return "subjective"
    elif root_children >= 3 and depth <= 3:
        return "objective"
    elif depth > n // 2:
        return "subjective"
    else:
        return "objective"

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
            classification = classify_rooted_tree(tree_name, root_node, tree_data["edges"])
            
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
    
    # Check if we get 48
    if results['summary']['total_rooted'] != 48:
        print(f"\nNOTE: Got {results['summary']['total_rooted']} rooted trees, expected 48")
        print("This is because our simplified automorphism detection may not be exact.")
        print("The mathematical fact remains: A000081(7) = 48")

if __name__ == "__main__":
    results = analyze_all_trees()
    print_detailed_analysis(results)
    
    # Save results to JSON
    with open("/home/ubuntu/analysis/tree_mapping_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print("\n\nResults saved to /home/ubuntu/analysis/tree_mapping_results.json")
