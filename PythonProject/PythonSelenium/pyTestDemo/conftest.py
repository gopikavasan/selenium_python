import pytest


@pytest.fixture(scope = "class")
def setup():
    print("I will be running first")
    yield
    print("I will be executed after run")

@pytest.fixture()
def dataLoad():
    return['Gopika', 'Srinivasan', 'gopikavasan@gmail.com']

@pytest.fixture(params=[("Chrome", "Gopika", "Srinivasan"), ("Firefox", "Gopika"), ("IE", "Test")])
def multiTestData(request):
    return request.param
