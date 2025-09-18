import pytest

@pytest.mark.usefixtures("dataLoad")
class Testexample2:
    def test_dataInput(self, dataLoad):
        print(dataLoad)
