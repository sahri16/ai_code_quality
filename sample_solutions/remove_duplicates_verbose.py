def remove_duplicate_items_from_list(input_list):
    """
    This function removes duplicate items from a list while trying
    to preserve the original order of the first occurrence of each
    item, by checking each item against a list of already-seen items.
    """
    result_list = []
    seen_items_list = []
    for item_index in range(len(input_list)):
        current_item = input_list[item_index]
        item_already_seen = False
        for seen_item in seen_items_list:
            if current_item == seen_item:
                item_already_seen = True
                break
        if item_already_seen == False:
            result_list.append(current_item)
            seen_items_list.append(current_item)
    return result_list
