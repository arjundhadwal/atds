#!usr/bin/env python3
from advtop_datastructures.atds import Stack, UnorderedListStack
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

def testStackPop(s,elements:int):
    for i in range(elements):
        s.push(i)
    start=time.time()
    for i in range(elements):
        s.pop()
    stop = time.time()
    return stop-start


def main():
    START, END = 0, 100001
    STEP = (END - START) // 20

    x = []
    y_list = []
    y_list2 = []
    y_ul = []
    y_ul2 = []

    for test_size in range(START, END, STEP):

        stack1 = Stack()
        stack2 = UnorderedListStack()

        test1 = testStackPush(stack1, test_size)
        test1p = testStackPop(stack1, test_size)
        test2 = testStackPush(stack2, test_size)
        test2p = testStackPop(stack2, test_size)

        x.append(test_size)
        y_list.append(test1)
        y_list2.append(test1p)
        y_ul.append(test2)
        y_ul2.append(test2p)

        print(test_size, test1, test2, test1p, test2p)

    plt.plot(x, y_list, 'ro', label="List Stack")
    plt.plot(x, y_ul, 'bo', label="UnorderedList Stack")
    plt.plot(x, y_list2, "rv", label = "List Stack Pop")
    plt.plot(x, y_ul2, "bv", label = "ULStack Pop")
    
    m1, b1 = numpy.polyfit(x, y_list, deg=1)
    m2, b2 = numpy.polyfit(x, y_ul, deg=1)
    m3, b3 = numpy.polyfit(x, y_list2, deg=1)
    m4, b4 = numpy.polyfit(x, y_ul2, deg=1)

    plt.axline((0,b1),slope=m1, color="red", label="ListStackPush Best Fit")
    plt.axline((0,b2),slope=m2, color="blue", label="ULStackPush Best Fit")
    plt.axline((0,b3),slope=m3, color="red", linestyle="--", label="ListStackPop Best Fit")
    plt.axline((0,b4),slope=m4, color="blue", linestyle="--", label="ULStackPop Best Fit")

    plt.title("Execution Time vs. Stack Size")
    plt.xlabel("stack size")
    plt.ylabel("exec time (seconds)")
    plt.legend()

    plt.show()

if __name__ == "__main__":
    main()


