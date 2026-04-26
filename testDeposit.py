import pytest

@pytest.mark.parametrize("accountBalance, depositMoneyInt, expectedResult", [(50, 20, 70), (12, 7, 19), (99, 1, 100)])

def testDeposit(accountBalance, depositMoneyInt, expectedResult):
    assert accountBalance + depositMoneyInt == expectedResult