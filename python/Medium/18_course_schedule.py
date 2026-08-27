"""
Problem: Course Schedule
Courses are labeled `0..num_courses-1`. Each pair `[course, prerequisite]` means the prerequisite
must be finished first. Return whether it is possible to finish every course.

Target API: can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool
Constraints: 1 <= num_courses <= 100_000; 0 <= len(prerequisites) <= 200_000; no duplicate pairs.

Test cases:
1. num_courses=2, prerequisites=[[1,0]] -> True
2. num_courses=2, prerequisites=[[1,0],[0,1]] -> False
3. num_courses=4, prerequisites=[[1,0],[2,1],[3,2]] -> True
4. num_courses=3, prerequisites=[] -> True
"""
