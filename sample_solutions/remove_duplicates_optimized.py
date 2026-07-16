def remove_duplicate_items_from_list(items):
    """Returns a new list with duplicates removed, preserving original order."""
    seen = set()
    return [item for item in items if not (item in seen or seen.add(item))]
