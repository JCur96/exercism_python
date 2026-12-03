"""Functions to manage a users shopping cart items."""


def add_item(current_cart: dict, items_to_add) -> dict:
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """

    counts = {}

    for item in items_to_add:
        counts[item] = counts.get(item, 0) + 1

    for key, value in counts.items():
        current_cart[key] = current_cart.get(key, 0) + value

    return current_cart


def read_notes(notes) -> dict:
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """
    dict_from_notes = dict.fromkeys(notes, 1)
    return dict_from_notes


def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """
    # ok, make iterable a dict, then merge
    recipe_updates_dict = dict(recipe_updates)

    return ideas | recipe_updates_dict


def sort_entries(cart):
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """

    return dict(sorted(cart.items()))


def send_to_store(cart, aisle_mapping):
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """
    new_dict = {}

    for item in cart.keys():
        loc_fridge = aisle_mapping[item]
        quant = cart[item]
        loc_fridge.insert(0, quant)
        new_dict.update({item: loc_fridge})

    return dict(sorted(new_dict.items(), reverse=True))


def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """

    for key, value in fulfillment_cart.items():
        quant_ordered = value[0]
        quant_loc_fridge = store_inventory[key]
        quant_avail = quant_loc_fridge[0]
        quant_remain = quant_avail - quant_ordered
        if quant_remain <= 0:
            quant_remain = "Out of Stock"
        store_inventory[key] = [quant_remain, quant_loc_fridge[1], quant_loc_fridge[2]]
    return store_inventory

        
