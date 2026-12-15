# Algorithm Complexity

| Function | Time Complexity | Auxiliary Space | Reason |
|---|---|---|---|
| binary_search | O(log n) | O(1) | Halves the search range at each step and uses only a few variables. |
| merge_sort | O(n log n) | O(n) | Recursively splits and merges the list, using temporary lists for storage. |
| find_duplicates | O(n + d log d) expected | O(n) | Uses sets to find duplicates in one pass and sorts the distinct duplicate IDs. |
| top_k_heaviest | O(n log n) | O(n) | Uses merge sort to rank parcels by weight and ID, then selects the first k results. |
| shortest_route | O((V + E) log(E + 1)) | O(V + E) | Uses a heap to explore roads and stores distances, predecessors and pending heap entries. |

## Notation

- n: Number of input items.
- d: Number of distinct duplicate IDs.
- V: Number of towns.
- E: Number of directed adjacency entries.
