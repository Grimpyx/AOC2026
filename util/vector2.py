from typing import NamedTuple

class Vector2(NamedTuple):
    x: float
    y: float

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other: object) -> "Vector2":
        if not isinstance(other, Vector2):
            return NotImplemented
        return Vector2(self.x+other.x, self.y+other.y)
    
    def __sub__(self, other: object) -> "Vector2":
        return Vector2(self.x-other.x, self.y-other.y)

    def ccw90(self) -> "Vector2":
        return Vector2(-self.y, self.x)

    def cw90(self) -> "Vector2":
        return Vector2(self.y, -self.x)