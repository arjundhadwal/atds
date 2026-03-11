#!usr/bin/env python3
from atds import Stack, UnorderedListStack
import numpy
import matplotlib.pyplot as plt
import time

"""
stack_comparison.py
"""
"""
After extensive testing it appears that the class Stack increases in a very consistent, linear fashion O(n),
whereas UnorderedListStack increases by some O(n^2) or other polynomial as the graph is concave upwards. It is
also far more inconsistent in timing, however it is always equally as fast or slower than Stack.
"""

__author__ = "Arjun Dhadwal"
__version__ = "03-10-2026"

def testStackPush(s,elements:int):
    start = time.time()
    for i in range(elements):
        s.push(i)
    stop = time.time()
    return stop - start
        
        

def main():
    START, END = 10000, 1000001
    STEP = (END - START) // 500

    x = []
    y_list = []
    y_ul = []

    for test_size in range(START, END, STEP):

        stack1 = Stack()
        stack2 = UnorderedListStack()

        test1 = testStackPush(stack1, test_size)
        test2 = testStackPush(stack2, test_size)

        x.append(test_size)
        y_list.append(test1)
        y_ul.append(test2)

        print(test_size, test1, test2)

    plt.plot(x, y_list, 'ro', label="List Stack")
    plt.plot(x, y_ul, 'bo', label="UnorderedList Stack")

    plt.title("Execution Time vs. Stack Size")
    plt.xlabel("stack size")
    plt.ylabel("exec time (seconds)")
    plt.legend()

    plt.show()

if __name__ == "__main__":
    main()


