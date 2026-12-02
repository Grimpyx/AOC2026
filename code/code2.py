def parse(raw: str):
    return raw.strip().splitlines()

def part1(data) -> int | str:
    waypoint_list = list("roygbv")
    instruction_length = len(waypoint_list)

    total_steps_list = []

    for program in data: # for handling inputs with multiple programs
        cache = {}
        position = 0
        next = 'r'
        total_steps = 0
        for waypoint in program:
            (fr, to) = (waypoint_list[position], waypoint)
            steps = cache.get(fr + to,-1) # practicing using caches, even though it's really not needed here

            if fr == to:
                steps = instruction_length
            elif steps == -1:
                # Step through until we hit the target letter
                steps = 0
                while next != to:
                    steps += 1
                    position += 1
                    position %= instruction_length
                    next = waypoint_list[position]
                cache[fr + to] = steps # MY CACHE
            else:
                position += steps
                position %= instruction_length
                next = waypoint_list[position]
            
            total_steps += steps
        total_steps_list.append(total_steps)
    
    if (len(data)>1): # Sample requires different logic
        return total_steps_list
    else:
        return total_steps

def part2(data) -> int | str:
    total_steps_list = []
    for program in data:
        # Find how many of each waypoint in program
        occurances = {}
        for waypoint in program:
            occurances[waypoint] = occurances.get(waypoint, 0) + 1

        # The longest sequence has to be the reverse of the repeating waypoints
        # but we know it always starts at r
        reordered_program = ""
        for c in "rvbgyo":
            if c not in occurances.keys():
                occurances[c] = 0
            reordered_program = reordered_program + (c*occurances[c])

        # Step through the program (same as part 1, but rewritten)
        position = 0
        waypoint_list = list("roygbv")
        length = len(waypoint_list)
        total_steps = 0
        for next in reordered_program:
            steps = 0
            if next == waypoint_list[position]:
                total_steps += length
                continue

            while next != waypoint_list[position]:
                steps += 1
                position += 1
                position %= length
            total_steps += steps
        total_steps_list.append(total_steps)

    # return statements
    if len(total_steps_list) > 1: # in case of sample with many different
        return total_steps_list
    else:
        return total_steps_list[0] # for normal puzzle input


        # Count duplicate steps
        #non_duplicates = ""
        #steps = 0
        #for c in "rvbgyo":
        #    character_step_sum = (occurances[c] - 1) * 6
        #    if character_step_sum >= 0:
        #        steps += character_step_sum
        #        non_duplicates = non_duplicates + c

        # Count transition steps
        #for i in range(len(non_duplicates)):
        #    pass

        #print(non_duplicates)


    first = 2


def run(raw: str) -> tuple[int | str, int | str]:
    data = parse(raw)
    return part1(data), part2(data)