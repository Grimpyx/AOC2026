def pos_from_str(s: str):
    spl = s.split(',')
    return (int(spl[0]),int(spl[1]))

def pos_halfway(a: tuple[int,int], b: tuple[int,int]):
    return ((a[0]+b[0])//2, (a[1]+b[1])//2)

def pos_add(a: tuple[int,int], b: tuple[int,int]):
    return (a[0]+b[0], a[1]+b[1])


def parse(raw: str):
    return raw.strip().splitlines()

#def get_position_from_line(line: str):


def part1(data) -> int | str:
    str_instructions =  [d.split(' ') for d in data]
    location_to_instruction = {}

    already_seen: dict[str, tuple[int,int]] = {}

    for instr in str_instructions:
        location_to_instruction[instr[0]] = instr[1:]

    def get(loc: str) -> tuple[int,int]:

        # loc = 'A'
        # instruction = ['is','between','F','and','C']
        if loc in already_seen:
            return already_seen[loc]

        instruction = location_to_instruction[loc]

        pos = (-9999,-9999)

        # if is 'between'-instruction
        if instruction[1][0] == 'b':
            a = get(instruction[2]) # Recursively find location
            b = get(instruction[4]) # Recursively find location
            pos = pos_halfway(a,b)
        # if is 'from'-instruction
        elif instruction[2][0] == 'f':
            offset = pos_from_str(instruction[1])
            pos = pos_add(get(instruction[3]), offset) # Recursively find location
        # if else ('at'-instruction)
        else:
            pos = pos_from_str(instruction[-1])


        already_seen[loc] = pos
        return pos
            
    shovel_point = get('SHOVEL') # we use recursive functions
    return f"{shovel_point[0]},{shovel_point[1]}"

def part2(data) -> int | str:
    
    str_instructions =  [d.split(' ') for d in data]
    location_to_instruction = {}

    already_seen: dict[str, tuple[int,int]] = {}

    for instr in str_instructions:
        location_to_instruction[instr[0]] = instr[1:]

    all_named = set()
    for key,val in location_to_instruction.items():
        all_named.add(key)
        for s in val:
            if s.isupper():
                all_named.add(s)
    print(len(all_named))
    print("vs")
    print(len(str_instructions))
    
    print(len(all_named.difference(location_to_instruction.keys())))

    def get(loc: str) -> tuple[int,int]:

        # loc = 'A'
        # instruction = ['is','between','F','and','C']
        if loc in already_seen:
            return already_seen[loc]

        instruction = location_to_instruction[loc]

        pos = (-9999,-9999)

        # if is 'between'-instruction
        if instruction[1][0] == 'b':
            a = get(instruction[2]) # Recursively find location
            b = get(instruction[4]) # Recursively find location
            pos = pos_halfway(a,b)
        # if is 'from'-instruction
        elif instruction[2][0] == 'f':
            offset = pos_from_str(instruction[1])
            pos = pos_add(get(instruction[3]), offset) # Recursively find location
        # if else ('at'-instruction)
        else:
            pos = pos_from_str(instruction[-1])


        already_seen[loc] = pos
        return pos

    x_point = get('X') # we use recursive functions
    return f"{x_point[0]},{x_point[1]}"

def run(raw: str) -> tuple[int | str, int | str]:
    data = parse(raw)
    return part1(data), part2(data)