import pytest

@pytest.mark.parametrize("accountBalance, withdrawalMoneyInt, expectedResult", [(45, 5, 40), (38, 29, 9), (100, 100, 0)])

def testWithdrawal(accountBalance, withdrawalMoneyInt, expectedResult):
    assert accountBalance - withdrawalMoneyInt == expectedResult