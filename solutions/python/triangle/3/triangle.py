def is_triangle(sides):
    """Determines if input is a triangle
    Params: 
        sides. List
    Returns:
        bool
    """
    if len(sides) > 3:
        # too many sides
        return False
    if sides[0] <= 0 or sides[1] <= 0 or sides[2] <= 0:
        # negative side lengths are dissallowed
        return False
    for i in range(len(sides)):
        pair_sum = sides[i] + sides[(i + 1) % len(sides)]
        third_side = sides[(i + 2) % len(sides)]
        if pair_sum <= third_side:
            return False
    return True

def equilateral(sides):
    """
    Determines if a triangle fulfils the requirements of equilateral.
    Params:
        sides: list. of lengths of sides, arbitrary units.
    Returns:
        bool
    """
    if is_triangle(sides):
         return sides[0] == sides[1] == sides[2]
    return False


def isosceles(sides):
    """
    Determines if a triangle fulfils the requirements of isoceles.
    Params:
        sides: list. of lengths of sides, arbitrary units.
    Returns:
        bool
    """
    if is_triangle(sides):
        sides_match = []
        for i in range(len(sides)):
            is_same = sides[i] == sides[(i + 1) % len(sides)]
            sides_match.append(is_same)
        return any(sides_match)
    return False


def scalene(sides):
    """
    Determines if a triangle fulfils the requirements of scalene.
    Params:
        sides: list. of lengths of sides, arbitrary units.
    Returns:
        bool
    """
    if is_triangle(sides):
         if not equilateral(sides) and not isosceles(sides):
              return True
    return False
