from util.vector2 import Vector2
import time


def parse(raw: str):
    return raw.strip().splitlines()


def part1(data) -> int | str:
    # Interpret data and make a lookup table for all neighbors for each light
    light_connections: dict[int,list[int]] = {}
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
    grid: dict[tuple[int,int],int] = {}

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
    light_connections: dict[int,list[int]] = {}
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
    grid: dict[tuple[int,int],int] = {}
    grid_inverse: dict[int,tuple[int,int]] = {}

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
    positions_at_start = {1:grid_inverse[1], 2:grid_inverse[2], 3:grid_inverse[3]} # Used to calculate a translation later

    goal_point = (-99999999,-99999999)
    goal_point = grid_inverse.get(2026,goal_point)

    # Translates all positions in the grid
    def translate(move: tuple[int,int], grid: dict[tuple[int,int],int]):
        new_grid = {}
        dx,dy = move
        for key,val in grid.items():
            new_grid[(key[0]+dx, key[1]+dy)] = val

        return new_grid

    # Flips the grid around the y-axis
    def flip_x(around_point: tuple[int,int], grid: dict[tuple[int,int], int]):
        new_grid = {}
        goal_point = (-99999999,-99999999)
        for point in grid.keys():
            #if point not in new_grid:
            mirrored_point = (2*around_point[0]-point[0], point[1])
            #new_grid[point] = grid[opposite_point]
            new_grid[mirrored_point] = grid[point]
            if grid[point] == 2026:
                goal_point = mirrored_point
            #print(f"{point} goes to {mirrored_point}")
            # - - - 0 1 2 3
            #     3 2 1 0
        return new_grid,goal_point

    # Rotates grid 90 degrees
    def rotate90(around_point: tuple[int,int], grid):
        new_grid = {}
        goal_point = (-99999999,-99999999)
        for point in grid.keys():
            x,y = point
            x_o,y_o = around_point
            dx = x-x_o
            dy = y-y_o
            new_point = (x_o+dy,y_o-dx)
            if (old:=grid[point]) == 7:
                goal_point = point
            new_grid[new_point] = old
        return new_grid,goal_point

    # Draws the grid
    def draw(my_grid):
        return # Comment this return if you want to draw out the grid
        x_o = min([x[0] for x in my_grid.keys()])
        y_o = min([x[1] for x in my_grid.keys()])
        print(f"=== Top left: {(x_o,y_o)}")
        
        for y in range(y_o, y_o+grid_width):
            for x in range(x_o, x_o+grid_width):
                print(f"{str(my_grid[(x,y)]).ljust(4)}",end=' ')
            print()
        print()

    
    #positions = {1:(11,20), 2:(10,22), 3:(12,20)} # sample
    positions = {1:(47,30), 2:(29,59), 3:(56,35)} # real
    #positions = {1:(2,1), 2:(1,1), 3:(0,1)} # test
    # Checks if the 1, 2, 3 all have the correct positions as indicated by the dictionary above
    def check():
        return grid.get(positions[1],-1) == 1 and grid.get(positions[2],-1) == 2 and grid.get(positions[3],-1) == 3
            
    # Testing grid, 7x7
    # For testing (translate, flip_x, rotate90) on larger grids
    #i = 0
    #grid.clear()
    #grid_inverse.clear()
    #grid_width = 7
    #for y in range(grid_width):
        #for x in range(grid_width):
            #grid[(x,y)] = i 
            #grid_inverse[i] = (x,y) 
            #i += 1        

    # From here on is the actual program
    # The idea is to first translate the whole grid, leading to the 1 landing correctly.
    # Then we rotate around 1 and check if the 2 and 3 are correct as well. If not, we rotate again.
    # If the first rotations result in failure, we flip the board around 1 and repeat.
    # Grid is unsolvable if none of the 8 cases work out, leading to an error.
    draw(grid)
    translation = (positions[1][0] - positions_at_start[1][0], positions[1][1] - positions_at_start[1][1])
    grid = translate(translation, grid)
    # Rotate and check 4 times, then repeat that once more after flipping the board.
    for _ in range(2):
        for _ in range(4):
            draw(grid)
            if check():
                for point,light in grid.items():
                    if light == 2026: return f"{point[0]},{point[1]}"
            grid,goal_point = rotate90(positions[1], grid)
        grid,goal_point = flip_x(positions[1], grid)

    assert check()
    
    return 0

def run(raw: str) -> tuple[int | str, int | str]:
    data = parse(raw)
    return part1(data), part2(data)