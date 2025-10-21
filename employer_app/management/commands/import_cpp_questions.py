from django.core.management.base import BaseCommand
from employer_app.models import CppQuestion

QUESTIONS = [
    {
        "question_id": "cpp_basic_1",
        "question_text_full": "What is the output of the following code snippet?\n\n```cpp\n#include <iostream>\nint main() {\n\tstd::cout << \"Hello, World!\";\n\treturn 0;\n}\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Output & Syntax",
        "options": [
            "HelloWorld!",
            "Hello, World!",
            "Hello World",
            "Error"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_basic_2",
        "question_text_full": "Which of the following is a valid way to declare an integer variable in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Variables & Naming",
        "options": [
            "int 1num;",
            "int num-1;",
            "int num1;",
            "int num 1;"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cpp_basic_3",
        "question_text_full": "What is the result of the expression `5 + 2 * 3` in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Operators",
        "options": [
            "11",
            "16",
            "21",
            "9"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_4",
        "question_text_full": "Which of the following is a valid conditional statement in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Control Flow",
        "options": [
            "if (x > 5)",
            "if x > 5 then",
            "if x > 5:",
            "if x > 5 { }"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_5",
        "question_text_full": "How many times will the following loop run?\n\n```cpp\nfor(int i = 0; i < 5; i++) {}\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Loops",
        "options": [
            "4",
            "5",
            "Infinite",
            "0"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_basic_6",
        "question_text_full": "What will the output of the following code be?\n\n```cpp\nint factorial(int n) {\n\tif(n == 0) return 1;\n\treturn n * factorial(n-1);\n}\nstd::cout << factorial(3);\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Recursion",
        "options": [
            "9",
            "3",
            "6",
            "1"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cpp_basic_7",
        "question_text_full": "Which of the following declares a pointer to an integer?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Pointers",
        "options": [
            "int ptr*;",
            "int *ptr;",
            "pointer int ptr;",
            "int &ptr;"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_basic_8",
        "question_text_full": "What is the output of the following code snippet?\n\n```cpp\nint arr[] = {1, 2, 3};\nstd::cout << arr[1];\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Arrays",
        "options": [
            "1",
            "2",
            "0",
            "3"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_basic_9",
        "question_text_full": "Which operator is used to allocate dynamic memory in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Memory Management",
        "options": [
            "new",
            "malloc",
            "alloc",
            "create"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_10",
        "question_text_full": "Which STL container allows fast insertion and deletion at both ends?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "STL Containers",
        "options": [
            "vector",
            "deque",
            "queue",
            "list"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_basic_11",
        "question_text_full": "What is the time complexity of accessing an element in a vector by index?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Time Complexity",
        "options": [
            "O(n)",
            "O(1)",
            "O(log n)",
            "O(n log n)"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_basic_12",
        "question_text_full": "What data structure uses LIFO (Last In First Out) principle?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "Stack",
            "Queue",
            "Linked List",
            "Array"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_13",
        "question_text_full": "Which of the following correctly declares a queue in STL?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "STL Containers",
        "options": [
            "std::queue<int> q;",
            "std::vector<int> q;",
            "std::stack<int> q;",
            "std::list<int> q;"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_14",
        "question_text_full": "Which traversal method visits nodes in the order: left subtree, root, right subtree?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Trees",
        "options": [
            "Inorder",
            "Preorder",
            "Postorder",
            "Level Order"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_15",
        "question_text_full": "Which sorting algorithm has an average time complexity of O(n log n)?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Sorting Algorithms",
        "options": [
            "Merge Sort",
            "Bubble Sort",
            "Selection Sort",
            "Insertion Sort"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_16",
        "question_text_full": "What is the result of binary search on a sorted array when the target is not present?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Searching Algorithms",
        "options": [
            "Returns -1 or invalid index",
            "Returns index of closest element",
            "Returns the first element",
            "Returns the last element"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_17",
        "question_text_full": "Which of the following is NOT a valid use of the 'auto' keyword in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Type Deduction",
        "options": [
            "auto 3num = 7;",
            "auto x = 5;",
            "auto y = 3.14;",
            "auto func() -> int;"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_18",
        "question_text_full": "What does the 'const' keyword before a variable indicate?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Keywords",
        "options": [
            "Variable value cannot be changed",
            "Variable value can be changed",
            "Variable is global",
            "Variable is static"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_19",
        "question_text_full": "Which STL container stores elements in sorted order and allows unique elements only?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "STL Containers",
        "options": [
            "set",
            "vector",
            "map",
            "unordered_set"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_20",
        "question_text_full": "Which of the following smart pointers is exclusive and cannot be copied?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Smart Pointers",
        "options": [
            "unique_ptr",
            "shared_ptr",
            "weak_ptr",
            "raw pointer"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_21",
        "question_text_full": "What is the output of this code?\n\n```cpp\nint x = 10;\nint* p = &x;\nstd::cout << *p;\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Pointers",
        "options": [
            "Address of x",
            "10",
            "Compilation error",
            "Garbage value"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_basic_22",
        "question_text_full": "Which STL container allows key-value pairs?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "STL Containers",
        "options": [
            "map",
            "vector",
            "stack",
            "set"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_23",
        "question_text_full": "Which of the following is a correct way to declare a function that returns nothing?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Functions",
        "options": [
            "void func();",
            "int func(void);",
            "void func(int);",
            "func void();"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_24",
        "question_text_full": "What will be the output of the following?\n\n```cpp\nint a = 5, b = 3;\nstd::cout << a % b;\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Operators",
        "options": [
            "2",
            "1",
            "0",
            "3"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_25",
        "question_text_full": "What is the output of the following snippet?\n\n```cpp\nstd::string s = \"abc\";\nstd::cout << s.size();\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Strings",
        "options": [
            "4",
            "3",
            "2",
            "Compilation error"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_basic_26",
        "question_text_full": "Which of the following is NOT a looping statement in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Loops",
        "options": [
            "until",
            "for",
            "while",
            "do-while"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_27",
        "question_text_full": "What is the default access specifier for members of a class in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Object-Oriented Programming",
        "options": [
            "private",
            "public",
            "protected",
            "friend"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_28",
        "question_text_full": "Which of these is a valid way to declare a reference in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "References",
        "options": [
            "int &ref = var;",
            "int ref& = var;",
            "int &ref();",
            "int &ref var;"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_29",
        "question_text_full": "Which of the following operators is used to access members of a pointer to an object?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Pointers",
        "options": [
            "->",
            ".",
            "&",
            "*"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_30",
        "question_text_full": "What will the following code print?\n\n```cpp\nint a = 10;\nint b = 20;\nstd::swap(a, b);\nstd::cout << a << \" \" << b;\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Functions",
        "options": [
            "20 10",
            "10 20",
            "0 0",
            "Compilation error"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_31",
        "question_text_full": "What does STL stand for?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "STL",
        "options": [
            "Standard Template Library",
            "Simple Type List",
            "Standard Type List",
            "Simple Template Library"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_32",
        "question_text_full": "Which STL container is implemented as a doubly linked list?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "STL Containers",
        "options": [
            "list",
            "vector",
            "deque",
            "stack"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_33",
        "question_text_full": "Which STL algorithm sorts elements in a container?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "STL Algorithms",
        "options": [
            "sort()",
            "find()",
            "copy()",
            "merge()"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_34",
        "question_text_full": "What is the output of this code snippet?\n\n```cpp\nint x = 5;\nstd::cout << ++x;\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Operators",
        "options": [
            "6",
            "5",
            "4",
            "Compilation error"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_35",
        "question_text_full": "Which keyword is used to define a constant pointer in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Keywords",
        "options": [
            "const",
            "constexpr",
            "static",
            "volatile"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_36",
        "question_text_full": "What kind of tree is a Binary Search Tree (BST)?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Trees",
        "options": [
            "A tree where left child is smaller and right child is larger than the node",
            "A tree where each node has exactly two children",
            "A tree with only left children",
            "A balanced tree only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_37",
        "question_text_full": "What is the output of the following?\n\n```cpp\nstd::cout << (5 & 3);\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Bitwise Operations",
        "options": [
            "1",
            "7",
            "2",
            "0"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_38",
        "question_text_full": "Which algorithm technique divides the problem into smaller subproblems and merges the results?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Divide and Conquer",
            "Greedy",
            "Backtracking",
            "Dynamic Programming"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_39",
        "question_text_full": "Which of the following algorithms is an example of a greedy algorithm?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Dijkstra’s shortest path",
            "Merge Sort",
            "Binary Search",
            "DFS"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_40",
        "question_text_full": "What does the 'friend' keyword do in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Object-Oriented Programming",
        "options": [
            "Declares a function/class that can access private members",
            "Makes a class public",
            "Creates a new object",
            "Declares a template"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_41",
        "question_text_full": "Which container is best suited for fast random access?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "STL Containers",
        "options": [
            "vector",
            "list",
            "map",
            "set"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_42",
        "question_text_full": "What is the return type of the `main()` function in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Functions",
        "options": [
            "int",
            "void",
            "float",
            "char"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_43",
        "question_text_full": "What is the size of an `int` data type in most 64-bit systems?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Data Types",
        "options": [
            "4 bytes",
            "2 bytes",
            "8 bytes",
            "Depends on compiler"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_44",
        "question_text_full": "What happens if you try to access an array element out of bounds?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Arrays",
        "options": [
            "Undefined behavior",
            "Compilation error",
            "Runtime error guaranteed",
            "Returns 0"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_45",
        "question_text_full": "What will be the output of this code?\n\n```cpp\nint arr[3] = {1,2,3};\nstd::cout << sizeof(arr)/sizeof(arr[0]);\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Arrays",
        "options": [
            "3",
            "2",
            "4",
            "Compilation error"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_46",
        "question_text_full": "Which of the following represents a binary tree traversal method that visits nodes level by level?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Trees",
        "options": [
            "Level Order",
            "Preorder",
            "Inorder",
            "Postorder"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_47",
        "question_text_full": "What does the `nullptr` keyword represent?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Pointers",
        "options": [
            "Null pointer constant",
            "Integer zero",
            "Boolean false",
            "Empty string"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_48",
        "question_text_full": "What does the `override` keyword do in C++11?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Object-Oriented Programming",
        "options": [
            "Replaces the base class method in derived class",
            "Declares a pure virtual function",
            "Deletes a function",
            "Marks a function as virtual"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_49",
        "question_text_full": "Which function is used to get the current size of a vector?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "STL Containers",
        "options": [
            "size()",
            "length()",
            "count()",
            "capacity()"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_basic_50",
        "question_text_full": "What will the following code print?\n\n```cpp\nclass A {\npublic:\n\tvoid display() { std::cout << \"A\"; }\n};\n\nclass B : public A {\npublic:\n\tvoid display() { std::cout << \"B\"; }\n};\n\nint main() {\n\tA* a = new B();\n\ta->display();\n}\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C++ Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Object-Oriented Programming",
        "options": [
            "A",
            "B",
            "Compilation error",
            "Runtime error"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_1",
        "question_text_full": "What is the output of the following code snippet for string concatenation?\n\n```cpp\nstd::string s1 = \"Hello\", s2 = \"World\";\nstd::cout << s1 + s2;\n```",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Strings",
        "options": [
            "Hello World",
            "HelloWorld",
            "Hello+World",
            "Compilation error"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_2",
        "question_text_full": "Which of the following is a valid use of the two-pointer technique?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Algorithms",
        "options": [
            "Finding pairs in a sorted array with a given sum",
            "Sorting an array",
            "Finding the maximum element",
            "Calculating factorial"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_3",
        "question_text_full": "What is the sliding window technique mainly used for?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Algorithms",
        "options": [
            "Sorting arrays",
            "Optimizing brute force substring search",
            "Allocating dynamic memory",
            "Counting number of elements"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_4",
        "question_text_full": "Which of these is a base case for recursion?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Recursion",
        "options": [
            "When the function calls itself",
            "When the input size is 0 or 1",
            "When the function prints output",
            "When a variable is declared"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_5",
        "question_text_full": "What is the average time complexity of Merge Sort?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Sorting Algorithms",
        "options": [
            "O(n^2)",
            "O(n log n)",
            "O(log n)",
            "O(n)"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_6",
        "question_text_full": "Binary Search requires the input array to be:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Searching Algorithms",
        "options": [
            "Sorted",
            "Unsorted",
            "Random",
            "Reverse sorted"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_7",
        "question_text_full": "Which STL container uses hashing for faster search?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "STL Containers",
        "options": [
            "vector",
            "map",
            "unordered_map",
            "list"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cpp_intermediate_8",
        "question_text_full": "Which data structure follows FIFO (First In First Out)?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Data Structures",
        "options": [
            "Stack",
            "Queue",
            "Array",
            "Binary Tree"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_9",
        "question_text_full": "What is the time complexity of extracting the top element from a max heap?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Heaps",
        "options": [
            "O(1)",
            "O(log n)",
            "O(n)",
            "O(n log n)"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_10",
        "question_text_full": "In a singly linked list, each node contains:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Linked Lists",
        "options": [
            "Data only",
            "Data and next pointer",
            "Data and previous pointer",
            "Next and previous pointers"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_11",
        "question_text_full": "Which traversal visits the root node first?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Trees",
        "options": [
            "Inorder",
            "Preorder",
            "Postorder",
            "Level order"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_12",
        "question_text_full": "Which graph traversal uses a queue data structure?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Graph Algorithms",
        "options": [
            "DFS",
            "BFS",
            "Topological Sort",
            "Dijkstra’s Algorithm"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_13",
        "question_text_full": "What is the main idea of dynamic programming?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Dynamic Programming",
        "options": [
            "Divide and conquer",
            "Store and reuse results of subproblems",
            "Randomized selection",
            "Brute force search"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_14",
        "question_text_full": "Memoization is:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Dynamic Programming",
        "options": [
            "Bottom-up approach",
            "Top-down caching of function results",
            "Sorting technique",
            "A type of graph traversal"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_15",
        "question_text_full": "Which bitwise operator performs AND?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Bitwise Operations",
        "options": [
            "|",
            "&",
            "^",
            "~"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_16",
        "question_text_full": "Which algorithm is used for efficient string pattern matching?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "String Algorithms",
        "options": [
            "Bubble Sort",
            "KMP (Knuth-Morris-Pratt)",
            "Binary Search",
            "Dijkstra"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_17",
        "question_text_full": "Which STL container allows duplicate elements and stores them in sorted order?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "STL Containers",
        "options": [
            "set",
            "multiset",
            "unordered_set",
            "vector"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_18",
        "question_text_full": "Which smart pointer allows multiple owners of the same resource?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Smart Pointers",
        "options": [
            "unique_ptr",
            "shared_ptr",
            "weak_ptr",
            "raw pointer"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_19",
        "question_text_full": "Which keyword is used to catch exceptions in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Exception Handling",
        "options": [
            "try",
            "catch",
            "throw",
            "finally"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_20",
        "question_text_full": "Which of the following is a lambda expression syntax?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Lambda Expressions",
        "options": [
            "[](){ std::cout << \"Hi\"; }",
            "lambda(){ cout << \"Hi\"; }",
            "function(){ cout << \"Hi\"; }",
            "[]{}"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_21",
        "question_text_full": "Operator overloading allows you to:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Object-Oriented Programming",
        "options": [
            "Change the precedence of operators",
            "Define new operators",
            "Give special meanings to existing operators for user-defined types",
            "Remove operators from use"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cpp_intermediate_22",
        "question_text_full": "Templates in C++ allow:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Templates",
        "options": [
            "Code reuse for different data types",
            "Faster execution",
            "Memory optimization",
            "None of the above"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_23",
        "question_text_full": "Which header is required for multithreading in C++11?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Multithreading",
        "options": [
            "<thread>",
            "<mutex>",
            "<future>",
            "<atomic>"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_24",
        "question_text_full": "Which of the following opens a file for writing?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "File I/O",
        "options": [
            "std::ifstream",
            "std::ofstream",
            "std::fstream in read mode",
            "std::cin"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_25",
        "question_text_full": "Custom comparator in STL sort requires:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "STL Algorithms",
        "options": [
            "A function that returns bool",
            "A function that returns int",
            "A function with no return",
            "A function that prints values"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_26",
        "question_text_full": "Which of these data structures supports insertion/deletion at both ends?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Data Structures",
        "options": [
            "Stack",
            "Queue",
            "Deque",
            "Vector"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cpp_intermediate_27",
        "question_text_full": "Circular queue is used to:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Queues",
        "options": [
            "Avoid overflow in fixed-size queue",
            "Implement stack",
            "Store sorted data",
            "None of the above"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_28",
        "question_text_full": "Which algorithm finds the shortest path from a source to all vertices in a weighted graph?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Graph Algorithms",
        "options": [
            "BFS",
            "Dijkstra’s algorithm",
            "DFS",
            "Kruskal’s algorithm"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_29",
        "question_text_full": "Topological sorting is used for:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Graph Algorithms",
        "options": [
            "Detecting cycles",
            "Ordering tasks with dependencies",
            "Finding shortest path",
            "Finding minimum spanning tree"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_30",
        "question_text_full": "A Trie data structure is mostly used for:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Data Structures",
        "options": [
            "Fast numeric calculations",
            "Prefix-based string searches",
            "Graph representation",
            "Sorting arrays"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_31",
        "question_text_full": "Segment trees are mainly used for:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Data Structures",
        "options": [
            "Fast range queries and updates",
            "Sorting data",
            "String matching",
            "Hashing"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_32",
        "question_text_full": "Disjoint set (Union-Find) data structure helps in:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Data Structures",
        "options": [
            "Graph cycle detection",
            "Sorting arrays",
            "String matching",
            "Binary search"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_33",
        "question_text_full": "Searching in rotated sorted array requires:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Searching Algorithms",
        "options": [
            "Linear search",
            "Modified binary search",
            "Quick sort",
            "Merge sort"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_34",
        "question_text_full": "Longest Common Subsequence problem is solved using:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Dynamic Programming",
        "options": [
            "Greedy algorithm",
            "Dynamic programming",
            "Backtracking only",
            "BFS"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_35",
        "question_text_full": "Palindrome checking can be optimized using:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "String Algorithms",
        "options": [
            "Hashing and two pointers",
            "Sorting",
            "Graph traversal",
            "Bit manipulation"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_36",
        "question_text_full": "Matrix multiplication of two n x n matrices has time complexity:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Algorithms",
        "options": [
            "O(n)",
            "O(n^2)",
            "O(n^3)",
            "O(log n)"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cpp_intermediate_37",
        "question_text_full": "Which tree property can be found recursively?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Trees",
        "options": [
            "Height",
            "Number of leaves",
            "Diameter",
            "All of the above"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "cpp_intermediate_38",
        "question_text_full": "What do custom iterators allow?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Iterators",
        "options": [
            "Control over how containers are traversed",
            "Faster sorting",
            "Memory optimization",
            "None of the above"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_39",
        "question_text_full": "Move semantics help in:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Memory Management",
        "options": [
            "Avoiding unnecessary copying of objects",
            "Preventing memory leaks",
            "Enhancing recursion",
            "Sorting"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_40",
        "question_text_full": "What does the 'const' keyword do when used with a member function?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Object-Oriented Programming",
        "options": [
            "Modifies class variable",
            "Prevents modification of member variables",
            "Marks function for inheritance",
            "Nothing special"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_41",
        "question_text_full": "Namespaces are used in C++ to:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Namespaces",
        "options": [
            "Create functions",
            "Avoid name conflicts",
            "Increase program speed",
            "Manage memory"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_42",
        "question_text_full": "Debugging techniques in C++ typically involve:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "Debugging",
        "options": [
            "print statements",
            "breakpoints",
            "watch variables",
            "All of the above"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "cpp_intermediate_43",
        "question_text_full": "Which C++ standard introduced 'auto' keyword for type inference?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "3",
        "time": "3-00",
        "topic": "C++ Standards",
        "options": [
            "C++98",
            "C++11",
            "C++14",
            "C++17"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_44",
        "question_text_full": "Time complexity analysis of nested loops usually is:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Time Complexity",
        "options": [
            "O(n)",
            "O(n^2)",
            "O(log n)",
            "O(1)"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_45",
        "question_text_full": "Which of the following is true for circular linked lists?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Linked Lists",
        "options": [
            "Last node points to NULL",
            "Last node points to head",
            "No next pointer in nodes",
            "They cannot be singly linked"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_46",
        "question_text_full": "Cycle detection in a directed graph can be done using:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Graph Algorithms",
        "options": [
            "DFS with recursion stack",
            "BFS only",
            "Sorting algorithms",
            "Dynamic programming"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_intermediate_47",
        "question_text_full": "LRU cache is an example of a:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Data Structures",
        "options": [
            "Queue",
            "Stack",
            "Hash + Doubly Linked List",
            "Binary Tree"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cpp_intermediate_48",
        "question_text_full": "Priority queue by default in STL is implemented as:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Queues",
        "options": [
            "Min heap",
            "Max heap",
            "Binary Search Tree",
            "Hash map"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_49",
        "question_text_full": "In grid-based BFS, what data structure is most useful?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Graph Algorithms",
        "options": [
            "Stack",
            "Queue",
            "Vector",
            "Map"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_intermediate_50",
        "question_text_full": "Which technique is used to count the number of islands in a grid?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "3",
        "time": "3-00",
        "topic": "Graph Algorithms",
        "options": [
            "DFS/BFS",
            "Sorting",
            "Dynamic Programming",
            "Hashing"
        ],
        "correct_answers": [
            0
        ]
    },
    
    {
        "question_id": "cpp_experienced_1",
        "question_text_full": "Which STL container allows customization of memory allocation?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "STL & Memory",
        "options": [
            "std::vector",
            "std::map",
            "std::list",
            "std::deque"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_2",
        "question_text_full": "What does std::move primarily enable in C++?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Move Semantics",
        "options": [
            "Copying objects",
            "Moving objects without copying",
            "Creating new objects",
            "Deleting objects"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_3",
        "question_text_full": "SFINAE in template metaprogramming stands for:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Templates",
        "options": [
            "Substitution Failure Is Not An Error",
            "Simple Function Insertion and Execution",
            "Syntax Failure Is Not Allowed Easily",
            "Special Function Initialization And Execution"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_4",
        "question_text_full": "Which lambda expression allows modifying captured variables?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Lambda Expressions",
        "options": [
            "[]() mutable { }",
            "[]() const { }",
            "[]() noexcept { }",
            "[]() constexpr { }"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_5",
        "question_text_full": "What is perfect forwarding used to preserve?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Rvalue References",
        "options": [
            "Object ownership",
            "Value categories of arguments",
            "Memory allocation",
            "Exception handling"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_6",
        "question_text_full": "Which C++11 feature provides lock-free synchronization primitives?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Concurrency",
        "options": [
            "std::mutex",
            "std::atomic",
            "std::future",
            "std::thread"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_7",
        "question_text_full": "Which smart pointer guarantees unique ownership?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Smart Pointers",
        "options": [
            "std::shared_ptr",
            "std::weak_ptr",
            "std::unique_ptr",
            "std::auto_ptr"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cpp_experienced_8",
        "question_text_full": "What is a noexcept function guaranteed not to do?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Exception Handling",
        "options": [
            "Allocate memory",
            "Throw exceptions",
            "Return a value",
            "Modify parameters"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_9",
        "question_text_full": "Which iterator category supports random access?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Iterators",
        "options": [
            "Input iterator",
            "Output iterator",
            "Forward iterator",
            "Random access iterator"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "cpp_experienced_10",
        "question_text_full": "What does constexpr imply about a function?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Compile-time Computation",
        "options": [
            "It is recursive",
            "It can be evaluated at compile time",
            "It throws exceptions",
            "It modifies global state"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_11",
        "question_text_full": "Expression templates are used to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Templates",
        "options": [
            "Delay evaluation of expressions",
            "Generate exceptions",
            "Optimize file I/O",
            "Manage memory pools"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_12",
        "question_text_full": "Which design pattern ensures a class has only one instance?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Design Patterns",
        "options": [
            "Factory",
            "Singleton",
            "Observer",
            "Strategy"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_13",
        "question_text_full": "Which graph algorithm finds shortest paths with negative edge weights but no negative cycles?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Graph Algorithms",
        "options": [
            "Dijkstra",
            "Bellman-Ford",
            "A*",
            "Kruskal"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_14",
        "question_text_full": "Fenwick Trees are primarily used for:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Data Structures",
        "options": [
            "Range minimum queries",
            "Range sum queries",
            "Graph traversal",
            "String matching"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_15",
        "question_text_full": "Which data structure is a compressed trie commonly used for efficient string searches?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Data Structures",
        "options": [
            "Suffix tree",
            "AVL tree",
            "Red-black tree",
            "Binary heap"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_16",
        "question_text_full": "Memoization is a technique used to optimize:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Dynamic Programming",
        "options": [
            "Recursive computations",
            "Sorting algorithms",
            "File I/O",
            "Networking"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_17",
        "question_text_full": "Which bitwise operator flips bits?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "C++ Fundamentals",
        "points": "4",
        "time": "4-00",
        "topic": "Bitwise Operations",
        "options": [
            "&",
            "|",
            "^",
            "~"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "cpp_experienced_18",
        "question_text_full": "Union-Find data structure is commonly used to detect:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Data Structures",
        "options": [
            "Shortest paths",
            "Cycles in undirected graphs",
            "Maximum flow",
            "Minimum spanning trees"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_19",
        "question_text_full": "C++20 introduced which feature to simplify asynchronous code?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Concurrency",
        "options": [
            "Futures",
            "Coroutines",
            "Mutexes",
            "Condition variables"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_20",
        "question_text_full": "What must a custom allocator implement for STL compatibility?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Memory Management",
        "options": [
            "allocate and deallocate",
            "copy and move constructors",
            "operator+ and operator-",
            "exception handlers"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_21",
        "question_text_full": "Which hashing technique minimizes collisions by using two hash functions?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Hashing",
        "options": [
            "Linear probing",
            "Perfect hashing",
            "Separate chaining",
            "Quadratic probing"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_22",
        "question_text_full": "Which STL container is best suited for implementing an LRU cache?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "STL & Design",
        "options": [
            "std::vector",
            "std::list",
            "std::queue",
            "std::stack"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_23",
        "question_text_full": "Which balanced tree structure guarantees O(log n) operations and colors nodes?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Trees",
        "options": [
            "AVL tree",
            "Red-black tree",
            "Binary search tree",
            "B-tree"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_24",
        "question_text_full": "STL sort with a custom comparator must return:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "STL Algorithms",
        "options": [
            "bool indicating order",
            "int representing rank",
            "void",
            "pointer to elements"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_25",
        "question_text_full": "Circular buffers are ideal for:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Data Structures",
        "options": [
            "Infinite size queues",
            "Fixed-size queues with wrap-around",
            "Binary tree traversals",
            "Sorting large datasets"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_26",
        "question_text_full": "Intro sort begins with which sorting algorithm?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Sorting Algorithms",
        "options": [
            "Quick sort",
            "Merge sort",
            "Heap sort",
            "Bubble sort"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_27",
        "question_text_full": "Topological sort applies only to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Graph Algorithms",
        "options": [
            "Undirected graphs",
            "Directed acyclic graphs",
            "Weighted graphs",
            "Complete graphs"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_28",
        "question_text_full": "Heavy-Light Decomposition is used to optimize queries on:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures & Algorithms",
        "points": "4",
        "time": "4-00",
        "topic": "Algorithms",
        "options": [
            "Arrays",
            "Trees",
            "Graphs",
            "Strings"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_29",
        "question_text_full": "Which C++17 feature allows parallel execution of STL algorithms?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Concurrency",
        "options": [
            "std::async",
            "Parallel STL",
            "std::thread",
            "std::mutex"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_30",
        "question_text_full": "C++20 Ranges library improves:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "C++ Standards",
        "options": [
            "File I/O",
            "Container iteration and views",
            "Thread synchronization",
            "Memory management"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_31",
        "question_text_full": "Virtual functions incur overhead due to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Object-Oriented Programming",
        "options": [
            "Template instantiation",
            "Vtable lookups",
            "Inline expansion",
            "Copy constructors"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_32",
        "question_text_full": "std::variant is used for:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Data Types",
        "options": [
            "Dynamic polymorphism",
            "Type-safe unions",
            "Smart pointers",
            "Compile-time constants"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_33",
        "question_text_full": "Which C++ feature allows partial specialization?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Templates",
        "options": [
            "Class templates",
            "Function overloading",
            "Namespaces",
            "Exceptions"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_34",
        "question_text_full": "Memory-mapped files help with:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "File I/O",
        "options": [
            "Faster disk I/O by mapping file contents to memory",
            "Compressing files",
            "Encrypting files",
            "Network transfer"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_35",
        "question_text_full": "Recursive descent parser is an example of:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Parsing",
        "options": [
            "Top-down parsing",
            "Bottom-up parsing",
            "Dynamic programming",
            "Graph traversal"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_36",
        "question_text_full": "Serialization converts objects to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Data Handling",
        "options": [
            "Source code",
            "Byte streams or text formats",
            "Executable files",
            "Headers"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_37",
        "question_text_full": "Boost.Asio primarily helps in:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Libraries",
        "options": [
            "Networking and asynchronous I/O",
            "File compression",
            "Memory allocation",
            "Parsing XML"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_38",
        "question_text_full": "Profiling helps in:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Performance",
        "options": [
            "Writing code",
            "Measuring performance bottlenecks",
            "Compiling faster",
            "Debugging syntax errors"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_39",
        "question_text_full": "Thread pools improve:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Concurrency",
        "options": [
            "Memory usage",
            "Managing and reusing threads efficiently",
            "File handling",
            "Exception safety"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_40",
        "question_text_full": "Undefined behavior in C++ may cause:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Language Semantics",
        "options": [
            "Compiler errors",
            "Unexpected program results",
            "Optimized code",
            "No effect"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_41",
        "question_text_full": "Move-only types cannot be:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Move Semantics",
        "options": [
            "Copied",
            "Moved",
            "Assigned",
            "Constructed"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_42",
        "question_text_full": "Lock-free data structures typically use:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Concurrency",
        "options": [
            "std::mutex",
            "Atomic operations",
            "Condition variables",
            "std::thread"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_43",
        "question_text_full": "Name mangling is performed by:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Compiler & Linker",
        "options": [
            "Linker",
            "Compiler",
            "Debugger",
            "Loader"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_44",
        "question_text_full": "Memory barriers are used to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Concurrency",
        "options": [
            "Prevent instruction reordering by CPU",
            "Allocate memory",
            "Free memory",
            "Compress data"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_45",
        "question_text_full": "C++ can interface with which languages commonly?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Interoperability",
        "options": [
            "Python, Rust, C",
            "JavaScript, HTML",
            "SQL, PHP",
            "Swift, Kotlin"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_46",
        "question_text_full": "Template template parameters allow:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Templates",
        "options": [
            "Passing templates as template parameters",
            "Overloading operators",
            "Inheriting classes",
            "Runtime polymorphism"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_47",
        "question_text_full": "Boost libraries provide:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Libraries",
        "options": [
            "Extended functionality beyond standard C++",
            "Only GUI components",
            "Only file I/O operations",
            "Only networking support"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_48",
        "question_text_full": "std::memory_order_relaxed is a:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Concurrency",
        "options": [
            "Strong memory ordering",
            "Weak memory ordering",
            "Synchronization primitive",
            "Locking mechanism"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cpp_experienced_49",
        "question_text_full": "C++20 concepts are used to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "C++ Standards",
        "options": [
            "Validate template parameters at compile time",
            "Implement runtime polymorphism",
            "Manage memory",
            "Handle exceptions"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cpp_experienced_50",
        "question_text_full": "Which of the following guarantees thread-safe initialization of function static variables?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced C++ & Design",
        "points": "4",
        "time": "4-00",
        "topic": "Concurrency",
        "options": [
            "C++98",
            "C++11 and later",
            "C++03",
            "None of the above"
        ],
        "correct_answers": [
            1
        ]
    }
]




class Command(BaseCommand):
    help = 'Import C++ Questions'

    def handle(self, *args, **kwargs):
        for q in QUESTIONS:
            CppQuestion.objects.update_or_create(
                question_id=q["question_id"],
                defaults=q
            )
        self.stdout.write(self.style.SUCCESS('C++ questions imported!'))