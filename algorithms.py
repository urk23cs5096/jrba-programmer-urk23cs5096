# AI-assisted (ChatGPT), checked by me.

def binary_search(sorted_items, target):
    """Return the index of target or -1 if it is not found."""

    low = 0
    high = len(sorted_items) - 1

    while low <= high:

        mid = (low + high) // 2

        if sorted_items[mid] == target:
            return mid

        elif sorted_items[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1

# AI-assisted (ChatGPT), checked by me.

def merge_sort(items, key=None):
    """Return a new stable list sorted in ascending order."""

    key_fn = key if key is not None else lambda item: item

    def sort(values):
        if len(values) <= 1:
            return values[:]

        mid = len(values) // 2

        left = sort(values[:mid])
        right = sort(values[mid:])

        merged = []
        i = 0
        j = 0

        while i < len(left) and j < len(right):
            if key_fn(left[i]) <= key_fn(right[j]):
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])

        return merged

    return sort(list(items))

# AI-assisted (ChatGPT), checked by me.

def find_duplicates(ids):
    """Return duplicate IDs once, in alphabetical order."""

    seen = set()
    duplicates = set()

    for parcel_id in ids:

        if parcel_id in seen:
            duplicates.add(parcel_id)

        else:
            seen.add(parcel_id)

    return sorted(duplicates)

# AI-assisted (ChatGPT), checked by me.

def top_k_heaviest(parcels, k):
    """Return the IDs of the k heaviest parcels."""

    if k <= 0:
        return []

    ranked = sorted(
        parcels,
        key=lambda parcel: (-parcel[1], parcel[0])
    )

    return [parcel_id for parcel_id, weight in ranked[:k]]