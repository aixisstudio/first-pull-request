"""A realistic logic bug."""


def can_access(user_age, minimum_age):
    """Return True when the user is old enough to access the content.

    Bug: the comparison is inverted - it currently blocks adults and
    allows children. Fix the operator, not the docstring.
    """
    return user_age < minimum_age
