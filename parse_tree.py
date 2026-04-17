#!usr/bin/env python3
"""
parse_tree.py
"""

__author__ = "Arjun D."
__version__ = "2026-04-15"

from atds import BinaryTree, Stack

def build_parse_tree(tokens:list)->BinaryTree:
    bt = BinaryTree(None)
    st = Stack()
    current = bt #pointer to current binary tree
    #
    # st.push(current)
    for token in tokens:
        if token == "(":
            current.insert_left(None) # type: ignore
            st.push(current)
            current = current.get_left_child() # type: ignore
        elif token in ("+-*/"):
            current.set_root_val(token) # type: ignore
            current.insert_right(None) # type: ignore
            st.push(current)
            current = current.get_right_child() # type: ignore
        elif token == ")":
            current = st.pop()
        else:
            current.set_root_val(int(token)) # type: ignore
            current = st.pop()
        print(current)
    return bt

def evaluate(thing):
    operators = { #Yash showed me how to do this. Helps a ton.
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: a / b,
    }
    #know that the top of the tree is always an expression
    current = thing
    if current.get_left_child() != None and current.get_right_child() != None:
        toUse = operators[current.get_root_val()]
        return toUse(evaluate(current.get_left_child()), evaluate(current.get_right_child()))
    elif type(current.get_root_val()) == int: #We love recursion.
        return current.get_root_val() #number



        

def main():
    fpe = "( 2 + ( 5 * 7 ) )"
    fpe = "( ( 40 / 5 ) + ( 4 * 3 ) )"
    tokens = fpe.split(" ") #Create list of tokens
    bt = build_parse_tree(tokens)
    result = evaluate(bt)
    print(result)

if __name__ == "__main__":
    main()