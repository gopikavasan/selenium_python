import pytest


@pytest.mark.xfail
def test_firstProgram():
    msg = ("Hello")
    assert msg == 'Hi', 'Test failed because strings did not match'

@pytest.mark.smoke
def test_secondProgramCreditCard(setup):
    a =4
    b =6
    assert a+2 == b, 'Addition does not match'
