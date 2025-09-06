from typing import Union
from src.shape import Shape, Circle, Triangle

def calculate_area(shape: Shape) -> float:
    return shape.area()

def create_shape(shape_type: str, **kwargs) -> Shape:
    shape_type = shape_type.lower()
    if shape_type == "circle":
        return Circle(kwargs["radius"])
    elif shape_type == "triangle":
        return Triangle(kwargs["a"], kwargs["b"], kwargs["c"])
    else:
        raise ValueError(f"Неизвестная фигура: {shape_type}")
