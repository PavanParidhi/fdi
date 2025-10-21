from django.core.management.base import BaseCommand
from employer_app.models import PythonQuestion

QUESTIONS =  [
    {
        "question_id": "py_basic_1",
        "question_text_full": "Which of the following is a valid way to remove duplicates from a list?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "List Manipulation",
        "options": [
            "list([1,2,2])",
            "list([1,1,2])",
            "list(set([1,1,2]))",
            "list([2])"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_basic_2",
        "question_text_full": "What does `strStr(haystack, needle)` return if needle is not found in haystack?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "0",
            "None",
            "-1",
            "Length of haystack"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_basic_3",
        "question_text_full": "In the sorted list [1,3,5,6], what is the correct insert position for 2?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Array Operations",
        "options": [
            "3",
            "1",
            "0",
            "2"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_4",
        "question_text_full": "Which number is prime?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Prime Numbers",
        "options": [
            "9",
            "6",
            "2",
            "4"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_basic_5",
        "question_text_full": "Which subarray is the maximum sum subarray for [-2,1,-3,4,-1,2,1,-5,4]?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Array Operations",
        "options": [
            "[-2, 1]",
            "[4, -1, 2, 1]",
            "[1, -3, 4]",
            "[4, -5, 4]"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_6",
        "question_text_full": "What does the \"Plus One\" operation do to an array of digits?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Array Operations",
        "options": [
            "Decrements the first digit by 1",
            "Removes the last digit",
            "Reverses the array",
            "Increments the last digit by 1"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_basic_7",
        "question_text_full": "How do you move zeroes in an array to the end efficiently?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Array Manipulation",
        "options": [
            "Remove zeros completely",
            "Sort the array",
            "Shift all non-zero elements to the front",
            "Swap zeroes with negative numbers"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_basic_8",
        "question_text_full": "What must happen before selling in \"Best Time to Buy and Sell Stock\"?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Algorithm Concepts",
        "options": [
            "Selling is optional",
            "You must buy before you sell",
            "You can buy and sell simultaneously",
            "You can sell before buying"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_9",
        "question_text_full": "Which list contains duplicates?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "List Manipulation",
        "options": [
            "[7, 8, 9]",
            "[3, 4, 5, 6]",
            "[1, 2, 3, 4, 5]",
            "[1, 2, 2, 3, 4]"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_basic_10",
        "question_text_full": "What is the intersection of [1,2,2,1] and [2,2]?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Set Operations",
        "options": [
            "[2]",
            "[1, 2]",
            "[1, 1]",
            "[2, 2]"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_basic_11",
        "question_text_full": "Which row is valid in Pascal’s Triangle?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "[0, 1, 0]",
            "[2, 2, 2]",
            "[1, 3, 3, 1]",
            "[1, 4, 5, 1]"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_basic_12",
        "question_text_full": "Which pair is an anagram?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "apple and pale",
            "both A and C",
            "rat and tar",
            "listen and silent"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_13",
        "question_text_full": "When reversing a singly linked list, what happens?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "The head becomes the tail",
            "All of the above",
            "The links between nodes are reversed",
            "The tail becomes the head"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_14",
        "question_text_full": "Which number is a power of two?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "10",
            "14",
            "12",
            "8"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_basic_15",
        "question_text_full": "Which number is a happy number?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "19",
            "10",
            "2",
            "4"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_16",
        "question_text_full": "What is the reverse of \"hello\"?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "hlelo",
            "hello",
            "heoll",
            "olleh"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_basic_17",
        "question_text_full": "Which string is a palindrome?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "world",
            "apple",
            "radar",
            "hello"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_basic_18",
        "question_text_full": "What is 4 factorial (4!)?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "16",
            "12",
            "24",
            "20"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_basic_19",
        "question_text_full": "Which numbers between 2 and 10 are prime?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Prime Numbers",
        "options": [
            "2, 3, 5, 7",
            "1, 4, 6",
            "3, 6, 9",
            "4, 6, 8"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_20",
        "question_text_full": "Is 29 a prime number?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Prime Numbers",
        "options": [
            "Yes",
            "No"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_21",
        "question_text_full": "What is the sum of digits in 1234?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "8",
            "10",
            "9",
            "7"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_22",
        "question_text_full": "How many vowels are in \"education\"?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "3",
            "5",
            "4",
            "6"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_23",
        "question_text_full": "What is the largest number in [3, 5, 1, 7, 2]?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "List Operations",
        "options": [
            "7",
            "2",
            "3",
            "5"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_24",
        "question_text_full": "Removing duplicates from [1, 2, 2, 3, 4, 4, 5] results in:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "List Manipulation",
        "options": [
            "[2, 3, 4, 5]",
            "[1, 3, 5]",
            "[1, 2, 3, 4, 5]",
            "[1, 2, 2, 3, 4, 4, 5]"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_basic_25",
        "question_text_full": "Is [1, 2, 3, 4, 5] sorted in ascending order?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "List Operations",
        "options": [
            "No",
            "Yes"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_26",
        "question_text_full": "What is the merged sorted list of [1,3,5] and [2,4,6]?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "List Operations",
        "options": [
            "[6, 5, 4, 3, 2, 1]",
            "[2, 4, 6, 1, 3, 5]",
            "[1, 3, 5, 2, 4, 6]",
            "[1, 2, 3, 4, 5, 6]"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_basic_27",
        "question_text_full": "What is the second largest number in [4, 9, 7, 6]?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "List Operations",
        "options": [
            "7",
            "9",
            "6",
            "4"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_28",
        "question_text_full": "What are the first five Fibonacci numbers?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "1, 2, 3, 5, 8",
            "0, 1, 1, 2, 3",
            "0, 2, 3, 5, 8",
            "1, 1, 2, 3, 5"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_29",
        "question_text_full": "What is the GCD of 12 and 18?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "6",
            "9",
            "3",
            "12"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_30",
        "question_text_full": "What is the binary equivalent of decimal 10?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Number Systems",
        "options": [
            "1001",
            "1010",
            "1100",
            "1110"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_31",
        "question_text_full": "What is the sum of 3 and 7?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Basic Operations",
        "options": [
            "10",
            "11",
            "8",
            "9"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_32",
        "question_text_full": "What is the sum of the array [1, 2, 3, 4]?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Array Operations",
        "options": [
            "10",
            "9",
            "8",
            "7"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_33",
        "question_text_full": "Given Alice = [5,6,7], Bob = [3,6,10], who scores more?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "List Comparison",
        "options": [
            "Tie",
            "Alice",
            "Bob",
            "Cannot determine"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_34",
        "question_text_full": "Sum of [1000000001, 1000000002, 1000000003] is:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Large Number Operations",
        "options": [
            "3000000006",
            "3000000005",
            "3000000004",
            "3000000003"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_35",
        "question_text_full": "For matrix [[1,2,3],[4,5,6],[7,8,9]], what is the diagonal difference?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Matrix Operations",
        "options": [
            "0",
            "6",
            "2",
            "4"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_basic_36",
        "question_text_full": "Given [1, -1, 0], what fraction of positive numbers is there?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Array Analysis",
        "options": [
            "2/3",
            "1/2",
            "1",
            "1/3"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_basic_37",
        "question_text_full": "How many steps in a staircase if n = 4?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "3",
            "5",
            "6",
            "4"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_basic_38",
        "question_text_full": "Minimum and maximum sums excluding one number in [1,3,5,7,9] are:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Array Operations",
        "options": [
            "16, 24",
            "15, 25",
            "14, 26",
            "17, 23"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_39",
        "question_text_full": "If candles = [3,2,1,3], how many tallest candles can be blown?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "List Analysis",
        "options": [
            "2",
            "4",
            "3",
            "1"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_40",
        "question_text_full": "Convert 07:05:45PM to 24-hour format:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Time Conversion",
        "options": [
            "17:05:45",
            "07:05:45",
            "19:05:45",
            "20:05:45"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_basic_41",
        "question_text_full": "If a grade is 84, what is the rounded grade?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "84",
            "85",
            "90",
            "80"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_42",
        "question_text_full": "Two kangaroos start at 0 and 5 and jump 3 and 2 steps. Do they meet?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Problem Solving",
        "options": [
            "Yes",
            "No"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_43",
        "question_text_full": "Apples fall at [-2, 2, 1], tree at 5. How many fall on house [7, 10]?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Problem Solving",
        "options": [
            "2",
            "1",
            "0",
            "3"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_44",
        "question_text_full": "Two objects start at 0 and 3 and jump 2 and 1 steps. Will they meet?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Problem Solving",
        "options": [
            "Yes",
            "No"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_45",
        "question_text_full": "Given socks [1,2,1,2,1,3,2], how many pairs?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Counting & Analysis",
        "options": [
            "4",
            "5",
            "3",
            "2"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_basic_46",
        "question_text_full": "In [2,7,11,15], which two numbers sum to 9?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Array Analysis",
        "options": [
            "11, 15",
            "7, 11",
            "2, 15",
            "2, 7"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_basic_47",
        "question_text_full": "What is the reverse of integer 1234?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "1243",
            "4321",
            "3421",
            "1234"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_48",
        "question_text_full": "Is 121 a palindrome number?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "No",
            "Yes"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_basic_49",
        "question_text_full": "Is the string \"()[]{}\" valid parentheses?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "String Validation",
        "options": [
            "Yes",
            "No"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_basic_50",
        "question_text_full": "Merging [1,4,5] and [2,3,6] results in:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall & Reproduction",
        "domain": "TECH",
        "points": "5",
        "time": "2-00",
        "topic": "List Operations",
        "options": [
            "[2, 3, 6, 1, 4, 5]",
            "[6, 5, 4, 3, 2, 1]",
            "[1, 4, 5, 2, 3, 6]",
            "[1, 2, 3, 4, 5, 6]"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_intermediate_1",
        "question_text_full": "Which Python code snippet preserves list order while removing duplicates most efficiently?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "List Operations",
        "options": [
            "list(dict.fromkeys(lst))",
            "lst.remove_duplicates()",
            "sorted(set(lst))",
            "list(set(lst))"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_2",
        "question_text_full": "What does Python’s `find()` method return if a substring is absent?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "False",
            "None",
            "-1",
            "0"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_intermediate_3",
        "question_text_full": "Using `bisect.bisect_left([1,3,5,6], 2)`, where is 2 inserted?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "4",
            "1",
            "0",
            "3"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_intermediate_4",
        "question_text_full": "Which approach is best for generating primes between 2 and 10?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Sieve of Eratosthenes",
            "Binary search",
            "Use recursion",
            "Random sampling"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_5",
        "question_text_full": "What algorithm efficiently computes maximum subarray sum?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Sliding window",
            "Dijkstra’s algorithm",
            "BFS",
            "Kadane’s algorithm"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_intermediate_6",
        "question_text_full": "What is the result of adding one to `[9, 9, 9]` as a number?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Array Operations",
        "options": [
            "[9, 9, 10]",
            "[9, 9, 9, 1]",
            "[1, 0, 0, 0]",
            "[0, 0, 0]"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_intermediate_7",
        "question_text_full": "How to move all zeros in a list to the end, keeping order?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "List Manipulation",
        "options": [
            "List comprehension with filtering and padding",
            "Reverse",
            "Sorting",
            "Set conversion"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_8",
        "question_text_full": "What must be true for a valid stock transaction?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Problem Solving",
        "options": [
            "Buy after price drops",
            "Buy at max, sell at min",
            "Buy before sell",
            "Sell before buy"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_intermediate_9",
        "question_text_full": "Which data type is best for detecting duplicates in a list?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "set",
            "dict",
            "tuple",
            "list"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_10",
        "question_text_full": "Which function helps find intersection including duplicates between lists?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "collections.Counter",
            "filter()",
            "map()",
            "set.intersection()"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_11",
        "question_text_full": "What is the 4th row of Pascal’s triangle (0-based index)?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "[1,3,3,1]",
            "[1,4,4,1]",
            "[1,3,2,1]",
            "[1,2,3,4]"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_12",
        "question_text_full": "Which module is ideal to check if two strings are anagrams?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "collections",
            "random",
            "itertools",
            "math"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_13",
        "question_text_full": "What changes after reversing a singly linked list?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "The head becomes tail",
            "It remains the same",
            "The size doubles",
            "All values are deleted"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_14",
        "question_text_full": "Which of these numbers is a power of two?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "8",
            "9",
            "6",
            "12"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_15",
        "question_text_full": "Which algorithm is used to detect cycles in a happy number check?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Floyd’s Cycle Detection",
            "DFS",
            "Kadane’s",
            "Bitmasking"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_16",
        "question_text_full": "How do you reverse a string `s` in Python?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "s[::-1]",
            "reversed(s)",
            "s.reverse()",
            "flip(s)"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_17",
        "question_text_full": "What is the simplest palindrome check in Python?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "s == s[::-1]",
            "s == reversed(s)",
            "len(s) % 2 == 0",
            "s == ''.sort()"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_18",
        "question_text_full": "What is 5 factorial?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "120",
            "60",
            "100",
            "20"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_19",
        "question_text_full": "Which number between 10 and 20 is prime?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Prime Numbers",
        "options": [
            "19",
            "14",
            "18",
            "20"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_20",
        "question_text_full": "Which of the following is a prime number?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Prime Numbers",
        "options": [
            "23",
            "15",
            "21",
            "33"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_21",
        "question_text_full": "Sum of digits in 1234?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "10",
            "9",
            "12",
            "11"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_22",
        "question_text_full": "How many vowels in the word \"education\"?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "6",
            "5",
            "4",
            "3"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_23",
        "question_text_full": "Largest number in [0, -1, -2]?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "List Operations",
        "options": [
            "0",
            "-1",
            "1",
            "-2"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_24",
        "question_text_full": "Which method removes duplicates while preserving order?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "List Manipulation",
        "options": [
            "dict.fromkeys()",
            "filter(lambda x: x, lst)",
            "set(lst)",
            "list.sort()"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_25",
        "question_text_full": "Which list is sorted ascending?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "List Operations",
        "options": [
            "[2, 3, 4]",
            "[1, 3, 2]",
            "[4, 3, 2]",
            "[5, 4, 3]"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_26",
        "question_text_full": "Result of heapq.merge([1,3,5], [2,4,6])?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "[1, 2, 3, 4, 5, 6]",
            "[1, 3, 5, 2, 4, 6]",
            "[1, 2, 4, 3, 5, 6]",
            "[6, 5, 4, 3, 2, 1]"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_27",
        "question_text_full": "Second largest number in [4, 9, 7, 6]?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "List Operations",
        "options": [
            "7",
            "6",
            "4",
            "9"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_28",
        "question_text_full": "First 5 Fibonacci numbers?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "0, 1, 1, 2, 3",
            "1, 2, 3, 5, 8",
            "0, 2, 3, 5, 8",
            "1, 1, 2, 3, 5"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_29",
        "question_text_full": "GCD of 12 and 18?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "6",
            "4",
            "9",
            "3"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_30",
        "question_text_full": "Binary representation of 10?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Number Systems",
        "options": [
            "1010",
            "1100",
            "1001",
            "1110"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_31",
        "question_text_full": "Sum of 3 and 7 in Python?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Basic Operations",
        "options": [
            "10",
            "11",
            "9",
            "8"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_32",
        "question_text_full": "Sum of [1, 2, 3, 4]?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Array Operations",
        "options": [
            "10",
            "9",
            "7",
            "6"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_33",
        "question_text_full": "Who wins: Alice [5,6,7] vs Bob [3,6,10]?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "List Comparison",
        "options": [
            "Alice",
            "Bob",
            "Depends on index",
            "Tie"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_34",
        "question_text_full": "Sum of [1000000001, 1000000002, 1000000003]?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Large Number Operations",
        "options": [
            "3000000006",
            "3000000005",
            "3000000003",
            "3000000004"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_35",
        "question_text_full": "Diagonal difference of [[1,2,3],[4,5,6],[7,8,9]]?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Matrix Operations",
        "options": [
            "2",
            "4",
            "1",
            "0"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_36",
        "question_text_full": "Output of min([1, 3, -2, 0])?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "List Operations",
        "options": [
            "-2",
            "0",
            "1",
            "3"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_37",
        "question_text_full": "Sum of [3, 1, 4] minus min element?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "List Operations",
        "options": [
            "6",
            "7",
            "4",
            "8"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_38",
        "question_text_full": "Which function counts character frequency in string?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "collections.Counter",
            "str.count()",
            "dict()",
            "len()"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_39",
        "question_text_full": "Safest way to remove 'a' from set s?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "s.discard('a')",
            "s.remove('a')",
            "s.pop('a')",
            "del s['a']"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_40",
        "question_text_full": "Best sorting method for nearly sorted lists?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Insertion sort",
            "Quick sort",
            "Merge sort",
            "Bubble sort"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_41",
        "question_text_full": "len(\"hello world\")?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "11",
            "12",
            "10",
            "9"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_42",
        "question_text_full": "Valid Python dictionary key?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "(1, 2)",
            "[1, 2]",
            "{1: 'a'}",
            "['a', 'b']"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_43",
        "question_text_full": "How to check if all elements in list are unique?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "List Analysis",
        "options": [
            "len(lst) == len(set(lst))",
            "all(lst)",
            "len(lst) > len(set(lst))",
            "any(lst)"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_44",
        "question_text_full": "Default value for uninitialized `defaultdict(int)` key?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "0",
            "None",
            "''",
            "[]"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_45",
        "question_text_full": "Which method returns dict keys view?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "dict.keys()",
            "dict.items()",
            "dict.values()",
            "dict.get()"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_46",
        "question_text_full": "list(range(5)) outputs?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Functions",
        "options": [
            "[0, 1, 2, 3, 4]",
            "[1, 2, 3, 4, 5]",
            "[0, 1, 2, 3]",
            "[5]"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_47",
        "question_text_full": "How to create set with 1, 2, 3?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "{1, 2, 3}",
            "[1, 2, 3]",
            "set(1, 2, 3)",
            "(1, 2, 3)"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_48",
        "question_text_full": "Operator for integer division in Python?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Operators",
        "options": [
            "//",
            "%",
            "/",
            "**"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_49",
        "question_text_full": "Which converts string to integer?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Type Conversion",
        "options": [
            "int()",
            "str()",
            "float()",
            "eval()"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_intermediate_50",
        "question_text_full": "Keyword for anonymous function?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Skills/Concepts",
        "domain": "TECH",
        "points": "8",
        "time": "2-00",
        "topic": "Functions",
        "options": [
            "lambda",
            "def",
            "func",
            "anonymous"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_1",
        "question_text_full": "Which technique is primarily used to efficiently process subarrays with a fixed or variable window size?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Trie",
            "Sliding Window",
            "Backtracking",
            "GIL"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_2",
        "question_text_full": "What approach involves two separate pointers moving through data to reduce time complexity?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Bit Manipulation",
            "Two Pointers",
            "LRU Cache",
            "Dynamic Programming"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_3",
        "question_text_full": "Which programming paradigm breaks down problems into overlapping subproblems and reuses solutions?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Greedy",
            "Dynamic Programming",
            "Sliding Window",
            "Graph Traversal"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_4",
        "question_text_full": "Which algorithmic method explores all solution paths by trying and undoing choices?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Backtracking",
            "Heap usage",
            "Tree operations",
            "Binary Search"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_5",
        "question_text_full": "Which algorithms use either queue or stack data structures to traverse nodes in a graph?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Bit Manipulation",
            "DFS and BFS",
            "Greedy patterns",
            "Sliding Window"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_6",
        "question_text_full": "Which data structure operation includes insertion, traversal, and depth-related processing?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "Tree algorithms",
            "Dynamic Programming",
            "Hashmaps",
            "GCD"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_7",
        "question_text_full": "What data structure allows efficient retrieval of minimum or maximum elements?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "Trie",
            "Heap or Priority Queue",
            "OrderedDict",
            "Context Manager"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_8",
        "question_text_full": "Which operations apply bitwise AND, OR, XOR, and shifts on integer values?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Bitwise Operations",
        "options": [
            "Profiling tools",
            "Bit Manipulation",
            "Context Managers",
            "Generators"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_9",
        "question_text_full": "Which data structure is best suited for fast prefix-based searches and autocomplete?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "Trie",
            "Enum Flags",
            "Ordered Mapping",
            "Flood Fill"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_10",
        "question_text_full": "What technique makes locally optimal choices hoping to find a global optimum?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Greedy",
            "Backtracking",
            "Dynamic Programming",
            "Two Pointers"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_11",
        "question_text_full": "What algorithmic problem finds the longest increasing or non-decreasing subsequence?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "LIS",
            "Sliding Window",
            "Pattern Matching",
            "LRU Cache"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_12",
        "question_text_full": "How can you verify if a binary tree is height-balanced?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "Bit Manipulation",
            "Balanced Tree Detection",
            "GCD",
            "Backtracking"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_13",
        "question_text_full": "Generating all valid combinations of parentheses is typically solved using?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Heap",
            "Backtracking",
            "Greedy",
            "Bit Manipulation"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_14",
        "question_text_full": "What algorithm efficiently locates an element in a sorted array?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Trie",
            "Binary Search",
            "DFS",
            "Heap"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_15",
        "question_text_full": "Which operation flattens nested lists into a single-level sequence?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "Flatten nested lists",
            "Hashmaps",
            "Sliding Window",
            "Generators"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_16",
        "question_text_full": "What famous algorithm computes the maximum sum of contiguous subarray?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Kadane’s algorithm",
            "Bit Manipulation",
            "Binary Search",
            "Two Pointers"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_17",
        "question_text_full": "Finding common elements between multiple sets is an example of?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "Trie",
            "Intersection of data sets",
            "GCD",
            "Greedy"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_18",
        "question_text_full": "Which check helps to determine if a number is a perfect square?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "Tree operations",
            "Perfect square checks",
            "Bit Manipulation",
            "LRU Cache"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_19",
        "question_text_full": "What function computes the greatest common divisor (GCD) of two integers?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Mathematical Concepts",
        "options": [
            "GCD implementations",
            "Trie",
            "Heap usage",
            "Pattern Matching"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_20",
        "question_text_full": "Which data structure allows O(1) append and pop operations from both ends?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "Context Manager",
            "Hashmap",
            "In-place queue using deque",
            "Profiling"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_advanced_21",
        "question_text_full": "Which operation reverses the order of words in a sentence?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "String Operations",
        "options": [
            "Trie generation",
            "Reverse words in a sentence",
            "GCD",
            "Flatten nested lists"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_22",
        "question_text_full": "Which design pattern tracks recently used keys using a hashmap and linked list?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Design Patterns",
        "options": [
            "Sliding Window",
            "LRU Cache",
            "Metaclass",
            "Context Manager"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_23",
        "question_text_full": "What technique counts subarrays that sum up to a target efficiently?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "Subarray Sum Equals K using prefix sums",
            "Sliding Window",
            "GCD",
            "Heap usage"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_24",
        "question_text_full": "How can you save memory by restricting class attributes?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Object-Oriented Programming",
        "options": [
            "Trie",
            "__slots__ and Metaclasses",
            "Generators",
            "LRU Cache"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_25",
        "question_text_full": "What distinguishes shallow copy from deep copy in Python?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Memory Management",
        "options": [
            "Protected methods",
            "GIL",
            "Shallow vs deep copy",
            "Context managers"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_advanced_26",
        "question_text_full": "What feature wraps resource management logic around a code block?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Language Features",
        "options": [
            "Two Pointers",
            "Generators",
            "Context Managers and decorators",
            "Trie"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_advanced_27",
        "question_text_full": "What functionality does the `yield` keyword provide in functions?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Language Features",
        "options": [
            "Heap usage",
            "Generators vs iterators",
            "Authentication",
            "GCD"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_28",
        "question_text_full": "Which Python concurrency approach is best for I/O-bound tasks?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Concurrency",
        "options": [
            "Tree traversal",
            "Hashmaps",
            "GIL locking",
            "Concurrency using threading, multiprocessing, asyncio"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_advanced_29",
        "question_text_full": "What tools help add static typing to Python code?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Language Features",
        "options": [
            "Trie",
            "Type hints and ABCs",
            "Heap usage",
            "Generators"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_30",
        "question_text_full": "Which tools measure performance and memory usage effectively?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Performance & Optimization",
        "options": [
            "Profiling with timeit, memory_profiler, tracemalloc",
            "Bit Manipulation",
            "Subarray sum prefix",
            "Context managers"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_31",
        "question_text_full": "Which method supports parsing arbitrarily nested JSON or XML?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Data Parsing",
        "options": [
            "Heap usage",
            "Trie usage",
            "Flatten nested lists",
            "Custom parsing of nested data structures"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_advanced_32",
        "question_text_full": "Which data structure preserves insertion order of keys?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Data Structures",
        "options": [
            "LRU Cache",
            "Ordered mapping and OrderedDict",
            "Metaclass",
            "GCD"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_33",
        "question_text_full": "What technique avoids data copying during transfer for efficiency?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Performance & Optimization",
        "options": [
            "Trie",
            "Memoryview and sendfile",
            "Binary Search",
            "GCD"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_34",
        "question_text_full": "What improves function call speed in CPython's C API?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "CPython Internals",
        "options": [
            "Context Manager",
            "Generators",
            "vectorcall",
            "Trie"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_advanced_35",
        "question_text_full": "Which allows generation and execution of code at runtime?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Language Features",
        "options": [
            "Heap usage",
            "Exec, compile, types.CodeType",
            "Enumerations",
            "Sliding Window"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_36",
        "question_text_full": "Which are correct uses of Python Enums?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Language Features",
        "options": [
            "Serialization of values",
            "Dynamic code generation",
            "Bit-flags enumeration",
            "Ordered mapping"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_advanced_37",
        "question_text_full": "Which features relate to interpreter internals and parser improvements?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "CPython Internals",
        "options": [
            "PEP 684 per-core GIL sub-interpreters",
            "PEG parser vs LL(1)",
            "Memory profiling",
            "OrderedDict"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_38",
        "question_text_full": "What are benefits of immortal objects and pattern matching enhancements?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "CPython Internals",
        "options": [
            "Pattern matching extensions (PEP 622+)",
            "Context managers",
            "Optimized object reuse (CPython internals)",
            "Generators vs iterators"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_advanced_39",
        "question_text_full": "Which scenarios involve multithreading under GIL and OAuth 2.0 API security?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "System Design",
        "options": [
            "LRU Caching",
            "Designing multithreaded systems under GIL",
            "OAuth 2.0 security in Flask",
            "Custom memory allocator in Python"
        ],
        "correct_answers": [1]
    },
    {
        "question_id": "py_advanced_40",
        "question_text_full": "What are advanced uses of decorators and real-time I/O?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "System Design",
        "options": [
            "Real-time data with WebSockets and asyncio",
            "Flatten nested lists",
            "Two Pointers",
            "Advanced decorator and descriptor patterns"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_41",
        "question_text_full": "Which designs relate to distributed architecture and microservices?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "System Design",
        "options": [
            "Securing APIs using OAuth 2.0 in Flask/FastAPI",
            "Sliding Window strategies",
            "Pattern Matching",
            "Building distributed task queues with Celery and RabbitMQ"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_advanced_42",
        "question_text_full": "Which performance-focused techniques optimize numerical workloads?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Performance & Optimization",
        "options": [
            "Optimizing numerical code with Cython",
            "Comparing native structures vs NumPy/Arrow for large data",
            "Two Pointers",
            "Using __slots__ for memory gain"
        ],
        "correct_answers": [0]
    },
    {
        "question_id": "py_advanced_43",
        "question_text_full": "Which concurrency models can bypass Python’s GIL limitations?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Concurrency",
        "options": [
            "asyncio coroutines",
            "threading for CPU-bound tasks",
            "multiprocessing",
            "OrderedDict"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_advanced_44",
        "question_text_full": "Which scenarios benefit from custom memory allocators and advanced decorator patterns?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "Performance & Optimization",
        "options": [
            "Vectorcall usage, real-time WebSockets, OAuth secured API endpoints",
            "LRU Caching, pattern matching extensions, microservices architecture",
            "Custom memory allocator, optimizing numerical code, advanced decorator patterns",
            "Shadow copying, bit manipulation, two-pointer strategy"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_advanced_45",
        "question_text_full": "Which topics reflect broad ecosystem and runtime improvements?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "CPython Internals",
        "options": [
            "PEP 684 interpreter changes, Enums for serialization, custom parsing",
            "GIL internals, exec-based codegen, OrderedDict",
            "Context managers, Generators, Bit Manipulation",
            "Exec compilation, type hints ABCs, memoryview"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_advanced_46",
        "question_text_full": "Which areas combine design architecture and performance optimization?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "System Design",
        "options": [
            "Flatten nested parsing, sliding window, two pointers",
            "GIL comprehension, Cython optimization, memory profiling tooling",
            "Celery task distribution, multiprocessing vs threading, asyncio patterns",
            "WebSocket real-time, microservices, OAuth security"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_advanced_47",
        "question_text_full": "Which combinations span parsing, concurrency, and code generation?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "System Design",
        "options": [
            "Bijective mapping, array flattening, LRU caching",
            "Pattern matching, vectorcall, memoryview optimizations",
            "Backtracking, binary search, perfect square checks",
            "Custom parsing, threading/GIL, exec code generation"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_advanced_48",
        "question_text_full": "Which topics cover interpreter internals, serialization, and async I/O?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "System Design",
        "options": [
            "GCD implementations, sliding window, Regex parsing",
            "Context managers, deep/shallow copy, graph traversal",
            "Immortal object optimization, Enum bit-flags, WebSockets with asyncio",
            "OrderedDict, flatten parsing, Two Pointers"
        ],
        "correct_answers": [2]
    },
    {
        "question_id": "py_advanced_49",
        "question_text_full": "Which involve high-level architecture, code patterns, and performance?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "System Design",
        "options": [
            "Enum usage, exec code gen, PEP matcher enhancements",
            "Trie data structures, backtracking algorithms, greedy patterns",
            "Bit manipulation, GCD, perfect square checks",
            "Microservices with FastAPI + OAuth, custom memory allocators, real-time I/O patterns"
        ],
        "correct_answers": [3]
    },
    {
        "question_id": "py_advanced_50",
        "question_text_full": "Which mix advanced language design, optimization, and concurrency?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Strategic Thinking",
        "domain": "TECH",
        "points": "12",
        "time": "2-00",
        "topic": "System Design",
        "options": [
            "Cython numerical optimization, microservices design, pattern matching extensions",
            "Two Pointers, sliding window, backtracking",
            "PEP 684, custom codegen, asyncio streaming",
            "LRU cache design, type hints+ABCs, vectorcall"
        ],
        "correct_answers": [2]
    }
]


class Command(BaseCommand):
    help = 'Import Python Questions'

    def handle(self, *args, **kwargs):
        for q in QUESTIONS:
            PythonQuestion.objects.update_or_create(
                question_id=q["question_id"],
                defaults=q
            )
        self.stdout.write(self.style.SUCCESS('Python questions imported!'))