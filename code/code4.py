def compare(a: str, b: str) -> bool:
        for i in range(min(len(a),len(b))):
            if a[i] != b[i] and a[i] != '?' and b[i] != '?':
                return False
        return True

def shortest_sqn(d: str) -> int:
        d_length = len(d)
        substr_queue = [d[0]]
        #print(f"=== {d}")
        while len(substr_queue) > 0:
            next = substr_queue.pop(0) # Next in queue
            #print(f"Next: {next}")

            # Queue all alternatives ? could be
            if next[-1] == '?':
                next=next[0:-1]
                substr_queue.append(next + 'r')
                substr_queue.append(next + 'o')
                substr_queue.append(next + 'y')
                substr_queue.append(next + 'g')
                substr_queue.append(next + 'b')
                substr_queue.append(next + 'v')
                continue

            s_length = len(next)
            found = True
            #print(f"Next: {next}")

            # See if the candidate matches throughout the whole barcode
            for i in range(0, d_length, s_length):
                comparison_str = d[i:i+s_length]
                #print(" "*i + comparison_str)
                if not compare(comparison_str, next[:len(comparison_str)]):#comparison_str != substr[:len(comparison_str)]:
                    found = False
                    break
            
            if found:
                #print(f">> Found {next}")
                return len(next)
            
            # Queue next, if we haven't reached the end
            if len(next) < d_length:
                substr_queue.append(next + d[len(next)])
        return -999999

def parse(raw: str):
    return raw.strip().splitlines()

def part1(data) -> int | str:
    sum = 0
    for da in data:
        sum += shortest_sqn(da)
    return sum

import time

def part2(data) -> int | str:
    big_barcode = "".join(data)

    # Instead of using queues, we'll use a pattern
    # Had to use AI to come up with the logic of this solution.
    # Code was written by my, however
    d_l = len(big_barcode)
    returned_length = 0
    for L in range(1,d_l): #for L in range(1,d_l):
        returned_length = L
        pattern = [""] * L
        for i in range(d_l):
            d = big_barcode[i]
            map_i = i % L
            if d == '?':
                continue
            if pattern[map_i] == "":
                pattern[map_i] = d
                continue
            if pattern[map_i] != d: # we broke the pattern
                returned_length = -1
                break

        if returned_length != -1:
            #print(f" Found: {len(pattern)}, {pattern}")
            break

    # Here we should have a valid pattern.
    # There is a case where a character is still undetermined, so we look through the answer. But that doesn't matter.
    return returned_length

def run(raw: str) -> tuple[int | str, int | str]:
    data = parse(raw)
    return part1(data), part2(data)