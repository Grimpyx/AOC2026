from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum

def dec2oct(dec: int) -> int:
    a = dec
    i = 0
    ret = 0
    while a > 0:
        ret += (a%8) * 10**i
        a = a//8
        i+=1
    return ret

#@dataclass(frozen=True)
class Button():
    operation: Callable[[int],int]
    A = 0
    B = 0
    type = "None"
    code = "None"

    def __hash__(self):
        hash(self.code)

    def __str__(self):
        return self.code

    def __repr__(self):
        return self.code
    
    def __to(self, nr: int) -> int:
        if nr == self.A: return self.B

        a = nr
        l = []
        while a > 0:
            l.append(a % 10)
            a //= 10
        l = [(self.B if number == self.A else number) for number in l]
        
        i = 0
        for digit in l:
            a += digit * (10**i)
            i += 1
        return a

    def __times(self, nr: int) -> int:
        return nr * self.A
    
    def __div(self, nr: int) -> int:
        return nr // self.A
    
    def __backspace(self, nr: int) -> int:
        return nr // 10
    
    def __add(self, nr: int) -> int:
        return ((10**len(str(self.A)))*nr) + self.A

    def __init__(self, button_as_string: str):
        self.code = button_as_string
        if 'oct' in button_as_string:
            self.operation = dec2oct
            self.type = "oct"
        elif '->' in button_as_string:
            split = button_as_string.split('->')
            self.A = int(split[0])
            self.B = int(split[1])
            self.operation = self.__to
            self.type = "to"
        elif button_as_string[0] == '*':
            self.A = int(button_as_string[1:])
            self.operation = self.__times
            self.type = "times"
        elif button_as_string[0] == '/':
            self.A = int(button_as_string[1:])
            self.operation = self.__div
            self.type = "div"
        elif 'bksp' in button_as_string:
            self.operation = self.__backspace
            self.type = "backspace"
        else:
            self.A = int(button_as_string)
            self.operation = self.__add
            self.type = "add"    

    def press(self, nr: int) -> int:
        return self.operation(nr)

def tests():
    oct = Button("oct")
    assert(oct.press(173) == 255)
    to = Button("4->6")
    assert(to.press(12345441234) == 12365661236)
    to2 = Button("0->4")
    assert(to2.press(100) == 144)
    assert(to2.press(0) == 4)
    times = Button("*7")
    assert(times.press(12354) == 86478)
    div = Button("/990")
    assert(div.press(13463) == 13)
    bksp = Button("bksp")
    assert(bksp.press(98743521243) == 9874352124)
    add = Button("45678")
    assert(add.press(123) == 12345678)

def parse(raw: str):
    return raw.strip().splitlines()

def part1(data: list[str]) -> int | str:
    tests()

    buttons = [Button(button[1:-1]) for button in data[0].split(' ') ]
    nr_of_buttons = len(buttons)

    complete = {0: None}
    for i in range(nr_of_buttons):
        if buttons[i].type != 'add' and buttons[i].type != 'to' and buttons[i].A != 0:
            continue
        for j in range(nr_of_buttons):
            for k in range(nr_of_buttons):
                res1 = buttons[i].press(0)
                res2 = buttons[j].press(res1)
                res3 = buttons[k].press(res2)
                #print(f"{[buttons[i].code, buttons[j].code, buttons[k].code]} gave {[res1, res2, res3]}")
                complete[res3] = None
    keys = list(complete.keys())
    keys.sort()
    return sum(keys)

import time

def part2(data) -> int | str:
    # Very proud of this solution.

    # Parse data and create Button objects
    buttons = [Button(button[1:-1]) for button in data[0].split(' ') ]

    # Looks complicated but basically populates the initial queue with buttons
    # that actually do anything, like 'add' and '0->X' (we start at 0)
    queue = [(0,button) for button in buttons if button.type == 'add' or button.type == 'to' and button.A == 0] # starters [6],[9],[0->4]

    # We use this to track what numbers we've visited. Makes sure we
    # discard branches that arrives at a number we've landed on.
    obtained = set()
    obtained.add(0)

    while len(queue) > 0:
        number, last_button = queue.pop()
        next_number = last_button.press(number) # Press the button, and obtain the next numbera

        # Logic for when to discard this branch
        if next_number in obtained: continue # If we've already landed on this number
        if next_number >= 10000 or number == next_number: continue # If we exceeded the 4 digit display

        # Add where we arrived to the "numbers-we've-reached-list"
        obtained.add(next_number)

        # Queue next
        for next_button in buttons:
            queue.append((next_number,next_button)) # Overwrite the previous buttonpress with the next one
    
    # Return the sum
    return sum(obtained)

def run(raw: str) -> tuple[int | str, int | str]:
    data = parse(raw)
    return part1(data), part2(data)