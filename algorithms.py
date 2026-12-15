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
