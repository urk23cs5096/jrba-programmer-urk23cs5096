# Time and Space Complexity Analysis

| Function | Time Complexity | Space Complexity | Reason |
|---|---|---|---|
| binary_search() | O(log n) | O(1) | The search range is divided into half in every iteration. |
| merge_sort() | O(n log n) | O(n) | The list is divided into smaller halves and merged in sorted order. |
| find_duplicates() | O(n + d log d) | O(n) | Sets detect duplicates in expected O(n) time; sorting d duplicate IDs adds O(d log d). |
| top_k_heaviest() | O(n log n) | O(n) | All parcels are sorted by descending weight and ascending ID. |
| shortest_route() | O((V + E) log V) | O(V + E) | Dijkstra's algorithm uses a priority queue to find the shortest route. |

## Variables

- n = Number of elements.
- d = Number of unique duplicate IDs.
- V = Number of vertices (towns).
- E = Number of edges (roads).

Note:
build_graph() is excluded from this table as instructed
in the assignment.

The duplicate detection itself takes expected O(n)
time. The additional sorting is necessary to return
the duplicate IDs in alphabetical order.