import pytest

@pytest.mark.parametrize("selectionInt", [1, 2, 3, 4])

def testMenu(selectionInt):
    assert  1 <= selectionInt <= 4