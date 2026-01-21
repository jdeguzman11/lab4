# lab4.py

# Starter code for lab 4 in ICS 32 Programming with Software Libraries in Python
# Replace the following placeholders with your information.
# Please see the README in this repository for the requirements of this lab exercise

# Justin DeGuzman
# justicd1@uci.edu
# 72329664

import random

# The default numbers here are generally good enough to create a rich tree. 
# You are free to play with the numbers if you want. Lower numbers will simplify the results,larger numbers will take more time to render and create hundreds of acorns.

TREE_DEPTH = 5
NODE_DEPTH = 5

def tree_builder(nodes:list, level:int, acorn:str) -> list:
    r = random.randrange(1, NODE_DEPTH)
    for i in range(r):
        if level < TREE_DEPTH:
            level_id = f"L{level}-{i}"
            if level_id == acorn:
                level_id += "(acorn)"
            n = [level_id]
            nodes.append(tree_builder(n, level+1, acorn_placer()))
    return nodes


def acorn_placer() -> str:
    return f"L{random.randrange(1,TREE_DEPTH)}-{random.randrange(1,NODE_DEPTH)}"
    

def run():
    tree = tree_builder([], 1, acorn_placer())
    found = []

    for subtree in tree:
        walk(subtree, ["L0-0"], found)

    print(f"You have {len(found)} acorns on your tree!")
    print("They are located on the following branches:")
    for path in found:
        print(path)

    
def walk(subtree, path, found):
    label = subtree[0]
    
    if "(acorn)" in label:
        clean_label = label.replace("(acorn)", "")
        full_path = path + [clean_label]
        found.append(" -> ".join(full_path))
        subtree[0] = clean_label
    else:
        full_path = path + [label]

    for child in subtree[1:]:
        walk(child, full_path, found)


if __name__ == "__main__":
    print("Welcome to PyAcornFinder! \n")
    run()
