from typing import Any


def make_trouble(what:Any)-> None:
    """
    make some trouble from everything. Example:

    ```python
    >>> def example():
    ...     from autodoc import matter as m
    ...     what = "Grrrr"
    ...     m.make_trouble(what)
    >>> example()
    this is a trouble: Grrrr
    >>>
    ```

    other usage:

    ```python
    >>> def example():
    ...     from autodoc import matter as m
    ...     what = 12
    ...     m.make_trouble(what)
    >>> example()
    this is a trouble: 12
    ```

    :param what: some trouble
    :return: nothing, None
    """
    print(f"this is a trouble: {what}")


