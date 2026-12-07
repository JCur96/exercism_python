"""Functions which helps the locomotive engineer to keep track of the train."""


def get_list_of_wagons(*args):
    """Return a list of wagons, given an arbitrary amount of wagon numbers.

    Parameters:
        An arbitrary number of wagon numbers, unpacked.

    Returns:
        list: A list of wagon numbers.
    """
    return list(args)


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Fix the list of wagons.

    Parameters:
        each_wagons_id (list[int]): The list of wagons.
        missing_wagons (list[int]): The list of missing wagons.

    Returns:
        list[int]: The corrected list of wagons.
    """
    wag_1, wag_2, loco, *rest = each_wagons_id
    recombined_list = [loco, *missing_wagons, *rest, wag_1, wag_2]
    return recombined_list


def add_missing_stops(route, **kwargs):
    """Add missing stops to route dict.

    Parameters:
        route (dict): The dict of routing information.
        (dict): An arbitrary number of stops.

    Returns:
        dict: The updated route dictionary.
    """
    *stops, = kwargs.values()
    route["stops"] = stops
    return route


def extend_route_information(route, more_route_information):
    """Extend route information with more_route_information.

    Parameters:
        route (dict): The route information.
        more_route_information (dict): The extra route information.

    Returns:
        dict: The extended route information.
    """
    updated_route = {**route, **more_route_information}
    return updated_route


def fix_wagon_depot(wagons_rows):
    """Fix the list of rows of wagons.

    Parameters:
        wagons_rows (list[list[tuple]]): The list of rows of wagons.

    Returns:
        list[list[tuple]]: the list of rows of wagons.
    """
    # going to be in threes always
    # each will be same colour for each input list
    # suspect will also always be ordered on number for each input
    a, b, c = wagons_rows  # gives us each of the internal lists
    new_row_1 = [a[0], b[0], c[0]]
    new_row_2 = [a[1], b[1], c[1]]
    new_row_3 = [a[2], b[2], c[2]]
    new_wagons_rows = [new_row_1, new_row_2, new_row_3]
    return new_wagons_rows
