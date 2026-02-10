from login import login
import pytest

def test_login_successful():
    assert login("tomsmith", "SuperSecretPassword!") == True

def test_login_failed():
    assert login("tomsmith", "password123") == False