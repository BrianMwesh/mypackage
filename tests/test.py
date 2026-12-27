from mypackage import myModule


def test_top_n():
    """
    Check that top_n returns the n largest values in descending order.
    """
    # Top three from an unsorted list
    assert myModule.top_n([8, 3, 2, 7, 4], 3) == [8, 7, 4], 'incorrect result'

    # Top two, including two-digit numbers
    assert myModule.top_n([10, 1, 12, 9, 2], 2) == [12, 10], 'incorrect result'

    # n equal to the length of the list
    assert myModule.top_n([1, 2, 3, 4, 5], 5) == [5, 4, 3, 2, 1], 'incorrect result'