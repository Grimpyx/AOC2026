from pathlib import Path
import requests
import importlib.util
import argparse
import time

init_files_to_create = ["session_cookie", "identity", "inputs/sample.txt"]
init_directories_to_create = ["inputs", "code"]

def read_sample(cache_dir: str = "inputs") -> str:
    input_file_path = Path(cache_dir) / f"sample.txt"
    
    # If file already exists, read it
    if input_file_path.exists():
        return input_file_path.read_text(encoding="utf-8") # utf-8 standard for xml, json
    else:
        input_file_path.touch()
        return ""

def read_input(year: int, day: int, cache_dir: str = "inputs") -> str:
    input_file_path = Path(cache_dir) / f"data{day}.txt"

    # If file already exists, read it
    if input_file_path.exists():
        return input_file_path.read_text(encoding="utf-8") # utf-8 standard for xml, json

    # Read the authentication cookie. NOTE: this needs to be manually set
    with open("session_cookie") as cookie_file, open("identity") as identity_file:
        # Read cookie on the format >> session:"sdafasdf768ava78ccsdc687acdsc768" <<
        cookie = cookie_file.read()
        cookie = cookie.split(':')
        cookie = {cookie[0]: (cookie[1])[1:-1]}

        # Read identity. Good curtesy if this script misbehaves.
        identity = identity_file.read()

        # Request input data from AOC website
        url = f"https://adventofcode.com/{year}/day/{day}/input"
        response = requests.get(
            url=url,
            cookies=cookie,
            headers={"User-Agent": identity},
            timeout=15
        )
        response.raise_for_status() # Raises error if request fails

        # Write to cache 
        text = response.text
        input_file_path.write_text(text, encoding="utf-8")

        return text

def init_repo():
    for file_name in init_files_to_create:
        file = open(file_name, 'a')
        file.close()
    
    for file_name in init_directories_to_create:
        path = Path(file_name)
        if not path.exists():
            path.mkdir(parents=True)

def get_path(day: int) -> Path:
    return Path("code") / f"code{day}.py"


def create_day(day: int):
    init_repo()

    # Ensure code file exists
    code_path = get_path(day)
    if not code_path.exists():
        with open("day_template.py") as template_file:
            code_path.write_text(template_file.read())
    
    read_input(2026,day)

def run_day(day: int, use_sample):
    create_day(day)
    code_path = get_path(day)
    if not use_sample:
        data = read_input(2026,day)
    else:
        data = read_sample()

    # Spec is a sort of blueprint - apparently it defines how path should be handled, which "loader" (whatever that means)
    spec = importlib.util.spec_from_file_location(code_path.stem,code_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load spec from {code_path}")

    # Loaded into python it's called a module
    module = importlib.util.module_from_spec(spec) 
    spec.loader.exec_module(module)

    run_function = getattr(module, "run")
    if not callable(run_function):
        raise AttributeError(f"{code_path.name} has no callable 'run'")

    print("===================================")
    print(f"Executing day {day}.")

    t0 = time.perf_counter()
    output_part_1, output_part_2 = run_function(data) # performs "run"
    elapsed_ms = (time.perf_counter() - t0) * 1000
    
    print(f"=== Day {day} took {elapsed_ms:.5f} ms. Data: {"sample" if use_sample else "input"}")
    print(f" >  Part 1: {output_part_1}")
    print(f" >  Part 2: {output_part_2}")

# Argument parser, so we can run it from terminal smoothly
def main() -> None:
    # The idea is: python main.py run 1 -s
    parser = argparse.ArgumentParser(description="Advend of Code 2026 Runner")
    sub = parser.add_subparsers(dest="command", required=True)

    new_p = sub.add_parser("new", help="Create files for a day")
    new_p.add_argument("day", type=int)

    run_p = sub.add_parser("run", help="Run a day's solution")
    run_p.add_argument("day", type=int)
    run_p.add_argument("-s", "--sample", action="store_true", help="Use sample input") # "-" mean optional, if present stores a value "true"

    # Parse user input and adjust behaviour
    args = parser.parse_args()
    if args.command == "new":
        create_day(args.day)
    elif args.command == "run":
        run_day(args.day, use_sample=args.sample)

if __name__ == "__main__":
    main()