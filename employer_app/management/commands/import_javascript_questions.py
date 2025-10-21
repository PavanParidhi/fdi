from django.core.management.base import BaseCommand
from employer_app.models import JavaScriptQuestion

QUESTIONS = [
   {
        "question_id": "js_basic_1",
        "question_text_full": "How do you print \"Hello, World!\" to the console?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Basic Syntax",
        "options": [
            "console.print(\"Hello, World!\")",
            "console.log(\"Hello, World!\")",
            "print(\"Hello, World!\")",
            "alert(\"Hello, World!\")"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_2",
        "question_text_full": "Which keyword declares a block-scoped variable?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Variables",
        "options": [
            "var",
            "let",
            "define",
            "const"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_3",
        "question_text_full": "What is the result of `8 % 3` in JavaScript?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Operators",
        "options": [
            "2",
            "3",
            "1",
            "0"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_4",
        "question_text_full": "Which way concatenates strings using template literals?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Strings",
        "options": [
            "\"Hello \" + name",
            "`Hello ${name}`",
            "'Hello ' . name",
            "Hello \\$name"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_5",
        "question_text_full": "What does `==` do in JS?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Equality",
        "options": [
            "Strict equality",
            "Loose equality",
            "Undefined comparison",
            "None of the above"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_6",
        "question_text_full": "Which operator represents logical OR?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Operators",
        "options": [
            "&",
            "&&",
            "|",
            "||"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "js_basic_7",
        "question_text_full": "Which syntax correctly forms an if-else statement?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Control Flow",
        "options": [
            "if (x > 0) {} else {}",
            "if x > 0 then {}",
            "if (x > 0): {}",
            "if x > 0 {}"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_8",
        "question_text_full": "What keyword is used in a switch block?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Control Flow",
        "options": [
            "case",
            "default",
            "break",
            "All of the above"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "js_basic_9",
        "question_text_full": "How many times will `for (let i = 0; i < 3; i++) {}` run?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Loops",
        "options": [
            "3",
            "2",
            "4",
            "Infinite"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_10",
        "question_text_full": "How does a `do...while` loop differ from `while`?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Loops",
        "options": [
            "Executes at least once",
            "Is infinite",
            "Runs only if condition false",
            "Cannot include break"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_11",
        "question_text_full": "How do you get the third element of array `arr`?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Arrays",
        "options": [
            "arr[3]",
            "arr(2)",
            "arr[2]",
            "arr.get(2)"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_basic_12",
        "question_text_full": "Which method removes the first element from an array?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Arrays",
        "options": [
            "push()",
            "pop()",
            "shift()",
            "unshift()"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_basic_13",
        "question_text_full": "What does `arr.forEach()` do?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Array Methods",
        "options": [
            "Filters array",
            "Applies a function to each element",
            "Creates a new array",
            "Sorts elements"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_14",
        "question_text_full": "How do you filter elements in an array?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Array Methods",
        "options": [
            "arr.map()",
            "arr.filter()",
            "arr.reduce()",
            "arr.forEach()"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_15",
        "question_text_full": "How to get a string’s length `s`?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Strings",
        "options": [
            "s.length",
            "length(s)",
            "s.len",
            "s.size"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_16",
        "question_text_full": "How do you declare a function named `foo`?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Functions",
        "options": [
            "function foo() {}",
            "func foo() {}",
            "def foo() {}",
            "lambda foo() {}"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_17",
        "question_text_full": "What is the arrow function syntax?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Functions",
        "options": [
            "=> () {}",
            "() => {}",
            "-> () {}",
            "lambda => {}"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_18",
        "question_text_full": "How do you return a value from a function?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Functions",
        "options": [
            "send",
            "return",
            "yield",
            "result"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_19",
        "question_text_full": "How do you create an empty object?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Objects",
        "options": [
            "{}",
            "[]",
            "()",
            "<>"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_20",
        "question_text_full": "Which keyword refers to the current object?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Objects",
        "options": [
            "self",
            "that",
            "this",
            "super"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_basic_21",
        "question_text_full": "What creates a new date object for current time?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Date & Time",
        "options": [
            "Date.now",
            "new Date()",
            "Date()",
            "now()"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_22",
        "question_text_full": "How to generate a random number between 0 and 1?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Math",
        "options": [
            "Math.rand()",
            "random()",
            "Math.random()",
            "Random()"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_basic_23",
        "question_text_full": "How to convert \"123\" to a number?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Type Conversion",
        "options": [
            "Number(\"123\")",
            "parseInt(\"123\")",
            "+ \"123\"",
            "All of the above"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "js_basic_24",
        "question_text_full": "What’s the difference between null and undefined?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Data Types",
        "options": [
            "null is assigned; undefined means not defined",
            "Both are same",
            "undefined is assigned; null is not defined",
            "None of the above"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_25",
        "question_text_full": "How to select an element with id \"main\"?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "DOM Manipulation",
        "points": "2",
        "time": "2",
        "topic": "Selecting Elements",
        "options": [
            "document.getElementById(\"main\")",
            "document.querySelector(\".main\")",
            "$(\"#main\")",
            "document.find(\"main\")"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_26",
        "question_text_full": "How to add a click listener to button `btn`?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "DOM Manipulation",
        "points": "2",
        "time": "2",
        "topic": "Event Handling",
        "options": [
            "btn.addEventListener(\"click\", fn)",
            "btn.onClick = fn",
            "btn.onclick = fn",
            "Both A and C"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "js_basic_27",
        "question_text_full": "How to create a new HTML element?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "DOM Manipulation",
        "points": "2",
        "time": "2",
        "topic": "Creating Elements",
        "options": [
            "document.newElement()",
            "document.createElement()",
            "create(\"div\")",
            "newElement(\"div\")"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_28",
        "question_text_full": "Which validates form input?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "DOM Manipulation",
        "points": "2",
        "time": "2",
        "topic": "Form Validation",
        "options": [
            "if (input.value === \"\")",
            "Using HTML5 required",
            "Using regex",
            "A and C"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "js_basic_29",
        "question_text_full": "How to loop through object keys in `obj`?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Loops & Objects",
        "options": [
            "for (let key in obj) {}",
            "for (let key of obj) {}",
            "obj.forEach()",
            "Object.map()"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_30",
        "question_text_full": "How to loop through array values?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Loops & Arrays",
        "options": [
            "for of",
            "for in",
            "forEach",
            "A and C"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "js_basic_31",
        "question_text_full": "What does JSON.stringify(obj) do?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "JSON",
        "options": [
            "Converts object to JSON string",
            "Parses JSON",
            "Stringifies string",
            "None"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_32",
        "question_text_full": "What does `try...catch` handle?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Error Handling",
        "options": [
            "Runtime errors",
            "Syntax errors",
            "Logical errors",
            "Compiling errors"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_33",
        "question_text_full": "How to check prime number `n`?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Algorithms",
        "options": [
            "Check divisibility up to `n-1`",
            "Check up to `sqrt(n)`",
            "Check against all numbers",
            "None"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_34",
        "question_text_full": "How to reverse string `str`?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Strings",
        "options": [
            "str.reverse()",
            "str.split(\"\").reverse().join(\"\")",
            "reverse(str)",
            "str.flip()"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_35",
        "question_text_full": "How to find max in array `arr`?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Arrays",
        "options": [
            "Math.max(arr)",
            "Math.max(...arr)",
            "arr.max()",
            "max(arr)"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_36",
        "question_text_full": "Which is a correct way to solve FizzBuzz for multiples of 3?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Logic",
        "options": [
            "Print “Fizz” for 3",
            "Print “Buzz” for 5",
            "Print just number always",
            "Print “FizzBuzz” for both"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_37",
        "question_text_full": "Which method can check palindrome strings efficiently?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Strings",
        "options": [
            "Compare with reversed string",
            "Two-pointer from ends",
            "Only checking first and last char",
            "Regex only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_38",
        "question_text_full": "Which of the following is the factorial of 5?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Algorithms",
        "options": [
            "24",
            "120",
            "100",
            "720"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_39",
        "question_text_full": "Which number is a valid Fibonacci number?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Algorithms",
        "options": [
            "4",
            "6",
            "3",
            "7"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_basic_40",
        "question_text_full": "How do you check if a number is even in JavaScript?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Operators",
        "options": [
            "n % 2 === 0",
            "n & 1 === 0",
            "n / 2 === 0",
            "n % 3 === 0"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_41",
        "question_text_full": "What is a valid way to sum the digits of a number?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Numbers",
        "options": [
            "Convert the number to string and sum characters",
            "Use mod and division in a loop",
            "Use Math.digits(n)",
            "Multiply all digits"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_basic_42",
        "question_text_full": "How can you count vowels in a string?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Strings",
        "options": [
            "Loop and check vowels",
            "Use string.length",
            "Use regex /\\\[aeiou]/gi",
            "Use string.split(' ')"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_basic_43",
        "question_text_full": "Which method can remove duplicates from an array?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Arrays",
        "options": [
            "[...new Set(arr)]",
            "Use filter() without indexOf",
            "Using reduce() only",
            "Sort array only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_44",
        "question_text_full": "Which method sorts an array in ascending order?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Arrays",
        "options": [
            "arr.sort((a,b) => a-b)",
            "arr.reverse()",
            "arr.sort((a,b) => b-a)",
            "arr.pop()"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_45",
        "question_text_full": "What is a way to find the second largest number in an array?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Arrays & Algorithms",
        "options": [
            "Sort the array and pick the second element",
            "Use Math.max() twice",
            "Use Set only",
            "Use filter() only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_46",
        "question_text_full": "How do you merge two arrays a1 and a2 in JavaScript?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Arrays",
        "options": [
            "a1.concat(a2)",
            "a1 + a2",
            "Use push() only",
            "Use map() only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_47",
        "question_text_full": "How to flatten a one-level nested array?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Array Methods",
        "options": [
            "arr.flat()",
            "arr.reduce() without concat",
            "arr.push() only",
            "arr.pop()"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_48",
        "question_text_full": "How to check if an array contains the value 5?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Arrays",
        "options": [
            "arr.includes(5)",
            "arr.has(5)",
            "arr.index(5)",
            "arr.find() only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_49",
        "question_text_full": "How do you create a timer in JavaScript?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Asynchronous JavaScript",
        "options": [
            "setTimeout(fn, ms)",
            "Timer(fn, ms)",
            "setInterval only",
            "clearTimeout(fn)"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_basic_50",
        "question_text_full": "How to store a key-value pair in LocalStorage?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Web APIs",
        "points": "2",
        "time": "2",
        "topic": "Storage",
        "options": [
            "localStorage.setItem(\"k\",\"v\")",
            "localStorage.getItem(\"k\")",
            "localStorage.delete(\"k\")",
            "localStorage.clear()"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_1",
        "question_text_full": "What does a deep copy differ from a shallow copy?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Objects & Arrays",
        "options": [
            "A deep copy duplicates nested objects, a shallow copy only top-level references",
            "A shallow copy duplicates all levels",
            "They are always the same",
            "Deep copy is faster"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_2",
        "question_text_full": "What feature allows functions to access variables from outer scope?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Scope & Closures",
        "options": [
            "Promises",
            "Closures",
            "Arrays",
            "Classes"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_intermediate_3",
        "question_text_full": "What is debounce used for?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Event Handling & Performance",
        "options": [
            "Limiting event handler calls until after a pause",
            "Repeating a function periodically",
            "Stopping all functions",
            "Immediately executing a function"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_4",
        "question_text_full": "What is event delegation?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "DOM Manipulation",
        "points": "2",
        "time": "2",
        "topic": "Event Handling",
        "options": [
            "Binding event handlers to a parent instead of individual elements",
            "Delegating tasks using promises",
            "Copying event listeners",
            "Using setTimeout"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_5",
        "question_text_full": "What structure handles function calls and execution in JavaScript?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Execution Context",
        "options": [
            "Scope chain",
            "Event loop",
            "Call stack",
            "Memory heap"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_intermediate_6",
        "question_text_full": "What is hoisting?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Scope & Variables",
        "options": [
            "Declaring variables at the top at runtime",
            "Lifting code out of loops",
            "Loop optimization",
            "Promises resolution"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_7",
        "question_text_full": "Which structure defines the lookup hierarchy for variables?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Scope",
        "options": [
            "Scope chain",
            "Event loop",
            "Call stack",
            "Closure"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_8",
        "question_text_full": "What does async/await simplify in JavaScript?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Asynchronous JavaScript",
        "options": [
            "Synchronous loops",
            "Asynchronous control flow",
            "DOM manipulation",
            "Array sorting"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_intermediate_9",
        "question_text_full": "How do you create a new Promise?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Promises",
        "options": [
            "`new Promise((res, rej) => ...)`",
            "`Promise.create()`",
            "`Promise((res, rej) => ...)`",
            "`new promise()`"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_10",
        "question_text_full": "What allows executing actions in sequence?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Promises",
        "options": [
            "Callback hell",
            "Promise chaining",
            "Global scope",
            "Immediate execution"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_intermediate_11",
        "question_text_full": "How do you handle errors in async/await?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Asynchronous JavaScript",
        "options": [
            "try…catch",
            ".then()",
            "finally only",
            "alert"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_12",
        "question_text_full": "What handles microtasks like promise callbacks before rendering?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Event Loop",
        "options": [
            "Call stack",
            "Event loop",
            "Callback queue",
            "Garbage collector"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_intermediate_13",
        "question_text_full": "How does `==` differ from `===`?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Equality",
        "options": [
            "`==` compares value only, `===` compares type and value",
            "`==` throws error on type mismatch",
            "`===` always coerces type",
            "They are identical"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_14",
        "question_text_full": "What distinguishes a function expression from a function declaration?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Functions",
        "options": [
            "Declarations are hoisted, expressions are not",
            "Expressions cannot be anonymous",
            "Declarations cannot use return",
            "No difference"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_15",
        "question_text_full": "What is an IIFE?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Functions",
        "options": [
            "Immediately Invoked Function Expression",
            "Integrated Input Function Execute",
            "Inline Function Injector",
            "None of the above"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_16",
        "question_text_full": "Which function is pure?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Functional Programming",
        "options": [
            "Relying only on arguments and no side effects",
            "Modifies global state",
            "Reads from DOM",
            "Uses randomness"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_17",
        "question_text_full": "What are first-class functions?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Functions",
        "options": [
            "Can be passed, returned, assigned like variables",
            "Only in classes",
            "Only arrow functions",
            "Means top-level functions"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_18",
        "question_text_full": "What does `bind()` do?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "'this' keyword",
        "options": [
            "Sets `this` permanently and returns a new function",
            "Immediately calls function",
            "Sets timeout",
            "Creates object"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_19",
        "question_text_full": "How does `this` behave in arrow functions?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "'this' keyword",
        "options": [
            "Inherits lexically from the parent",
            "Binds at call time",
            "Always the global object",
            "Undefined"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_20",
        "question_text_full": "What does destructuring do?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "ES6 Features",
        "options": [
            "Unpack values into variables from objects/arrays",
            "Deletes properties",
            "Clones objects",
            "Joins arrays"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_21",
        "question_text_full": "How to use the rest operator with functions?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "ES6 Features",
        "options": [
            "function(...rest)",
            "[...rest] = arr",
            "rest[arr]",
            "Not supported"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_22",
        "question_text_full": "What does the spread operator do?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "ES6 Features",
        "options": [
            "Expands array elements",
            "Masks variables",
            "Limits array length",
            "Converts to string"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_23",
        "question_text_full": "What syntax imports modules in ES6?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Modules",
        "options": [
            "import {x} from 'module'",
            "require('module')",
            "include 'module'",
            "load 'module'"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_24",
        "question_text_full": "What are tagged template literals?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "ES6 Features",
        "options": [
            "Functions processing a template literal",
            "Comments in templates",
            "Unused syntax",
            "Deprecated feature"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_25",
        "question_text_full": "What does nullish coalescing operator (`??`) do?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Operators",
        "options": [
            "Returns right operand if left is null/undefined",
            "Logical OR",
            "Bitwise OR",
            "String concat"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_26",
        "question_text_full": "What allows a unique set of values?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Data Structures",
        "options": [
            "Map",
            "Array",
            "Set",
            "WeakMap"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_intermediate_27",
        "question_text_full": "How to create a generator function?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Recall",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Iterators & Generators",
        "options": [
            "function* gen() {}",
            "function gen() { return yield; }",
            "generator gen() {}",
            "Not in JS"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_28",
        "question_text_full": "What is recursion?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Functions & Algorithms",
        "options": [
            "Function calling itself",
            "Loop over array",
            "Using map",
            "Not possible in JS"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_29",
        "question_text_full": "How to flatten nested arrays one level deep?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Arrays",
        "options": [
            "arr.flat()",
            "Loop and concat",
            "Spread into new array",
            "Both B and C"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "js_intermediate_30",
        "question_text_full": "What does a deep clone need?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Objects & Arrays",
        "options": [
            "Recursively copy all nested structures",
            "Object.assign only",
            "JSON methods always safe",
            "Not recommended"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_31",
        "question_text_full": "What is memoization?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Performance & Optimization",
        "options": [
            "Caching previous results for optimization",
            "Sorting arrays",
            "DOM manipulation",
            "CSS styling"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_32",
        "question_text_full": "How to write a custom `map()` function?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Array Methods",
        "options": [
            "Loop over array and apply callback",
            "Use reduce only",
            "Spread operator only",
            "Not allowed"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_33",
        "question_text_full": "What is a polyfill?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Web Development",
        "options": [
            "Custom method for older browsers",
            "CSS style",
            "Built-in function",
            "Obsolete"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_34",
        "question_text_full": "What does custom sort require?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Arrays",
        "options": [
            "A comparator function `a-b`",
            "arr.sort() only",
            "Spread operator",
            "Array reverse"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_35",
        "question_text_full": "How to group objects by key in an array?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Array Methods & Objects",
        "options": [
            "Use reduce and accumulate into an object",
            "Use forEach only",
            "Sort only",
            "filter only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_36",
        "question_text_full": "Which technique is used for string/array pattern problems to track a subset of elements?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "Algorithms",
        "points": "2",
        "time": "2",
        "topic": "Data Structures",
        "options": [
            "Sliding window",
            "Frequency counter",
            "CSS only",
            "HTTP protocol"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_intermediate_37",
        "question_text_full": "What search technique works on sorted arrays to find a value efficiently?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "Algorithms",
        "points": "2",
        "time": "2",
        "topic": "Search Algorithms",
        "options": [
            "Two-pointer sum search",
            "Binary search",
            "Bubble sort",
            "Linear search"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_intermediate_38",
        "question_text_full": "How can you check if two strings are anagrams by sorting?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Algorithms",
        "points": "2",
        "time": "2",
        "topic": "Strings",
        "options": [
            "Sort and compare",
            "Frequency counters",
            "JSON.stringify comparison",
            "Regex only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_39",
        "question_text_full": "What is a simple method to reverse the words in a sentence?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Strings",
        "options": [
            "Split, reverse, join",
            "Loop manual indexing",
            "Reverse each word only",
            "Regex replace"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_40",
        "question_text_full": "Which technique finds the longest substring without repeated characters using a window?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "Algorithms",
        "points": "2",
        "time": "2",
        "topic": "Strings & Algorithms",
        "options": [
            "Sliding window",
            "Brute force nested loops",
            "Frequency map",
            "Regex only"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_intermediate_41",
        "question_text_full": "How do you validate a string of parentheses correctly?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "Algorithms",
        "points": "2",
        "time": "2",
        "topic": "Data Structures",
        "options": [
            "Use stack to push open and pop on close",
            "Count only opens",
            "Regex only",
            "Two pointer"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_42",
        "question_text_full": "Which array methods implement stack behavior in JavaScript?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Data Structures",
        "options": [
            "push and pop",
            "shift and unshift",
            "only forEach",
            "filter only"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "js_intermediate_43",
        "question_text_full": "What data structure helps implement LRU Cache with key ordering?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "Algorithms",
        "points": "2",
        "time": "2",
        "topic": "Data Structures",
        "options": [
            "Use Map for keys ordering",
            "Maintain usage tracking manually",
            "Use Set only",
            "Use array only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_44",
        "question_text_full": "Which methods are essential for a custom event emitter?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Application",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Design Patterns",
        "options": [
            "on, emit, off",
            "Using callbacks in publish-subscribe pattern",
            "Using DOM event system",
            "addEventListener, dispatchEvent, removeEventListener"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "js_intermediate_45",
        "question_text_full": "What approach manages limited concurrency in a basic Promise pool?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Asynchronous JavaScript",
        "options": [
            "Track active promises and queue others",
            "Use Promise.all only",
            "Use async/await with for loop",
            "Use recursion and shift queue"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_intermediate_46",
        "question_text_full": "How can you prevent race conditions with promises using a lock?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Asynchronous JavaScript",
        "options": [
            "Use lock flags",
            "Queue updates serially",
            "Use Promise.race()",
            "Use asyncMutex logic"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "js_intermediate_47",
        "question_text_full": "Which method can deep-freeze an object recursively?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Object Mutability",
        "options": [
            "Object.freeze() recursively",
            "Use JSON.stringify/parse",
            "Use proxy to prevent changes",
            "Spread operator"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_intermediate_48",
        "question_text_full": "How can you detect circular references in objects safely?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "JavaScript",
        "points": "2",
        "time": "2",
        "topic": "Data Structures",
        "options": [
            "Tracking visited objects with WeakSet",
            "Using JSON.stringify directly",
            "Custom traversal with guard",
            "Comparing references only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "js_intermediate_49",
        "question_text_full": "Which pattern is fundamental to Pub/Sub implementations?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "Design Patterns",
        "points": "2",
        "time": "2",
        "topic": "Event-Driven Programming",
        "options": [
            "Subscribe, publish channels",
            "One central broker",
            "Using EventEmitter",
            "Direct method calls only"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "js_intermediate_50",
        "question_text_full": "What is key to writing modular and reusable JavaScript code?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Conceptual Understanding",
        "domain": "Software Engineering",
        "points": "2",
        "time": "2",
        "topic": "Code Organization",
        "options": [
            "Writing modular reusable functions",
            "Understanding scope and closures",
            "Using only var for variables",
            "Handling async correctly"
        ],
        "correct_answers": [
            3
        ]
    },
    {
      "question_id": "js_advanced_1",
      "question_text_full": "In JavaScript’s event loop, which queue executes immediately after the current executing script completes?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Core Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Asynchronous JavaScript",
      "options": [
        "Callback Queue",
        "Microtask Queue",
        "Render Queue",
        "Task Queue"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "js_advanced_2",
      "question_text_full": "What is a common advanced use case of closures in JavaScript?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Language Fundamentals",
      "options": [
        "Creating private variables and maintaining state across function calls",
        "Increasing global variables",
        "Preventing garbage collection",
        "Converting functions to strings"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_3",
      "question_text_full": "Which behavior correctly describes Promise chaining in async/await?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Core Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Asynchronous JavaScript",
      "options": [
        "Each await pauses execution until the Promise resolves or rejects",
        "All Promises run concurrently by default",
        "Promises cannot be chained",
        "Async functions return undefined"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_4",
      "question_text_full": "Which optimization technique is used by modern JS engines like V8 to improve performance?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "JavaScript Engine",
      "options": [
        "Just-In-Time (JIT) compilation",
        "Source-to-source translation",
        "Manual memory management",
        "Interpretation without caching"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_5",
      "question_text_full": "What common pitfall occurs with prototype inheritance in JavaScript?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Object-Oriented Programming",
      "options": [
        "Shared mutable state across instances",
        "No prototype chain",
        "Overriding built-in primitives",
        "Automatic deep cloning of objects"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_6",
      "question_text_full": "When implementing a custom `bind` method, what must be preserved?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Object-Oriented Programming",
      "options": [
        "The original function’s context (`this`) and arguments partially applied",
        "Ignoring arguments",
        "Always binding to global context",
        "Returning a new class instance"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_7",
      "question_text_full": "Which statement about JavaScript Symbols is true?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Advanced Language Features",
      "options": [
        "Symbols are unique and can be used as non-enumerable property keys",
        "Symbols behave like strings in all contexts",
        "Symbols can be automatically serialized by JSON.stringify",
        "Symbols can be cloned via spread operator"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_8",
      "question_text_full": "To create a custom iterable, which method must an object implement?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Advanced Language Features",
      "options": [
        "`[Symbol.iterator]()` that returns an iterator object with `next()` method",
        "`forEach()` method",
        "`map()` method",
        "`toString()` method"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_9",
      "question_text_full": "What advantage do asynchronous generators provide over normal generators?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Advanced Language Features",
      "options": [
        "Allow yielding Promises and awaiting asynchronous data streams",
        "Block execution until all data is available",
        "Convert generators into synchronous iterators",
        "Remove support for `for...of` loops"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_10",
      "question_text_full": "Which Proxy trap intercepts property assignment operations?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Advanced Language Features",
      "options": [
        "set",
        "get",
        "apply",
        "construct"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_11",
      "question_text_full": "What is a primary cause of memory leaks in JavaScript?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Memory Management",
      "options": [
        "Unintentional references preventing garbage collection",
        "Excessive use of `let` and `const`",
        "Frequent event listener removals",
        "Using `WeakMap` improperly"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_12",
      "question_text_full": "Which of the following correctly describes a core feature of an EventEmitter implementation?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Design Patterns",
      "options": [
        "Emitting named events to multiple registered listeners",
        "Automatically serializing event data",
        "Forcing listeners to execute synchronously",
        "Disallowing event removal"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_13",
      "question_text_full": "Microtask starvation occurs when:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Core Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Asynchronous JavaScript",
      "options": [
        "Microtasks continuously queue without allowing macrotasks to run",
        "No microtasks exist",
        "Only macrotasks run without microtasks",
        "The event loop is idle"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_14",
      "question_text_full": "Which style best describes custom async control flow libraries?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Asynchronous JavaScript",
      "options": [
        "Using continuation passing and managing promise chains explicitly",
        "Using synchronous blocking calls",
        "Avoiding callbacks entirely",
        "Using only event bubbling"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_15",
      "question_text_full": "Which Promise combinator settles as soon as the first Promise settles?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Core Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Asynchronous JavaScript",
      "options": [
        "Promise.race()",
        "Promise.all()",
        "Promise.any()",
        "Promise.allSettled()"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_16",
      "question_text_full": "What is a common retry mechanism in async error handling?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Asynchronous JavaScript",
      "options": [
        "Exponential backoff with jitter to reduce retry storms",
        "Immediate infinite retries",
        "Ignoring errors silently",
        "Blocking the main thread during retries"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_17",
      "question_text_full": "Which feature is crucial for advanced regex pattern matching?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "String Manipulation",
      "options": [
        "Use of lookahead and lookbehind assertions",
        "Ignoring case sensitivity always",
        "Only matching from string start",
        "Avoiding group captures"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_18",
      "question_text_full": "What is the main benefit of Trie data structures?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Data Structures & Algorithms",
      "options": [
        "Efficient prefix-based lookup for autocomplete",
        "Storing unordered sets only",
        "Fast numeric calculations",
        "Reducing memory usage by flattening objects"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_19",
      "question_text_full": "Which graph traversal algorithm is typically implemented recursively?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Data Structures & Algorithms",
      "options": [
        "Depth-First Search (DFS)",
        "Breadth-First Search (BFS)",
        "Dijkstra’s algorithm",
        "Topological sort"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_20",
      "question_text_full": "What characteristic defines the sliding window technique?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Data Structures & Algorithms",
      "options": [
        "Maintaining a dynamic subset or range of elements for optimized computation",
        "Sorting arrays before processing",
        "Recursively searching the entire dataset each time",
        "Using fixed-sized buffers only"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_21",
      "question_text_full": "Which approach is key to implementing an efficient LRU cache?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Data Structures & Algorithms",
      "options": [
        "Combining a doubly linked list with a hash map for O(1) insert and lookup",
        "Using only arrays and linear search",
        "Sorting cache entries on every access",
        "Storing values in a binary search tree only"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_22",
      "question_text_full": "What is required to maintain heap properties during insertion and removal?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Data Structures & Algorithms",
      "options": [
        "Heapify operations (bubble up / bubble down)",
        "Sorting the heap array every time",
        "Using linked lists only",
        "Ignoring heap order on deletion"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_23",
      "question_text_full": "What makes linked lists harder to optimize in JavaScript compared to arrays?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Data Structures & Algorithms",
      "options": [
        "Lack of built-in native linked list structure and cache inefficiency",
        "Arrays cannot be resized dynamically",
        "Linked lists cannot store objects",
        "Linked lists do not support iteration"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_24",
      "question_text_full": "Which property is essential for balanced tree data structures like AVL trees?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Data Structures & Algorithms",
      "options": [
        "Height difference (balance factor) constraints at each node",
        "No duplicate values allowed",
        "Fixed number of children per node",
        "Storing only sorted arrays"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_25",
      "question_text_full": "Which string search algorithm utilizes a prefix function for efficient matching?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Data Structures & Algorithms",
      "options": [
        "Knuth-Morris-Pratt (KMP)",
        "Rabin-Karp",
        "Boyer-Moore",
        "Naive search"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_26",
      "question_text_full": "Dynamic programming relies heavily on:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Data Structures & Algorithms",
      "options": [
        "Overlapping subproblems and memoization",
        "Pure recursion with no caching",
        "Iterating arrays only",
        "Ignoring intermediate results"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_27",
      "question_text_full": "Middleware architecture is mainly beneficial because it:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Design Patterns",
      "options": [
        "Allows chaining of processing steps with shared context",
        "Forces synchronous execution",
        "Prevents modularization",
        "Avoids error handling"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_28",
      "question_text_full": "What differentiates Observer pattern from Pub/Sub?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Design Patterns",
      "options": [
        "Observer has direct references between subjects and observers; Pub/Sub uses an event bus for decoupling",
        "Pub/Sub requires global variables",
        "Observer cannot remove listeners",
        "Pub/Sub is synchronous only"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_29",
      "question_text_full": "Functional programming patterns like currying allow:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Functional Programming",
      "options": [
        "Partial application of functions for reusable and composable code",
        "Global state mutation",
        "Avoiding function returns",
        "Using only imperative loops"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_30",
      "question_text_full": "Debounce techniques typically:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Performance Optimization",
      "options": [
        "Delay function execution until after a pause in events",
        "Immediately call the function on every event",
        "Cancel all events permanently",
        "Use synchronous blocking loops"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_31",
      "question_text_full": "Singleton pattern using closures ensures:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Design Patterns",
      "options": [
        "A single shared instance accessible through controlled API",
        "Multiple instances created per call",
        "Global variables exposed directly",
        "Automatic garbage collection prevention"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_32",
      "question_text_full": "A custom dependency injection container typically supports:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Design Patterns",
      "options": [
        "Dynamic resolution and injection of dependencies at runtime",
        "Hardcoded global instances only",
        "No constructor injection",
        "Avoiding interface abstractions"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_33",
      "question_text_full": "Mini template engines generally use:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Web Development",
      "options": [
        "String interpolation and token replacement for dynamic content rendering",
        "Only static HTML without dynamic data",
        "Blocking the main thread indefinitely",
        "Ignoring security concerns like XSS"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_34",
      "question_text_full": "JavaScript code splitting and lazy loading improves performance by:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Performance Optimization",
      "options": [
        "Deferring module loading until actually needed",
        "Loading all code upfront",
        "Blocking UI rendering",
        "Increasing initial bundle size"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_35",
      "question_text_full": "Virtual DOM diffing algorithms primarily aim to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Web Development",
      "options": [
        "Minimize actual DOM updates by comparing virtual trees",
        "Replace the entire DOM on each update",
        "Avoid rendering any changes",
        "Use string concatenation for DOM updates"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_36",
      "question_text_full": "What is an essential feature of the Shadow DOM in Web Components?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Web APIs",
      "options": [
        "Isolation of DOM subtree from main document",
        "Direct manipulation of parent DOM styles",
        "Style encapsulation preventing leakage",
        "Inheriting global event listeners automatically"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "js_advanced_37",
      "question_text_full": "Which advantage do Web Workers provide?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Core Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Web APIs",
      "options": [
        "Running scripts in background threads without blocking UI",
        "Direct DOM manipulation from worker threads",
        "Parallelizing heavy computations",
        "Automatic synchronization with main thread variables"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "js_advanced_38",
      "question_text_full": "Which feature supports offline storage in IndexedDB?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Core Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Web APIs",
      "options": [
        "Support for transactions ensuring consistency",
        "Built-in encryption of data",
        "Synchronous blocking calls for transactions",
        "Asynchronous API for large data storage"
      ],
      "correct_answers": [
        3
      ]
    },
    {
      "question_id": "js_advanced_39",
      "question_text_full": "What is a secure practice for cross-origin communication with postMessage?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Web Security",
      "options": [
        "Using global variables to store message data",
        "Allowing unrestricted message passing",
        "Serializing data before sending",
        "Validating the origin of messages"
      ],
      "correct_answers": [
        3
      ]
    },
    {
      "question_id": "js_advanced_40",
      "question_text_full": "Which step is essential when implementing drag-and-drop manually?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Web APIs",
      "options": [
        "Reloading page after drop event",
        "Using only HTML5 Drag and Drop API",
        "Listening to pointer or mouse events for drag start, move, and end",
        "Dynamically updating element positions during drag"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "js_advanced_41",
      "question_text_full": "Which pattern helps manage concurrency limits in Promise pools?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Asynchronous JavaScript",
      "options": [
        "Controlling resolution order with priorities",
        "Rejecting new Promises immediately when pool is full",
        "Queuing pending Promises and limiting parallel execution",
        "Running all Promises in parallel with no limits"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "js_advanced_42",
      "question_text_full": "Which benefit does implementing backpressure with async generators provide?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Asynchronous JavaScript",
      "options": [
        "Running all producers simultaneously without pause",
        "Automatically retrying failed data chunks",
        "Regulating data flow to prevent overwhelming consumers",
        "Pausing data generation when consumer is slow"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "js_advanced_43",
      "question_text_full": "What helps detect and avoid race conditions in async JavaScript?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Asynchronous JavaScript",
      "options": [
        "Avoiding any shared state altogether",
        "Ignoring Promise resolution order",
        "Using locks or mutex-like constructs",
        "Running all async operations synchronously"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "js_advanced_44",
      "question_text_full": "Which part is included in custom JavaScript event loop implementations?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Asynchronous JavaScript",
      "options": [
        "Blocking the thread during event loop execution",
        "Continuously polling the task queues",
        "Allowing nested event loops to run synchronously",
        "Prioritizing macrotasks before microtasks"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "js_advanced_45",
      "question_text_full": "Which memory management technique is used by modern JavaScript engines?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Memory Management",
      "options": [
        "Complete disabling of garbage collection",
        "Manual memory freeing by the developer",
        "Generational garbage collection",
        "Incremental and concurrent garbage collection"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "js_advanced_46",
      "question_text_full": "What is typically required to implement undo/redo functionality?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Problem Solving",
      "options": [
        "Continuous event listener removal",
        "Blocking UI updates during undo operations",
        "Maintaining command stacks for executed and undone actions",
        "Redo stack reset after new action"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "js_advanced_47",
      "question_text_full": "Which advanced Proxy use case is common?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Advanced Language Features",
      "options": [
        "Preventing all property reads entirely",
        "Forcing garbage collection manually",
        "Auto-binding methods to original object context",
        "Validation of property assignments"
      ],
      "correct_answers": [
        3
      ]
    },
    {
      "question_id": "js_advanced_48",
      "question_text_full": "Which JS performance profiling technique is useful?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Performance Optimization",
      "options": [
        "Blocking the main thread intentionally for tests",
        "Inserting manual timing and logging calls",
        "Heap snapshot comparison and leak detection",
        "Disabling JIT compiler to measure baseline performance"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "js_advanced_49",
      "question_text_full": "Which strategy optimizes Promise combinators for large concurrent workloads?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Application of Concepts",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Asynchronous JavaScript",
      "options": [
        "Ignoring rejected Promises in Promise.all",
        "Batching Promise resolutions",
        "Using synchronous callbacks instead of Promises",
        "Limiting concurrency with pools"
      ],
      "correct_answers": [
        3
      ]
    },
    {
      "question_id": "js_advanced_50",
      "question_text_full": "Which characteristic makes functional programming effective in JavaScript?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Conceptual Understanding",
      "domain": "Software Engineering",
      "points": "2",
      "time": "2",
      "topic": "Functional Programming",
      "options": [
        "Using synchronous blocking loops exclusively",
        "Heavy reliance on global mutable state",
        "Immutability and pure functions",
        "Avoiding side effects and shared state"
      ],
      "correct_answers": [
        2
      ]
    }
  ]

class Command(BaseCommand):
    help = 'Import JavaScript Questions'

    def handle(self, *args, **kwargs):
        for q in QUESTIONS:
            JavaScriptQuestion.objects.update_or_create(
                question_id=q["question_id"],
                defaults=q
            )
        self.stdout.write(self.style.SUCCESS('JavaScript questions imported!'))