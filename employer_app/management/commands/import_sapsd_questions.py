import json
from django.core.management.base import BaseCommand
from employer_app.models import SAPSDQuestion
QUESTIONS = [
  {
    "question_id": "sap_fresher_1",
    "question_text_full": "What is the time complexity of accessing an element in an array by index?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Arrays & Time Complexity",
    "options": [
      "O(n)",
      "O(log n)",
      "O(1)",
      "O(n log n)"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_fresher_2",
    "question_text_full": "Which algorithm can be used to find two numbers in an array that sum up to a target value?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Arrays & Pointers",
    "options": [
      "Brute force",
      "Two-pointer approach",
      "Bubble sort",
      "DFS"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_3",
    "question_text_full": "What technique is commonly used to find a continuous subarray with a given sum in an array of positive numbers?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Arrays & Sliding Window",
    "options": [
      "Sliding window",
      "Binary search",
      "Merge sort",
      "Backtracking"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_4",
    "question_text_full": "Which algorithm helps find the maximum sum of a contiguous subarray efficiently?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Quick sort",
      "Kadane’s algorithm",
      "BFS",
      "DFS"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_5",
    "question_text_full": "What operation merges overlapping intervals in a list of intervals?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Intervals",
    "options": [
      "Sorting and merging",
      "Hashing",
      "Dynamic programming",
      "Binary search"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_6",
    "question_text_full": "How do you rotate an array to the right by k steps in-place?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Arrays",
    "options": [
      "Use extra array",
      "Rotate one by one",
      "Reverse array sections",
      "Heap sort"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_fresher_7",
    "question_text_full": "What is the method to reverse a string in most programming languages?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Two-pointer swapping",
      "Recursion",
      "Sorting",
      "Hashing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_8",
    "question_text_full": "How do you check if two strings are anagrams of each other?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Check length only",
      "Sort and compare",
      "Reverse and compare",
      "Use hash set"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_9",
    "question_text_full": "What technique is used to find the longest palindrome substring in a given string?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Expand around center",
      "Dynamic programming",
      "Sorting",
      "BFS"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_10",
    "question_text_full": "What is the approach to find the longest common prefix among an array of strings?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Horizontal scanning",
      "Vertical scanning",
      "Binary search",
      "Trie"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_11",
    "question_text_full": "How do you compress a string by replacing consecutive repeated characters with the character and count?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Huffman coding",
      "Run-length encoding",
      "Base64 encoding",
      "Hashing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_12",
    "question_text_full": "Which data structure is used to validate if parentheses in a string are balanced?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Stacks",
    "options": [
      "Queue",
      "Stack",
      "Linked list",
      "Heap"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_13",
    "question_text_full": "What is the key characteristic of a singly linked list?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Linked Lists",
    "options": [
      "Each node points to previous node",
      "Nodes are doubly linked",
      "Each node points to next node only",
      "Nodes are stored in arrays"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_fresher_14",
    "question_text_full": "Which algorithm can detect a cycle in a linked list?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Linked Lists",
    "options": [
      "BFS",
      "DFS",
      "Floyd’s cycle-finding algorithm",
      "Topological sort"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_fresher_15",
    "question_text_full": "How do you merge two sorted linked lists into one sorted linked list?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Linked Lists",
    "options": [
      "Recursion only",
      "Two-pointer merging",
      "Sorting after concatenation",
      "Using stacks"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_16",
    "question_text_full": "What is the method to reverse a singly linked list?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Linked Lists",
    "options": [
      "Recursion",
      "Using stack",
      "Iterative pointer reversal",
      "Sorting"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_fresher_17",
    "question_text_full": "How can you find the middle node in a linked list in one pass?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Linked Lists",
    "options": [
      "Count nodes first",
      "Slow and fast pointer technique",
      "Hashing nodes",
      "Use stack"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_18",
    "question_text_full": "Which data structure supports LIFO operations and can be implemented using arrays or linked lists?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Stacks",
    "options": [
      "Queue",
      "Stack",
      "Tree",
      "Graph"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_19",
    "question_text_full": "What algorithm helps validate parentheses using a stack?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Stacks",
    "options": [
      "Brute force",
      "Matching pairs check",
      "Binary search",
      "Hashing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_20",
    "question_text_full": "What data structure follows FIFO order and can be implemented using arrays or linked lists?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Queues",
    "options": [
      "Stack",
      "Queue",
      "Tree",
      "Heap"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_21",
    "question_text_full": "What technique finds the maximum value in each sliding window of an array?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Sliding Window",
    "options": [
      "Priority queue",
      "Deque-based approach",
      "Sorting each window",
      "Binary search"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_22",
    "question_text_full": "Which stack design supports retrieving the minimum element in constant time?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Stacks",
    "options": [
      "Regular stack",
      "Min stack",
      "Max stack",
      "Heap"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_23",
    "question_text_full": "Which tree traversal visits nodes in left-root-right order?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Trees",
    "options": [
      "Preorder",
      "Postorder",
      "Inorder",
      "Level order"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_fresher_24",
    "question_text_full": "What property defines a binary search tree for insertion and search?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Trees",
    "options": [
      "Left child > node > right child",
      "Left child < node < right child",
      "All nodes equal",
      "Random ordering"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_25",
    "question_text_full": "Which algorithm finds the lowest common ancestor of two nodes in a binary tree?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Trees",
    "options": [
      "BFS",
      "Recursive traversal",
      "DFS with stack",
      "Level order traversal"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_26",
    "question_text_full": "What graph traversal method uses a queue and explores neighbors level by level?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "DFS",
      "BFS",
      "Dijkstra",
      "Topological sort"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_27",
    "question_text_full": "Which graph traversal method uses recursion or a stack and explores as far as possible along each branch?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "BFS",
      "DFS",
      "Dijkstra",
      "Prim’s algorithm"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_28",
    "question_text_full": "How do you detect a cycle in a directed graph?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "DFS with recursion stack",
      "BFS",
      "Topological sort",
      "Dijkstra"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_29",
    "question_text_full": "How do you find the number of connected components in an undirected graph?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "DFS or BFS traversal counting",
      "Sorting edges",
      "Binary search",
      "Priority queue"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_30",
    "question_text_full": "Which simple sorting algorithm repeatedly swaps adjacent elements if they are in the wrong order?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Sorting",
    "options": [
      "Merge sort",
      "Quick sort",
      "Bubble sort",
      "Heap sort"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_fresher_31",
    "question_text_full": "What efficient sorting algorithm uses divide-and-conquer by splitting arrays and merging sorted halves?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Sorting",
    "options": [
      "Quick sort",
      "Merge sort",
      "Bubble sort",
      "Selection sort"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_32",
    "question_text_full": "Which searching algorithm efficiently finds an element in a sorted array?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Searching",
    "options": [
      "Linear search",
      "Binary search",
      "BFS",
      "DFS"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_33",
    "question_text_full": "How do you search for an element in a rotated sorted array?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Searching",
    "options": [
      "Linear search",
      "Modified binary search",
      "BFS",
      "Quick sort"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_34",
    "question_text_full": "What is the base case and recurrence relation for computing Fibonacci numbers?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "F(n) = F(n-1) * F(n-2)",
      "F(n) = F(n-1) + F(n-2)",
      "F(n) = F(n-1) - F(n-2)",
      "F(n) = F(n-1) / F(n-2)"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_35",
    "question_text_full": "Which dynamic programming problem counts the number of ways to climb stairs with 1 or 2 steps?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Fibonacci",
      "Climbing stairs problem",
      "Knapsack",
      "Coin change"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_36",
    "question_text_full": "How do you determine the minimum number of coins needed to make a target sum?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Knapsack problem",
      "Coin change problem",
      "Longest increasing subsequence",
      "Binary search"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_37",
    "question_text_full": "Which algorithm finds the longest increasing subsequence in an array?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Brute force",
      "Dynamic programming with binary search",
      "BFS",
      "Quick sort"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_38",
    "question_text_full": "What problem involves choosing items with weights and values to maximize value within a capacity?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "0/1 knapsack problem",
      "Coin change",
      "Traveling salesman",
      "Longest common subsequence"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_39",
    "question_text_full": "Which data structure enables constant time look-up for the two-sum problem?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Hash Maps",
    "options": [
      "Array",
      "Linked list",
      "Hash map",
      "Stack"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_fresher_40",
    "question_text_full": "How can you group a list of strings that are anagrams of each other?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings & Hash Maps",
    "options": [
      "Using hash map with sorted characters as key",
      "Sorting entire list",
      "BFS",
      "DFS"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_41",
    "question_text_full": "How do you find a subarray whose sum equals a given target using hashing?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Hash Maps & Arrays",
    "options": [
      "Prefix sum with hash map",
      "Sorting",
      "Binary search",
      "Sliding window"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_42",
    "question_text_full": "What is the simplest method to check if a number is prime?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Number Theory",
    "options": [
      "Trial division up to square root",
      "Sieve of Eratosthenes",
      "Hashing",
      "Sorting"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_43",
    "question_text_full": "Which operation counts the number of set bits in a binary representation of a number?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Bit Manipulation",
    "options": [
      "Bitwise AND",
      "Brian Kernighan’s algorithm",
      "Binary search",
      "Sorting"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_44",
    "question_text_full": "How can you check if a number is a power of two using bit manipulation?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Bit Manipulation",
    "options": [
      "n & (n-1) == 0",
      "n | (n-1) == 0",
      "n << 1 == 0",
      "n ^ (n-1) == 0"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_45",
    "question_text_full": "Which bitwise operation finds common set bits between two numbers?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Bit Manipulation",
    "options": [
      "Bitwise OR",
      "Bitwise XOR",
      "Bitwise AND",
      "Bitwise NOT"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_fresher_46",
    "question_text_full": "How do you find a duplicate number in an array where numbers are within a certain range?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Arrays",
    "options": [
      "Sorting and checking",
      "Floyd’s tortoise and hare",
      "Hash map",
      "DFS"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_47",
    "question_text_full": "What algorithm identifies the top k frequent elements in an array?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Heaps",
    "options": [
      "Sorting",
      "Heap (priority queue)",
      "BFS",
      "DFS"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_48",
    "question_text_full": "How do you verify if a partially filled Sudoku board is valid?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Backtracking",
    "options": [
      "Check only rows",
      "Check rows, columns, and boxes",
      "Check only columns",
      "Check diagonals"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_fresher_49",
    "question_text_full": "What process converts a binary tree into a string representation and back?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Trees",
    "options": [
      "Serialization and deserialization",
      "BFS",
      "DFS",
      "Traversal"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_fresher_50",
    "question_text_full": "Which data structure implements a cache with eviction of least recently used items?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Data Structures",
    "options": [
      "Stack",
      "Queue",
      "LRU cache",
      "Hash map"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_1",
    "question_text_full": "Which technique helps compute sums of subarrays efficiently by using precomputed sums?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Prefix Sums",
    "options": [
      "Prefix sum",
      "Kadane’s algorithm",
      "Sliding window",
      "Backtracking"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_intermediate_2",
    "question_text_full": "What is the time complexity of computing prefix sums for an array of size n?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Arrays & Time Complexity",
    "options": [
      "O(n²)",
      "O(log n)",
      "O(n)",
      "O(1)"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_3",
    "question_text_full": "Which algorithm is used to find the maximum sum of a contiguous subarray?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Kadane’s algorithm",
      "Binary search",
      "Dynamic programming",
      "Quick sort"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_intermediate_4",
    "question_text_full": "Kadane’s algorithm solves the maximum subarray sum problem in what time complexity?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "O(n)",
      "O(n log n)",
      "O(n²)",
      "O(log n)"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_intermediate_5",
    "question_text_full": "Which approach uses two pointers moving over the array to find continuous subarrays matching a condition?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Sliding Window",
    "options": [
      "Sliding window",
      "Depth-first search",
      "Merge sort",
      "Heap sort"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_intermediate_6",
    "question_text_full": "Sliding window technique is best suited for arrays with:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Sliding Window",
    "options": [
      "Negative numbers only",
      "Only positive numbers",
      "Random unsorted numbers",
      "Only sorted numbers"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_7",
    "question_text_full": "What algorithmic approach uses two indices starting at different ends of an array and moving toward each other?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Two-Pointers",
    "options": [
      "Binary search",
      "Two-pointer approach",
      "Quick sort",
      "Dynamic programming"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_8",
    "question_text_full": "The two-pointer approach is mostly used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Two-Pointers",
    "options": [
      "Reverse arrays",
      "Search in balanced trees",
      "Find pairs in sorted arrays",
      "Perform mergesort"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_9",
    "question_text_full": "What method merges overlapping intervals by sorting them first?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Intervals",
    "options": [
      "Hashing",
      "Sorting and merging",
      "Backtracking",
      "Greedy coloring"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_10",
    "question_text_full": "To merge intervals, after sorting by start time, what is the next step?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Intervals",
    "options": [
      "Use recursion",
      "Merge intervals with overlapping ranges",
      "Apply dynamic programming",
      "Count overlaps only"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_11",
    "question_text_full": "Which search algorithm is adapted to rotated sorted arrays?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Searching",
    "options": [
      "Linear search",
      "Binary search",
      "Modified binary search",
      "Jump search"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_12",
    "question_text_full": "Modified binary search differs from normal binary search because it:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Searching",
    "options": [
      "Works only on unsorted arrays",
      "Handles arrays rotated at unknown pivot",
      "Has linear complexity",
      "Uses hashing internally"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_13",
    "question_text_full": "Which sorting algorithm places each element at its correct index by swapping?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Sorting",
    "options": [
      "Quick sort",
      "Bubble sort",
      "Cyclic sort",
      "Merge sort"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_14",
    "question_text_full": "Cyclic sort is best used when the array contains:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Sorting",
    "options": [
      "Negative numbers",
      "Distinct numbers in a given range",
      "Random floats",
      "Strings"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_15",
    "question_text_full": "Which approach chooses local optima to reach a global optimum?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Greedy Algorithms",
    "options": [
      "Dynamic programming",
      "Greedy algorithm",
      "Backtracking",
      "Brute force"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_16",
    "question_text_full": "Greedy algorithms generally do not work well for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Greedy Algorithms",
    "options": [
      "Fractional knapsack",
      "Activity selection",
      "0/1 knapsack problem",
      "Huffman coding"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_17",
    "question_text_full": "Which technique solves problems by storing subproblem results to avoid recomputation?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Greedy algorithm",
      "Dynamic programming",
      "Divide and conquer",
      "Sliding window"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_18",
    "question_text_full": "Memoization is an optimization technique used in:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Backtracking",
      "Dynamic programming",
      "Sorting",
      "Searching"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_19",
    "question_text_full": "Which technique tries all possible solutions by exploring decision trees?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Backtracking",
    "options": [
      "Dynamic programming",
      "Backtracking",
      "Greedy",
      "Binary search"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_20",
    "question_text_full": "Backtracking is particularly useful in problems like:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Backtracking",
    "options": [
      "Sorting arrays",
      "Finding shortest paths",
      "N-Queens problem",
      "Binary search"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_21",
    "question_text_full": "Which data structure supports average constant time look-up of key-value pairs?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Hash Maps",
    "options": [
      "Array",
      "Linked list",
      "Hash map",
      "Stack"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_22",
    "question_text_full": "Hash collisions in hash maps can be resolved by:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Hash Maps",
    "options": [
      "Binary search",
      "Chaining",
      "Sorting",
      "Linear scanning"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_23",
    "question_text_full": "Which data structure manages disjoint sets and supports union and find operations?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Union-Find",
    "options": [
      "Stack",
      "Union-Find",
      "Queue",
      "Trie"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_24",
    "question_text_full": "Union-Find is commonly used in algorithms for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Union-Find",
    "options": [
      "Graph traversal",
      "Cycle detection in undirected graphs",
      "Sorting",
      "String matching"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_25",
    "question_text_full": "Which algorithm finds the shortest path from a source to all nodes in graphs with non-negative edges?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Bellman-Ford",
      "Floyd-Warshall",
      "Dijkstra’s algorithm",
      "BFS"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_26",
    "question_text_full": "Dijkstra’s algorithm uses which data structure for efficient minimum edge selection?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Stack",
      "Queue",
      "Min-heap (priority queue)",
      "Hash map"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_27",
    "question_text_full": "Which algorithm finds shortest paths even with negative weight edges (no negative cycles)?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Dijkstra’s",
      "Bellman-Ford",
      "Floyd-Warshall",
      "Prim’s algorithm"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_28",
    "question_text_full": "Bellman-Ford algorithm detects:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Negative weight cycles",
      "Positive weight cycles",
      "Spanning trees",
      "Longest paths"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_intermediate_29",
    "question_text_full": "Which algorithm computes shortest paths between all pairs of vertices?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Dijkstra’s",
      "Bellman-Ford",
      "Floyd-Warshall",
      "Kruskal’s"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_30",
    "question_text_full": "Floyd-Warshall algorithm uses what technique?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Divide and conquer",
      "Dynamic programming",
      "Greedy",
      "Backtracking"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_31",
    "question_text_full": "Which method orders nodes in a Directed Acyclic Graph such that for every edge uv, u comes before v?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "BFS",
      "Topological sort",
      "DFS",
      "Union-Find"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_32",
    "question_text_full": "Topological sort can be implemented using:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "DFS or BFS with indegrees",
      "Sorting arrays",
      "Hash maps",
      "Priority queues"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_intermediate_33",
    "question_text_full": "Which tree-like structure stores strings, enabling fast prefix queries?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Tries",
    "options": [
      "Trie",
      "Binary Search Tree",
      "Heap",
      "Graph"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_intermediate_34",
    "question_text_full": "Trie is especially efficient for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Tries",
    "options": [
      "Sorting numbers",
      "Longest prefix matching",
      "Shortest path finding",
      "Matrix multiplication"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_35",
    "question_text_full": "Which data structure supports efficient max/min queries over a sliding window?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Monotonic Queue",
    "options": [
      "Stack",
      "Queue",
      "Monotonic queue",
      "Linked list"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_36",
    "question_text_full": "Monotonic queues are often implemented with:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Monotonic Queue",
    "options": [
      "Deque",
      "Stack",
      "Heap",
      "Array"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_intermediate_37",
    "question_text_full": "Which data structure supports retrieving elements based on priority?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Heaps",
    "options": [
      "Stack",
      "Heap",
      "Queue",
      "Linked list"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_38",
    "question_text_full": "A min-heap always maintains the smallest element at:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Heaps",
    "options": [
      "Root",
      "Leaves",
      "Middle",
      "Random position"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_intermediate_39",
    "question_text_full": "Which type of tree maintains sorted order for fast insertion, deletion, and search?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Trees",
    "options": [
      "Binary Search Tree",
      "Trie",
      "Heap",
      "Graph"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_intermediate_40",
    "question_text_full": "Binary Search Trees allow searching in:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Trees",
    "options": [
      "O(1) time",
      "O(n) time",
      "O(log n) time average",
      "O(n²) time"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_intermediate_41",
    "question_text_full": "Which graph traversal method explores nodes level by level?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "BFS",
      "DFS",
      "Dijkstra’s",
      "Kruskal’s"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_intermediate_42",
    "question_text_full": "BFS uses which data structure to keep track of nodes?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Stack",
      "Queue",
      "Heap",
      "Linked list"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_43",
    "question_text_full": "Which operation manipulates bits within integers for efficient computation?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Bit Manipulation",
    "options": [
      "Dynamic programming",
      "Bit manipulation",
      "Greedy",
      "Backtracking"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_44",
    "question_text_full": "Which bitwise operation flips bits?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Bit Manipulation",
    "options": [
      "AND",
      "OR",
      "XOR",
      "NOT"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "sap_intermediate_45",
    "question_text_full": "Which field studies algorithms involving shapes, points, and lines?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Computational Geometry",
    "options": [
      "Graph theory",
      "Computational geometry",
      "Dynamic programming",
      "Number theory"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_46",
    "question_text_full": "What algorithm solves problems like computing the convex hull of points?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Computational Geometry",
    "options": [
      "Kadane’s",
      "Graham scan",
      "Binary search",
      "Bellman-Ford"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_47",
    "question_text_full": "Which algorithm finds substrings within strings efficiently?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Binary search",
      "String matching algorithms",
      "DFS",
      "Heap sort"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_48",
    "question_text_full": "The KMP algorithm improves string matching by using:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Recursion",
      "Preprocessing prefix arrays",
      "Hashing",
      "Sorting"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_49",
    "question_text_full": "Dynamic programming on trees is used to solve problems by:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Ignoring tree structure",
      "Storing solutions of subtrees",
      "Sorting nodes",
      "BFS traversal only"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_intermediate_50",
    "question_text_full": "Tree DP is useful in problems like:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Longest path in DAG",
      "Maximum sum of subtree",
      "Cycle detection",
      "Sorting numbers"
    ],
    "correct_answers": [
      1
    ]
  },
  
  {
    "question_id": "sap_experienced_1",
    "question_text_full": "What data structure is primarily used for efficient prefix-based searches in strings?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Data Structures",
    "options": [
      "Segment Tree",
      "Trie",
      "Fenwick Tree",
      "Heap"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_2",
    "question_text_full": "Which data structure allows efficient range sum queries and point updates?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Data Structures",
    "options": [
      "Binary Indexed Tree (Fenwick Tree)",
      "Disjoint Set Union",
      "Trie",
      "Stack"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_3",
    "question_text_full": "The Union-Find data structure is primarily used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Data Structures",
    "options": [
      "String Matching",
      "Dynamic Programming",
      "Managing disjoint sets",
      "Sorting"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_experienced_4",
    "question_text_full": "Which algorithm finds the shortest path in a graph with negative edges but no negative cycles?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Dijkstra's Algorithm",
      "Bellman-Ford Algorithm",
      "Floyd-Warshall Algorithm",
      "Prim's Algorithm"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_5",
    "question_text_full": "What algorithm is used to order nodes in a Directed Acyclic Graph?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Topological Sort",
      "BFS",
      "DFS",
      "Quick Sort"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_6",
    "question_text_full": "Advanced dynamic programming often employs which technique to avoid redundant calculations?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Recursion without memoization",
      "Memoization",
      "Greedy selection",
      "Binary search"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_7",
    "question_text_full": "Which technique involves trying all possible solutions to solve constraint satisfaction problems?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Backtracking",
    "options": [
      "Dynamic Programming",
      "Backtracking",
      "Greedy Algorithm",
      "Divide and Conquer"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_8",
    "question_text_full": "Which of the following is not a standard advanced sorting algorithm?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Sorting",
    "options": [
      "TimSort",
      "Merge Sort",
      "Counting Sort",
      "Radix Sort"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_experienced_9",
    "question_text_full": "The Sliding Window Maximum problem is efficiently solved using:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Data Structures",
    "options": [
      "Segment Tree",
      "Heap",
      "Monotonic Queue",
      "Stack"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_experienced_10",
    "question_text_full": "The KMP algorithm improves substring search by using:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Hashing",
      "Prefix Function",
      "Suffix Array",
      "Trie"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_11",
    "question_text_full": "Rabin-Karp string matching algorithm uses which concept to find substrings?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Rolling Hash",
      "Backtracking",
      "Trie traversal",
      "Dynamic programming"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_12",
    "question_text_full": "Z-Algorithm is primarily used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Pattern searching in strings",
      "Graph traversal",
      "Calculating matrix exponentiation",
      "Sorting arrays"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_13",
    "question_text_full": "Manacher's Algorithm is used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Finding all palindromic substrings",
      "Finding the longest palindromic substring",
      "Sorting strings",
      "Trie operations"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_14",
    "question_text_full": "Matrix Exponentiation helps in computing:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Matrix Operations",
    "options": [
      "Factorials",
      "Fibonacci numbers in logarithmic time",
      "Sorting matrices",
      "Matrix multiplication in O(1)"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_15",
    "question_text_full": "Which algorithm is useful for word search puzzles using prefix-based search?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Tries",
    "options": [
      "Segment Tree",
      "Trie-based Word Search",
      "Binary Search",
      "Heap"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_16",
    "question_text_full": "Palindrome Partitioning II aims to minimize:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "The total number of substrings",
      "The number of palindrome substrings",
      "The cuts needed to partition into palindromes",
      "The length of the longest substring"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_experienced_17",
    "question_text_full": "Word Ladder II problem involves finding:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs & BFS",
    "options": [
      "Longest increasing subsequence",
      "Shortest transformation sequence between two words",
      "Maximum palindrome substring",
      "Longest common prefix"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_18",
    "question_text_full": "The Maximal Rectangle problem is solved on:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Binary arrays",
      "Graphs",
      "Binary matrix",
      "Linked lists"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "sap_experienced_19",
    "question_text_full": "Which method is used to convert a binary tree into a string and vice versa?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Trees",
    "options": [
      "Serialization and Deserialization",
      "Traversal only",
      "Sorting",
      "Dynamic Programming"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_20",
    "question_text_full": "The Largest Divisible Subset problem finds subsets where:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Each element divides the next",
      "Subsets have unique elements",
      "Subsets are sorted",
      "Sum is maximum"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_21",
    "question_text_full": "Distinct Subsequences count:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Total subsequences equal to a given sequence",
      "Maximum subsequences in a string",
      "Palindromic subsequences",
      "Substrings only"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_22",
    "question_text_full": "Interleaving String problem checks if one string is formed by:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Concatenating two strings",
      "Interleaving characters from two strings",
      "Substring matching",
      "Palindrome formation"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_23",
    "question_text_full": "Jump Game II seeks to find:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Greedy Algorithms",
    "options": [
      "Maximum jumps",
      "Minimum jumps to reach end",
      "Longest jump sequence",
      "Number of ways to jump"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_24",
    "question_text_full": "Best Time to Buy and Sell Stock IV problem is solved using:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic Programming",
    "options": [
      "Sliding window",
      "Dynamic programming with transaction limits",
      "Greedy approach",
      "Sorting"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_25",
    "question_text_full": "Which data structure supports priority-based retrieval?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Heaps",
    "options": [
      "Heap",
      "Trie",
      "Stack",
      "Queue"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_26",
    "question_text_full": "Which graph concept deals with shortest path computations and cycle detection?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Graph Theory (Advanced)",
      "Sorting algorithms",
      "Backtracking",
      "String matching"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_27",
    "question_text_full": "Bit Manipulation techniques are most useful for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Bit Manipulation",
    "options": [
      "Handling strings",
      "Optimizing arithmetic operations",
      "Graph traversal",
      "Tree traversal"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_28",
    "question_text_full": "Advanced recursion techniques often require:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Recursion",
    "options": [
      "Tail recursion optimization",
      "Iterative loops only",
      "Greedy heuristics",
      "Sorting"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_29",
    "question_text_full": "Which technique improves search efficiency in sorted arrays?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Searching",
    "options": [
      "Linear search",
      "Binary search",
      "Bubble sort",
      "Hashing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_30",
    "question_text_full": "Which string manipulation technique involves complex pattern matching?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Strings",
    "options": [
      "Rabin-Karp",
      "KMP",
      "Z-Algorithm",
      "All of the above"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "sap_experienced_31",
    "question_text_full": "Game Theory is used to analyze:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Game Theory",
    "options": [
      "Algorithms for sorting",
      "Strategic interactions and optimal moves",
      "Graph traversals",
      "Dynamic programming only"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_32",
    "question_text_full": "Advanced greedy algorithms may fail in:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Greedy Algorithms",
    "options": [
      "Fractional knapsack",
      "0/1 knapsack",
      "Huffman coding",
      "Activity selection"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_33",
    "question_text_full": "Which self-balancing tree uses rotations to maintain balance?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Data Structures",
    "options": [
      "AVL tree",
      "Binary Search Tree",
      "Trie",
      "Heap"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_34",
    "question_text_full": "Floyd-Warshall algorithm is an example of:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Greedy algorithm",
      "Dynamic programming on graphs",
      "Backtracking",
      "BFS"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_35",
    "question_text_full": "Which algorithm is used for maximum flow problems?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Graphs",
    "options": [
      "Network Flow Algorithms",
      "Bellman-Ford",
      "Quick Sort",
      "Trie Traversal"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_36",
    "question_text_full": "Computational Geometry deals with:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Computational Geometry",
    "options": [
      "Numeric computations",
      "Algorithms involving points, lines, and polygons",
      "Graph traversals",
      "Sorting algorithms"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_37",
    "question_text_full": "Advanced Number Theory includes:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Number Theory",
    "options": [
      "Modular arithmetic",
      "Prime factorization",
      "Euler’s totient function",
      "All of the above"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "sap_experienced_38",
    "question_text_full": "Matrix operations like multiplication can be optimized using:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Matrix Operations",
    "options": [
      "Strassen's Algorithm",
      "Bubble Sort",
      "DFS",
      "Greedy"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_39",
    "question_text_full": "Combinatorics is mainly about:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Combinatorics",
    "options": [
      "Counting and arranging objects",
      "Sorting data",
      "Graph traversal",
      "Dynamic programming"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_40",
    "question_text_full": "Probability and Statistics in algorithms are used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Structures and Algorithms",
    "points": "2",
    "time": "2-00",
    "topic": "Probabilistic Algorithms",
    "options": [
      "Data analysis and randomized algorithms",
      "String matching",
      "Tree traversal",
      "Sorting"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_41",
    "question_text_full": "SQL is primarily used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Databases",
    "points": "2",
    "time": "2-00",
    "topic": "Databases",
    "options": [
      "System programming",
      "Managing and querying databases",
      "Sorting algorithms",
      "Graph algorithms"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_42",
    "question_text_full": "Python programming is known for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Programming Languages",
    "points": "2",
    "time": "2-00",
    "topic": "Programming Languages",
    "options": [
      "Static typing",
      "Dynamic typing and ease of use",
      "Only used for scripting",
      "Complex syntax"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_43",
    "question_text_full": "Java supports:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Programming Languages",
    "points": "2",
    "time": "2-00",
    "topic": "Programming Languages",
    "options": [
      "Platform independence",
      "No object-oriented features",
      "Only functional programming",
      "No multithreading"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_44",
    "question_text_full": "C++ programming is notable for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Programming Languages",
    "points": "2",
    "time": "2-00",
    "topic": "Programming Languages",
    "options": [
      "Object-oriented and procedural paradigms",
      "Only dynamic typing",
      "No support for pointers",
      "No template support"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_45",
    "question_text_full": "Parallel programming aims to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "System Design",
    "points": "2",
    "time": "2-00",
    "topic": "System Design Fundamentals",
    "options": [
      "Execute multiple computations simultaneously",
      "Execute computations sequentially",
      "Avoid concurrency",
      "Only used in web development"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_46",
    "question_text_full": "Concurrency is mainly about:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "System Design",
    "points": "2",
    "time": "2-00",
    "topic": "System Design Fundamentals",
    "options": [
      "Executing multiple tasks simultaneously and managing shared resources",
      "Sorting data",
      "String manipulation",
      "Graph traversal"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_47",
    "question_text_full": "Distributed systems involve:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "System Design",
    "points": "2",
    "time": "2-00",
    "topic": "System Design Fundamentals",
    "options": [
      "Single machine processing",
      "Multiple machines working together",
      "Sorting algorithms",
      "Backtracking"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "sap_experienced_48",
    "question_text_full": "Cache optimization techniques improve:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "System Design",
    "points": "2",
    "time": "2-00",
    "topic": "System Design Fundamentals",
    "options": [
      "CPU speed by better memory access",
      "Sorting speed",
      "Graph traversal",
      "String matching"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_49",
    "question_text_full": "System Design fundamentals include:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "System Design",
    "points": "2",
    "time": "2-00",
    "topic": "System Design Fundamentals",
    "options": [
      "Designing scalable, reliable software systems",
      "Writing algorithms only",
      "Data analysis",
      "Sorting techniques"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "sap_experienced_50",
    "question_text_full": "Which of the following is NOT part of system design considerations?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "System Design",
    "points": "2",
    "time": "2-00",
    "topic": "System Design Fundamentals",
    "options": [
      "Scalability",
      "Data partitioning",
      "Algorithmic complexity",
      "Software maintainability"
    ],
    "correct_answers": [
      2
    ]
  }
]



class Command(BaseCommand):
    help = 'Import SAP SD questions from a JSON file'

    def add_arguments(self, parser):
        parser.add_argument('json_file', type=str, help='Path to the JSON file')

    def handle(self, *args, **kwargs):
        for item in QUESTIONS:
            SAPSDQuestion.objects.update_or_create(
                question_id=item['question_id'],
                defaults={
                    'question_text_full': item['question_text_full'],
                    'question_type': item['question_type'],
                    'difficulty': item['difficulty'],
                    'depth_of_knowledge': item['depth_of_knowledge'],
                    'domain': item['domain'],
                    'points': item['points'],
                    'time': item['time'],
                    'topic': item['topic'],
                    'options': item['options'],
                    'correct_answers': item['correct_answers'],
                }
            )
        self.stdout.write(self.style.SUCCESS('Successfully imported SAP SD questions'))