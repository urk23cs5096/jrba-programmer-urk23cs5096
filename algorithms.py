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

import heapq
# AI-assisted (ChatGPT), checked by me.

def build_graph(rows):
    """Build an undirected weighted graph from road data."""

    graph = {}

    for town_a, town_b, km in rows:

        if town_a not in graph:
            graph[town_a] = {}

        if town_b not in graph:
            graph[town_b] = {}

        graph[town_a][town_b] = km
        graph[town_b][town_a] = km

    return graph

# AI-assisted (ChatGPT), checked by me.

def shortest_route(graph, start, end):
    """Find the shortest route using Dijkstra's algorithm."""

    if start not in graph:
        raise ValueError(f"Unknown town: {start}")

    if end not in graph:
        raise ValueError(f"Unknown town: {end}")

    if start == end:
        return (0, [start])

    distances = {start: 0}
    previous = {}

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_town = heapq.heappop(priority_queue)

        if current_distance != distances.get(current_town):
            continue

        if current_town == end:
            break

        for neighbour, road_km in graph[current_town].items():

            new_distance = current_distance + road_km

            if new_distance < distances.get(neighbour, float("inf")):

                distances[neighbour] = new_distance
                previous[neighbour] = current_town

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbour)
                )

    if end not in distances:
        return (None, [])

    path = []
    town = end

    while town != start:
        path.append(town)
        town = previous[town]

    path.append(start)
    path.reverse()

    return (distances[end], path)