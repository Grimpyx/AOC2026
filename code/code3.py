import math
from util.vector2 import Vector2

def parse(raw: str):
    return raw.strip().splitlines()

def part1(data) -> int | str:
    y_max = len(data) - 1
    x_max = len(data[0]) - 1
    #def within_bounds(x: int, y: int):
    #    return x <= x_max and y <= y_max

    number_of_squares = 0
    for y in range(len(data)):
        for x in range(len(data[0])):
            top_left = data[y][x]
            if top_left == '.':
                continue
            for offset in range(1, 1 + min(x_max-x, y_max-y)):
                top_right = data[y][x+offset]
                #(f"x={x}, y={y}, offset={offset}")
                if top_right == '.':
                    continue
                bottom_left = data[y+offset][x]
                if bottom_left == '.':
                    continue
                bottom_right = data[y+offset][x+offset]
                if bottom_right == '.':
                    continue
                
                number_of_squares += 1


    return number_of_squares

def part2(data) -> int | str:
    y_max = len(data) - 1
    x_max = len(data[0]) - 1

    number_of_squares = 0
    for y in range(len(data)):
        for x in range(len(data[0])):
            top_left = data[y][x]
            if top_left == '.':
                continue

            # Check for rotations
            for x_step in range(1, 1 + min(x_max - x,y_max - y)): # horizontal steps
                for y_step in range(0, max(x_max - x,y_max - y)):
                    found_sqr = True
                    start = Vector2(x,y)
                    delta = Vector2(x_step, y_step)
                    next = start + delta

                    # Rotate the next vector multiple times. If we come back to the beginning without finding '.' we found a square.
                    while next != start:
                        # Check out of bounds
                        if (next.x < 0 or
                            next.x > x_max) or (next.y < 0 or next.y > y_max):
                            found_sqr = False
                            break
                        # If next is '.' we abandon
                        if data[next.y][next.x] == '.':
                            found_sqr = False
                            break

                        delta = delta.ccw90()
                        next = next + delta
                    if found_sqr:
                        number_of_squares += 1

    return number_of_squares
    

def run(raw: str) -> tuple[int | str, int | str]:
    data = parse(raw)
    return part1(data), part2(data)