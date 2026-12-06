from util.vector2 import Vector2
import time


def parse(raw: str):
    return raw.strip().splitlines()


def part1(data) -> int | str:
    # Interpret data and make a lookup table for all neighbors for each light
    light_connections: dict[int][list[int]] = {}
    for d in data:
        spl = d.split('-')
        left = spl[0]
        right = spl[1].split(',')

        light_connections.setdefault(left,[])
        light_connections[left].extend(right)

        for r in right:
            light_connections.setdefault(r,[])
            if left not in light_connections[r]:
                light_connections[r].append(left)

    # Define grid
    grid: dict[(int,int)][int] = {}

    # Select corners
    corners = [light for light,connected in light_connections.items() if len(connected)<=2] # Corners have 2 connections

    # Create top row
    # We start at a corner, then walk along an edge
    next_light = corners.pop() # grab any corner
    column = 0
    while next_light not in corners:
        grid[(column,0)] = next_light
        adjacents = light_connections[next_light]
        adjacent_neighbors_connections = {adj:light_connections[adj] for adj in adjacents}
        next_light = [k for k,v in adjacent_neighbors_connections.items() if len(v)<=3]
        next_light = [l for l in next_light if l not in grid.values()]
        next_light = next_light[0]
        column += 1
    grid[(column,0)] = next_light # att last point that the while loop missed (emulates a do-while)

    # Start stepping through the rest of the grid
    grid_width = len(grid)
    for y in range(0,grid_width-1):
        for x in range(grid_width):
            neighbors = light_connections[grid[(x,y)]]
            for n in neighbors:
                if n not in grid.values():
                    grid[(x,y+1)] = n
                    break

    # If sample, print
    visual = True if len(light_connections.keys()) < 10 else False
    if visual:
        print("Part 1:")
        for y in range(grid_width):
            for x in range(grid_width):
                print(f"{str(grid[(x,y)]).ljust(4)}",end=' ')
            print()

    # Extract the middle coordinate
    middle_coordinate = grid_width//2
    return grid[(middle_coordinate, middle_coordinate)]

def part2(data) -> int | str:
    # Interpret data and make a lookup table for all neighbors for each light
    light_connections: dict[int][list[int]] = {}
    for d in data:
        spl = d.split('-')
        left = int(spl[0])
        right = spl[1].split(',')

        light_connections.setdefault(left,[])
        light_connections[left].extend([int(i) for i in right])

        for r in right:
            r = int(r)
            light_connections.setdefault(r,[])
            if left not in light_connections[r]:
                light_connections[r].append(left)

    # Define grid
    grid: dict[(int,int)][int] = {}
    grid_inverse: dict[int][(int,int)] = {}

    # Select corners
    corners = [light for light,connected in light_connections.items() if len(connected)<=2] # Corners have 2 connections

    # Create top row
    # We start at a corner, then walk along an edge
    next_light = corners.pop() # grab any corner
    column = 0
    while next_light not in corners:
        grid[(column,0)] = next_light
        grid_inverse[next_light] = (column,0)
        adjacents = light_connections[next_light]
        adjacent_neighbors_connections = {adj:light_connections[adj] for adj in adjacents}
        next_light = [k for k,v in adjacent_neighbors_connections.items() if len(v)<=3]
        next_light = [l for l in next_light if l not in grid.values()]
        next_light = next_light[0]
        column += 1
    grid[(column,0)] = next_light # att last point that the while loop missed (emulates a do-while)
    grid_inverse[next_light] = (column,0)

    # Start stepping through the rest of the grid
    grid_width = len(grid)
    for y in range(0,grid_width-1):
        for x in range(grid_width):
            neighbors = light_connections[grid[(x,y)]]
            for n in neighbors:
                if n not in grid.values():
                    grid[(x,y+1)] = n
                    grid_inverse[n] = (x,y+1)
                    break

    print("\nPart 2:")

    # Translate all positions
    #print(grid_inverse[1], grid_inverse[2], grid_inverse[3])
    one_translated_x = 11
    one_translated_y = 20
    offset_x,offset_y = (one_translated_x-grid_inverse[1][0], one_translated_y-grid_inverse[1][1])
    t_grid = {}
    t_grid_inverse = {}
    for key in grid_inverse.keys():
        x,y = grid_inverse[key]
        t_grid_inverse[key] = (x+offset_x, y+offset_y)
        t_grid[(x+offset_x, y+offset_y)] = key

    # At this point, 1 should be in the correct position    
    #print((offset_x, offset_y))

    def flip(x:int, y:int):
        #grid
        pass
    
    return 0

def run(raw: str) -> tuple[int | str, int | str]:
    data = parse(raw)
    return part1(data), part2(data)