import pytest


@pytest.mark.usefixtures("setup")
class TestFixtureExample:

    def test_fixturDemo(self):
        print("I will execute steps inside fixtureDemo methods")

    def test_fixturDemo1(self):
        print("I will execute steps inside fixtureDemo1 methods")

    def test_fixturDemo2(self):
        print("I will execute steps inside fixtureDemo2 methods")

    def test_fixturDemo3(self):
        print("I will execute steps inside fixtureDemo3 methods")

