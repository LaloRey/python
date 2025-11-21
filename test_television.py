import pytest
from television import Television

def test_init_default():
    tv = Television()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"

    def test_power_on_and_off():
        tv = Television()

        assert "power = False" in str(tv)
