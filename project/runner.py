import importlib
import inspect
from pathlib import Path

from project.tile_classes import *

ITERATION_LIMIT = 50
PRINT_EACH_ITER = True

def load_all_classes_from_folder(folder_name="Rules"):
    print("Loading rules...")
    folder = Path(folder_name)
    instances = []

    for file in folder.glob("*.py"):
        module_name = f"{folder_name.replace('/', '.')}.{file.stem}"

        if "__init__" in module_name:
            continue

        print("> Loaded rule", module_name)
        module = importlib.import_module(module_name)

        for name, obj in inspect.getmembers(module, inspect.isclass):
            if obj.__module__ == module_name:
                instances.append(obj())
    
    print("Successfully loaded", len(instances), "rules.")
    return instances

def run_rules_on(rules: list[Rule], board: Board) -> bool:
    any_rule_was_run = False

    for rule in rules:
        any_rule_was_run = any_rule_was_run or rule.run(board)

    return any_rule_was_run

def main():
    board = Board()
    board.load_tile_file("project/Boards/board1.txt")
    rules: list[Rule] = load_all_classes_from_folder("project/Rules")

    

    should_continue = run_rules_on(rules, board)

    iters = 0

    while should_continue and board.has_unknowns() and iters < ITERATION_LIMIT:
        iters += 1
        should_continue = run_rules_on(rules, board)

    print(": FINAL BOARD :") 
    print(board)

    if board.has_unknowns():
        if iters == ITERATION_LIMIT:
            print(f"🛑 STOPPED after {iters} iterations (= limit {ITERATION_LIMIT}).")
        else:
            print(f"❌ FAILED after {iters} iterations.")
    else:
        print(f"✔️ SOLVED after {iters} iterations.")
    
main()