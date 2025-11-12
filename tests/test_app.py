import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


from app import add, hello # type: ignore

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    assert add(1, -1) == 0
    assert add(1, 1) == 2
    assert add(1, -1) == 0
    
def test_hello():
    assert hello("World") == "Hello, World!"