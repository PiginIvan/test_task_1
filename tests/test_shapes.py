import pytest
from src.shape import Circle, Triangle
from src.area import calculate_area, create_shape
import math

def test_circle_area():
    c = Circle(1)
    assert math.isclose(c.area(), math.pi, rel_tol=1e-9)

def test_triangle_area():
    t = Triangle(3, 4, 5)
    assert math.isclose(t.area(), 6.0, rel_tol=1e-9)

def test_triangle_right():
    t = Triangle(3, 4, 5)
    assert t.is_right_triangle()

def test_invalid_triangle():
    with pytest.raises(ValueError):
        Triangle(1, 2, 3)

def test_factory_circle():
    shape = create_shape("circle", radius=2)
    assert isinstance(shape, Circle)

def test_generic_area():
    t = Triangle(3, 4, 5)
    assert math.isclose(calculate_area(t), 6.0, rel_tol=1e-9)
