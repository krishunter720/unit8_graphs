# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explored graph traversal using Breadth-First Search (BFS). I created a graph representing movies on a streaming platform and used BFS to explore connections between related movies.

## Learning Objectives

Through this assignment, I:

- Represented a graph using an adjacency list.
- Implemented Breadth-First Search in Python.
- Used a queue to manage graph traversal.
- Tracked visited nodes to prevent repeated visits.
- Analyzed graph traversal behavior and edge cases.

## Implementation

I implemented a BFS function using Python's `deque` from the collections module.

The function used a queue to visit connected nodes in the order they were discovered. A visited set prevented the algorithm from revisiting nodes or getting stuck in a cycle. The function returned a list showing the order in which nodes were visited.

I created a streaming-platform example in which each movie represented a node and connections between movies represented shared interests or similarities.

## Graph Structure

The graph initially contained six movies:

- Movie A
- Movie B
- Movie C
- Movie D
- Movie E
- Movie F

I connected the movies using an adjacency list and displayed the graph structure.

## BFS Traversal

I started the traversal at Movie A.

The original traversal order was:

`Movie A, Movie B, Movie C, Movie D, Movie E, Movie F`

I then added Movie G and connected it to Movie D. The updated traversal included Movie G:

`Movie A, Movie B, Movie C, Movie D, Movie E, Movie F, Movie G`

This demonstrated how adding a node and an edge changed the graph and its traversal results.

## Edge Cases

I tested three edge cases:

1. **Missing starting node:** BFS returned an empty list when the starting node did not exist.
2. **Disconnected graph:** BFS visited only the nodes reachable from the selected starting node.
3. **Empty graph:** BFS returned an empty list because there were no nodes to visit.

These tests demonstrated that the function handled situations where a normal traversal could not be completed.

## BFS and DFS Comparison

BFS explored a graph level by level, visiting nearby nodes before moving farther away. It used a queue to manage the order of traversal.

Depth-First Search (DFS) explored one path as far as possible before backtracking. It commonly used a stack or recursion.

BFS was useful for finding the shortest path in an unweighted graph, such as finding nearby connections in a social network. DFS was useful for exploring deeper relationships, such as navigating connected pages or searching through a maze.

## Conclusion

This assignment helped me understand how graphs represented relationships and how BFS explored those relationships. I also practiced using queues, tracking visited nodes, adding connections, and testing edge cases.