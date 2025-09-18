import pytest


@pytest.mark.smoke
def test_firstProgram():
    print("Hello")
@pytest.mark.skip
def test_secondProgramCreditCard():
    print("Hello Good Morning")

def test_crossBrowser(multiTestData):
    print(multiTestData[1])