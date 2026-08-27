"""
Topic: Stack

Goal: Implement last-in, first-out storage without using `queue.LifoQueue`. Support adding, removing,
and inspecting the top element.

Suggested API: class Stack with push, pop, peek, is_empty, __len__
Requirements: choose and document the exception raised by pop/peek on an empty stack.
Complexity target: O(1) time for every operation and O(n) stored space.
Verification: new stack is empty; push 1,2,3 then pop -> 3,2,1; peek does not remove;
size changes correctly; underflow is handled.
"""
