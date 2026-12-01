def parse(raw: str):
    return raw.strip().splitlines()

def part1(data) -> int | str:
    occurances_dict = {}
    three_most_common = []
    
    for number in data:
        # Increment number
        number = int(number)
        occ = occurances_dict.setdefault(number, 0)
        occurances_dict[number] += 1

        # If we already have the current number in the list of three most common, we wont add it again
        if number in three_most_common:
            continue

        # When list is < 3 in length
        if len(three_most_common) < 3:
            three_most_common.append(number)
        else:
            occ += 1

            for i in range(3):
                if occ > occurances_dict[three_most_common[i]]:
                    three_most_common[i] = number
                    break
    # Get product
    prod = three_most_common[0] * three_most_common[1] * three_most_common[2]
    
    return prod


def part2(data) -> int | str:
    occurances_dict = {}
    
    for number in data:
        # Increment number
        number = int(number)
        occ = occurances_dict.setdefault(number, 0)
        occurances_dict[number] += 1

    # Creates copy of keys and sorts them based on the number of occurances.
    # I'm convinced there's a faster way, but this was quick regardless.
    keys_copy = list(occurances_dict.keys())
    keys_copy.sort(key=lambda x: occurances_dict[x])
    prod = keys_copy[0] * keys_copy[1] * keys_copy[2] # Three least common is on index 0, 1, 2
    return prod

def run(raw: str) -> tuple[int | str, int | str]:
    data = parse(raw)
    return part1(data), part2(data)