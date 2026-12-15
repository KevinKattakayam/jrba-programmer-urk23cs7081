# AI-assisted (ChatGPT), checked by me.
def binary_search(sorted_items, target):
    """Return the index of target, or -1 if not found."""
    left = 0
    right = len(sorted_items) - 1

    while left <= right:
        mid = (left + right) // 2

        if sorted_items[mid] == target:
            return mid
        elif sorted_items[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# AI-assisted (ChatGPT), checked by me.
def merge_sort(items, key=None):
    """Return a new sorted list while preserving equal-key order."""
    if key is None:
        key = lambda item: item

    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# AI-assisted (ChatGPT), checked by me.
def find_duplicates(ids):
    """Return repeated IDs once each in ascending order."""
    seen = set()
    duplicates = set()

    for parcel_id in ids:
        if parcel_id in seen:
            duplicates.add(parcel_id)
        seen.add(parcel_id)

    return sorted(duplicates)


# AI-assisted (ChatGPT), checked by me.
def top_k_heaviest(parcels, k):
    """Return the IDs of the k heaviest parcels."""
    if k <= 0:
        return []
    ranked = merge_sort(parcels, key=lambda p: (-p[1], p[0]))
    return [p[0] for p in ranked[:k]]


# AI-assisted (ChatGPT), checked by me.
def build_graph(rows):
    """Build an undirected graph from road data."""
    graph = {}

    for town_a, town_b, km in rows:
        graph.setdefault(town_a, {})[town_b] = km
        graph.setdefault(town_b, {})[town_a] = km

    return graph
