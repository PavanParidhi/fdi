from django.core.management.base import BaseCommand
from employer_app.models import CSharpQuestion

QUESTIONS = [
    {
        "question_id": "csharp_fresher_1",
        "question_text_full": "What is the default value of an uninitialized int variable in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Variables & Data Types",
        "options": [
            "1",
            "null",
            "0",
            "Undefined"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_2",
        "question_text_full": "Which keyword is used to perform multiple conditional checks in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Control Flow",
        "options": [
            "case",
            "loop",
            "select",
            "switch"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "csharp_fresher_3",
        "question_text_full": "Which loop guarantees at least one execution of the loop body?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Control Flow",
        "options": [
            "for",
            "do-while",
            "while",
            "foreach"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_4",
        "question_text_full": "How do you declare a one-dimensional array of integers with 5 elements?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Arrays",
        "options": [
            "int arr[5];",
            "int[] arr = new int[5];",
            "int arr = new int[];",
            "array<int> arr = new array<int>(5);"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_5",
        "question_text_full": "Which method/property returns the length of a string in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Strings",
        "options": [
            "Count() method",
            "Size() method",
            "Length property",
            "GetLength() method"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_6",
        "question_text_full": "Which keyword allows passing a parameter by reference?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Methods & Parameters",
        "options": [
            "out",
            "params",
            "in",
            "ref"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "csharp_fresher_7",
        "question_text_full": "Which block always executes whether or not an exception occurs?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Exception Handling",
        "points": "2",
        "time": "2-00",
        "topic": "Exception Handling",
        "options": [
            "catch",
            "throw",
            "finally",
            "try"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_8",
        "question_text_full": "What is the process of creating an instance of a class called?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Object-Oriented Programming (OOP)",
        "points": "2",
        "time": "2-00",
        "topic": "Classes & Objects",
        "options": [
            "Compilation",
            "Initialization",
            "Instantiation",
            "Declaration"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_9",
        "question_text_full": "What feature allows control over how fields are accessed in a class?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Object-Oriented Programming (OOP)",
        "points": "2",
        "time": "2-00",
        "topic": "Properties",
        "options": [
            "Events",
            "Properties",
            "Methods",
            "Namespaces"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_10",
        "question_text_full": "What is a constructor primarily used for?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Object-Oriented Programming (OOP)",
        "points": "2",
        "time": "2-00",
        "topic": "Constructors",
        "options": [
            "Destroying objects",
            "Overloading methods",
            "Defining interfaces",
            "Initializing objects"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "csharp_fresher_11",
        "question_text_full": "What does the static keyword denote in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Object-Oriented Programming (OOP)",
        "points": "2",
        "time": "2-00",
        "topic": "Static Members",
        "options": [
            "Member belongs to the class rather than any instance",
            "Member is private",
            "Member is read-only",
            "Member is virtual"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_fresher_12",
        "question_text_full": "Which keyword is used to inherit from a base class?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Object-Oriented Programming (OOP)",
        "points": "2",
        "time": "2-00",
        "topic": "Inheritance",
        "options": [
            "inherits",
            ": (colon)",
            "extends",
            "super"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_13",
        "question_text_full": "What is method overloading?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Object-Oriented Programming (OOP)",
        "points": "2",
        "time": "2-00",
        "topic": "Polymorphism",
        "options": [
            "Changing method return types dynamically",
            "Defining multiple methods with the same name but different parameters",
            "Overriding base class methods",
            "Using only static methods"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_14",
        "question_text_full": "Which type of class cannot be instantiated directly?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Object-Oriented Programming (OOP)",
        "points": "2",
        "time": "2-00",
        "topic": "Abstract Classes",
        "options": [
            "Abstract class",
            "Static class",
            "Sealed class",
            "Partial class"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_fresher_15",
        "question_text_full": "What is required when implementing an interface?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Object-Oriented Programming (OOP)",
        "points": "2",
        "time": "2-00",
        "topic": "Interfaces",
        "options": [
            "Using inheritance",
            "Declaring new properties",
            "Implementing all its members",
            "Defining constructors"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_16",
        "question_text_full": "What is the underlying type of an enum by default?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Enums",
        "options": [
            "byte",
            "int",
            "string",
            "object"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_17",
        "question_text_full": "Which collection provides key-value storage?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Collections",
        "points": "2",
        "time": "2-00",
        "topic": "Dictionary",
        "options": [
            "List<T>",
            "Queue<T>",
            "Dictionary<TKey, TValue>",
            "Stack<T>"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_18",
        "question_text_full": "What is the benefit of generics?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Generics",
        "options": [
            "Type safety without boxing/unboxing",
            "Allowing only int types",
            "Reducing method overloading",
            "Automatic garbage collection"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_fresher_19",
        "question_text_full": "What are delegates used for in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Delegates",
        "options": [
            "To perform I/O operations",
            "To encapsulate method references",
            "To manage memory",
            "To handle exceptions"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_20",
        "question_text_full": "Which syntax represents a lambda expression?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Lambda Expressions",
        "options": [
            "(x) => x * x",
            "lambda x: x * x",
            "function(x) { return x * x; }",
            "def x => x * x"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_fresher_21",
        "question_text_full": "What does LINQ stand for?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "LINQ",
        "points": "2",
        "time": "2-00",
        "topic": "LINQ Basics",
        "options": [
            "Linear Integrated Queue",
            "Language Integrated Query",
            "Linked Indexed Query",
            "Local Indexed Query"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_22",
        "question_text_full": "Which operator returns the left-hand operand if it is not null; otherwise, returns the right-hand operand?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Operators",
        "options": [
            "?: (ternary)",
            "?? (null-coalescing)",
            "&& (and)",
            "|| (or)"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_23",
        "question_text_full": "What is a tuple?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Tuples",
        "options": [
            "A loop construct",
            "A collection of objects with the same type",
            "A string format method",
            "A data structure that holds multiple values of possibly different types"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "csharp_fresher_24",
        "question_text_full": "What is a key difference between structs and classes?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Structs vs Classes",
        "options": [
            "Classes cannot implement interfaces",
            "Structs support inheritance",
            "Structs are value types, classes are reference types",
            "Structs cannot have methods"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_25",
        "question_text_full": "Which access modifier restricts member access to within the declaring class only?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Access Modifiers",
        "options": [
            "private",
            "public",
            "protected",
            "internal"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_fresher_26",
        "question_text_full": "Which keyword is used to include namespaces?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Namespaces",
        "options": [
            "namespace",
            "import",
            "using",
            "include"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_27",
        "question_text_full": "Which method is used to read all text from a file?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "I/O",
        "points": "2",
        "time": "2-00",
        "topic": "File I/O",
        "options": [
            "File.Read()",
            "File.Open()",
            "File.GetText()",
            "File.ReadAllText()"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "csharp_fresher_28",
        "question_text_full": "What is the base case in recursion?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Recursion",
        "options": [
            "Exception handler",
            "Infinite loop condition",
            "The recursive call itself",
            "Condition that stops recursion"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "csharp_fresher_29",
        "question_text_full": "Which struct represents a duration of time?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Time & Date",
        "options": [
            "DateTime",
            "TimeSpan",
            "Stopwatch",
            "Timer"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_30",
        "question_text_full": "Which class is used to run asynchronous tasks?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Tasks",
        "options": [
            "Async",
            "Thread",
            "Process",
            "Task"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "csharp_fresher_31",
        "question_text_full": "What happens when an exception is thrown but not caught?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "Exception Handling",
        "points": "2",
        "time": "2-00",
        "topic": "Exception Handling",
        "options": [
            "Program terminates with an error",
            "Exception converts to warning",
            "Program ignores it",
            "Exception is logged but program continues"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_fresher_32",
        "question_text_full": "How do you format a string with variables inline?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Strings",
        "options": [
            "Using string.Format with positional arguments only",
            "Using ToString() only",
            "Using string.Concat() only",
            "Using string interpolation with $\"\\\"...\\\"\" syntax"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "csharp_fresher_33",
        "question_text_full": "What is boxing in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Type Conversion",
        "options": [
            "Copying an object",
            "Converting a value type to object type",
            "Converting object to string",
            "Converting reference type to value type"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_34",
        "question_text_full": "Which operator is used for explicit casting?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Type Conversion",
        "options": [
            "as",
            "typeof",
            "is",
            "(Type)variable"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "csharp_fresher_35",
        "question_text_full": "Which tool is typically used for debugging C# code?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Development Tools",
        "points": "2",
        "time": "2-00",
        "topic": "Debugging",
        "options": [
            "Visual Studio Debugger",
            "Command prompt",
            "Notepad",
            "MS Paint"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_fresher_36",
        "question_text_full": "Which collection allows dynamic resizing and fast access?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Collections",
        "points": "2",
        "time": "2-00",
        "topic": "List",
        "options": [
            "List<T>",
            "Array",
            "Queue<T>",
            "Stack<T>"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_fresher_37",
        "question_text_full": "Which advantage does StringBuilder have over regular string concatenation?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Application",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Strings",
        "options": [
            "Reduced memory allocations",
            "Automatic garbage collection",
            "Better performance for multiple modifications",
            "Immutable string storage"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_38",
        "question_text_full": "Which console method is used for input?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "I/O",
        "points": "2",
        "time": "2-00",
        "topic": "Console I/O",
        "options": [
            "Console.Read()",
            "Console.ReadLine()",
            "Console.ReadKey()",
            "Console.Write()"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_39",
        "question_text_full": "Which is true about indexers?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Object-Oriented Programming (OOP)",
        "points": "2",
        "time": "2-00",
        "topic": "Indexers",
        "options": [
            "They can have multiple parameters",
            "They allow objects to be indexed like arrays",
            "They must be static",
            "Only one indexer per class is allowed"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_40",
        "question_text_full": "Which correctly describes value types?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Value vs Reference Types",
        "options": [
            "Stored on heap",
            "Assigned by reference",
            "Assigned by value",
            "Stored in managed memory only"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_41",
        "question_text_full": "Which is a feature of nullable reference types in C# 8.0+?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Nullability",
        "options": [
            "Allow null assignment by default",
            "Compile-time nullability warnings",
            "Automatically convert nulls to empty strings",
            "No warnings about null values"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_42",
        "question_text_full": "Which is true about IDisposable and using statement?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": ".NET Framework",
        "points": "2",
        "time": "2-00",
        "topic": "IDisposable & Using",
        "options": [
            "using prevents exceptions inside the block",
            "IDisposable replaces try-catch",
            "using ensures Dispose is called automatically",
            "IDisposable is only for managed resources"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_43",
        "question_text_full": "Which describes C# attributes?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Attributes",
        "options": [
            "Metadata added to code elements",
            "Used only for comments",
            "Cannot have parameters",
            "Do not affect runtime behavior"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_fresher_44",
        "question_text_full": "Which describes garbage collection in .NET?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": ".NET Framework",
        "points": "2",
        "time": "2-00",
        "topic": "Garbage Collection",
        "options": [
            "Requires manual memory freeing",
            "Uses generational approach for efficiency",
            "Blocks application during collection",
            "Runs on a separate thread"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_45",
        "question_text_full": "Which describes unit testing benefits?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Software Engineering",
        "points": "2",
        "time": "2-00",
        "topic": "Unit Testing",
        "options": [
            "Guarantees zero bugs in production",
            "Automates code verification",
            "Replaces code reviews entirely",
            "Detects bugs early"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "csharp_fresher_46",
        "question_text_full": "Which is a common LINQ operation?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "LINQ",
        "points": "2",
        "time": "2-00",
        "topic": "LINQ Operations",
        "options": [
            "Save (persistence)",
            "Execute (SQL execution)",
            "Where (filtering)",
            "Delete"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_fresher_47",
        "question_text_full": "Which is a valid way to handle command-line arguments in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Command-line Arguments",
        "options": [
            "Using appsettings.json exclusively",
            "Parsing Environment.GetCommandLineArgs()",
            "Using external config files only",
            "Reading Console.ReadLine() inside Main"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_fresher_48",
        "question_text_full": "Which describes Singleton pattern features?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Design Patterns",
        "points": "2",
        "time": "2-00",
        "topic": "Singleton Pattern",
        "options": [
            "Only one instance per application",
            "Allows multiple instances via constructor",
            "Requires inheritance from a base Singleton class",
            "Usually implemented with static members"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_fresher_49",
        "question_text_full": "Which correctly describes Dictionary<TKey, TValue>?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Collections",
        "points": "2",
        "time": "2-00",
        "topic": "Dictionary",
        "options": [
            "Both allow duplicate entries",
            "HashSet maintains insertion order",
            "HashSet stores unique values only",
            "Dictionary stores key-value pairs"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "csharp_fresher_50",
        "question_text_full": "Which is true about async and await in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Knowledge",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Async & Await",
        "options": [
            "async methods must return void only",
            "async marks a method as asynchronous",
            "async methods always run on a new thread",
            "await pauses execution only if exceptions occur"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_intermediate_1",
        "question_text_full": "Which data structure is most efficient for solving the Two Sum problem?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Hash Table",
        "options": [
            "Linked List",
            "HashSet",
            "Dictionary",
            "Queue"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_intermediate_2",
        "question_text_full": "What is the time complexity of finding the longest substring without repeating characters using sliding window?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Sliding Window",
        "options": [
            "O(n²)",
            "O(n log n)",
            "O(n)",
            "O(log n)"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_intermediate_3",
        "question_text_full": "What is the median of two sorted arrays if their combined length is even?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Arrays & Searching",
        "options": [
            "The average of the two middle elements",
            "The middle element of the first array",
            "The smaller of the two medians",
            "The larger of the two medians"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_4",
        "question_text_full": "Which algorithm helps find the Kth largest element in an unsorted array efficiently?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Sorting & Selection",
        "options": [
            "Bubble Sort",
            "Quick Select",
            "Merge Sort",
            "Linear Search"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_intermediate_5",
        "question_text_full": "What technique is used to find the ceiling value in a sorted rotated array?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Binary Search",
        "options": [
            "Binary Search",
            "Linear Scan",
            "Depth First Search",
            "Hashing"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_6",
        "question_text_full": "How is searching for an element in a 2D matrix sorted row-wise and column-wise done efficiently?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Matrix & Search",
        "options": [
            "Depth First Search",
            "Binary Search starting from the top right corner",
            "Hashing",
            "Breadth First Search"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_intermediate_7",
        "question_text_full": "What technique helps find all anagrams of a string in another string?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Strings & Sliding Window",
        "options": [
            "Sliding Window with Frequency Count",
            "Binary Search",
            "Backtracking",
            "Dynamic Programming"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_8",
        "question_text_full": "Which algorithm is commonly used to find the longest palindromic substring in O(n²)?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Dynamic Programming",
        "options": [
            "Manacher’s Algorithm",
            "Dynamic Programming",
            "Greedy",
            "Binary Search"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_intermediate_9",
        "question_text_full": "What approach is used to find the longest increasing subsequence efficiently?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Dynamic Programming",
        "options": [
            "Dynamic Programming with Binary Search",
            "Recursion",
            "Hashing",
            "Sorting"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_10",
        "question_text_full": "Kadane’s algorithm is used to solve which problem?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Dynamic Programming",
        "options": [
            "Maximum Subarray Sum",
            "Minimum Subarray Sum",
            "Maximum Product Subarray",
            "Longest Increasing Subsequence"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_11",
        "question_text_full": "What is the key step in merging intervals?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Intervals",
        "options": [
            "Sorting intervals by start time",
            "Hashing intervals",
            "Using a stack only",
            "Using binary search"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_12",
        "question_text_full": "To insert an interval into a list of non-overlapping intervals, what is the first step?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Intervals",
        "options": [
            "Merge all intervals",
            "Sort intervals",
            "Find correct position using binary search",
            "Reverse the list"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_intermediate_13",
        "question_text_full": "What data structure is primarily used to check if meeting rooms overlap?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Heaps & Scheduling",
        "options": [
            "Min-Heap",
            "Stack",
            "Queue",
            "ArrayList"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_14",
        "question_text_full": "Which data structure helps find top K frequent elements efficiently?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Heaps",
        "options": [
            "Max-Heap",
            "Stack",
            "Min-Heap",
            "Linked List"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_intermediate_15",
        "question_text_full": "How are group anagrams identified efficiently?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Hash Table & Strings",
        "options": [
            "Sorting each string and grouping by sorted key",
            "Using hash sets of characters",
            "Dynamic Programming",
            "Using tries"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_16",
        "question_text_full": "What is the time complexity for checking valid parentheses using a stack?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Stack",
        "options": [
            "O(n)",
            "O(n log n)",
            "O(n²)",
            "O(1)"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_17",
        "question_text_full": "What extra space technique is used to implement a Min Stack?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Stack",
        "options": [
            "Using two stacks",
            "Using one queue",
            "Using one linked list",
            "Using recursion"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_18",
        "question_text_full": "Reverse Polish Notation is evaluated using which data structure?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Stack",
        "options": [
            "Stack",
            "Queue",
            "HashMap",
            "Tree"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_19",
        "question_text_full": "What is the primary use of a Trie?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Trie",
        "options": [
            "Efficient retrieval of strings based on prefixes",
            "Sorting integers",
            "Graph traversal",
            "Memory management"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_20",
        "question_text_full": "Word Search in a grid is solved primarily using which technique?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Backtracking",
        "options": [
            "Backtracking",
            "Dynamic Programming",
            "Binary Search",
            "Trie"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_21",
        "question_text_full": "Counting islands in a 2D grid is performed using:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Graph Traversal",
        "options": [
            "Depth First Search or Breadth First Search",
            "Binary Search",
            "Hashing",
            "Sorting"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_22",
        "question_text_full": "Shortest path in a grid with obstacles is commonly found using:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Graph Traversal",
        "options": [
            "Breadth First Search",
            "Depth First Search",
            "Binary Search",
            "HashMap"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_23",
        "question_text_full": "Cloning a graph can be achieved by using:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Graph Traversal",
        "options": [
            "DFS or BFS with a hash map for visited nodes",
            "Sorting nodes",
            "Dynamic Programming",
            "Greedy approach"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_24",
        "question_text_full": "Number of connected components in an undirected graph can be found using:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Graph Traversal",
        "options": [
            "DFS or BFS",
            "Binary Search",
            "Trie",
            "Dynamic Programming"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_25",
        "question_text_full": "Topological sorting is only valid for which kind of graph?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Graph Algorithms",
        "options": [
            "Directed Acyclic Graph (DAG)",
            "Undirected Graph",
            "Cyclic Graph",
            "Complete Graph"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_26",
        "question_text_full": "Cycle detection in a directed graph uses which method?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Graph Algorithms",
        "options": [
            "DFS with recursion stack",
            "BFS with queue",
            "Sorting",
            "Binary Search"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_27",
        "question_text_full": "Course schedule problem determines if it is possible to:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Topological Sort",
        "options": [
            "Finish all courses without prerequisite cycles",
            "Detect disconnected components",
            "Find shortest path",
            "Clone courses graph"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_28",
        "question_text_full": "Disjoint Set Union (Union-Find) is primarily used for:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Disjoint Sets",
        "options": [
            "Efficiently merging and finding connected components",
            "Sorting data",
            "Searching strings",
            "Graph traversal"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_29",
        "question_text_full": "The celebrity problem finds:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Algorithms",
        "options": [
            "A person known by everyone but who knows no one",
            "The person with maximum friends",
            "The person with least friends",
            "The oldest person in the group"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_30",
        "question_text_full": "LRU Cache eviction policy removes:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures",
        "points": "2",
        "time": "2-00",
        "topic": "LRU Cache",
        "options": [
            "The least recently used item",
            "The most frequently used item",
            "The oldest item by insertion time",
            "The newest item"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_31",
        "question_text_full": "Serialization of a binary tree converts it into:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures",
        "points": "2",
        "time": "2-00",
        "topic": "Binary Tree",
        "options": [
            "A string or array representation",
            "A sorted linked list",
            "A hash map",
            "A graph"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_32",
        "question_text_full": "Binary tree level order traversal visits nodes:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures",
        "points": "2",
        "time": "2-00",
        "topic": "Binary Tree",
        "options": [
            "Level by level from left to right",
            "Inorder",
            "Postorder",
            "Preorder"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_33",
        "question_text_full": "Lowest Common Ancestor (LCA) of two nodes in a binary tree is:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Binary Tree",
        "options": [
            "The deepest node that is ancestor to both",
            "The root node always",
            "One of the nodes themselves",
            "The leaf node"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_34",
        "question_text_full": "Zigzag level order traversal alternates between:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Binary Tree",
        "options": [
            "Left to right and right to left at alternate levels",
            "Only left to right",
            "Only right to left",
            "Random order"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_35",
        "question_text_full": "Validation of a Binary Search Tree involves:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Binary Search Tree",
        "options": [
            "Checking all left subtree nodes are less and right subtree nodes are greater",
            "Checking tree height",
            "Counting nodes",
            "Searching for duplicates only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_36",
        "question_text_full": "Constructing binary tree from preorder and inorder traversals requires:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Binary Tree",
        "options": [
            "Knowing root from preorder and splitting inorder accordingly",
            "Only preorder traversal",
            "Only inorder traversal",
            "Postorder traversal"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_37",
        "question_text_full": "Serialization of an N-ary tree typically uses:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "N-ary Tree",
        "options": [
            "A custom format that records children count per node",
            "Binary serialization",
            "Hash maps only",
            "Sorting nodes"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_38",
        "question_text_full": "Which keyword helps implement a thread-safe singleton in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Singleton Pattern",
        "options": [
            "lock",
            "static readonly",
            "volatile",
            "const"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_39",
        "question_text_full": "Cancellation tokens are used with async/await to:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Async & Await",
        "options": [
            "Cancel ongoing asynchronous operations",
            "Speed up async calls",
            "Serialize tasks",
            "Queue tasks"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_40",
        "question_text_full": "PLINQ in C# helps to:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "LINQ",
        "points": "2",
        "time": "2-00",
        "topic": "PLINQ",
        "options": [
            "Run parallel queries on collections",
            "Serialize data",
            "Manage threads manually",
            "Synchronize access to variables"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_41",
        "question_text_full": "LINQ stands for:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "LINQ",
        "points": "2",
        "time": "2-00",
        "topic": "LINQ",
        "options": [
            "Language Integrated Query",
            "Linked Indexed Query",
            "Linear Indexed Queue",
            "Logical Integrated Queue"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_42",
        "question_text_full": "Which C# feature allows methods to be passed as parameters?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Delegates",
        "options": [
            "Delegates",
            "Events",
            "Lambdas",
            "Generics"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_43",
        "question_text_full": "Which keyword allows you to implement custom iteration in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Iterators",
        "options": [
            "yield return",
            "async",
            "await",
            "var"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_44",
        "question_text_full": "The IDisposable interface is used to:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": ".NET Framework",
        "points": "2",
        "time": "2-00",
        "topic": "IDisposable",
        "options": [
            "Provide a method to release unmanaged resources",
            "Serialize objects",
            "Handle exceptions",
            "Manage threads"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_45",
        "question_text_full": "Reflection in C# allows:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": ".NET Framework",
        "points": "2",
        "time": "2-00",
        "topic": "Reflection",
        "options": [
            "Inspecting types and members at runtime",
            "Compile-time optimizations",
            "Static typing",
            "Memory management"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_46",
        "question_text_full": "Expression trees are primarily used for:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": ".NET Framework",
        "points": "2",
        "time": "2-00",
        "topic": "Expression Trees",
        "options": [
            "Representing code as data for dynamic query building",
            "Managing memory",
            "File I/O",
            "Thread synchronization"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_47",
        "question_text_full": "Which pattern restricts a class to a single instance?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Design Patterns",
        "points": "2",
        "time": "2-00",
        "topic": "Singleton Pattern",
        "options": [
            "Singleton",
            "Factory",
            "Observer",
            "Strategy"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_48",
        "question_text_full": "Producer-consumer queue requires synchronization to:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Application",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Synchronization",
        "options": [
            "Avoid race conditions between producers and consumers",
            "Sort elements",
            "Increase speed only",
            "Reduce memory"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_49",
        "question_text_full": "In regex, lookahead is used to:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Regex",
        "points": "2",
        "time": "2-00",
        "topic": "Regex",
        "options": [
            "Match a pattern followed by another without including it in the match",
            "Match a pattern backwards",
            "Replace strings only",
            "Count characters"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_intermediate_50",
        "question_text_full": "Dynamic programming is commonly used to solve:",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Knowledge",
        "domain": "Data Structures and Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Dynamic Programming",
        "options": [
            "Coin change and edit distance problems",
            "Simple arithmetic",
            "Sorting arrays",
            "Tree traversals"
        ],
        "correct_answers": [
            0
        ]
    },
    
    {
        "question_id": "csharp_experienced_1",
        "question_text_full": "What is the time complexity of querying a Fenwick Tree (Binary Indexed Tree)?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced Data Structures",
        "points": "2",
        "time": "2-00",
        "topic": "Fenwick Tree",
        "options": [
            "O(n)",
            "O(1)",
            "O(log n)",
            "O(n log n)"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_2",
        "question_text_full": "In Persistent Segment Trees, what technique is used to maintain previous versions?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced Data Structures",
        "points": "2",
        "time": "2-00",
        "topic": "Segment Tree",
        "options": [
            "Copy entire tree",
            "Copy only updated nodes",
            "Use BFS for updates",
            "Rebuild from scratch"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_3",
        "question_text_full": "Which algorithm is commonly used to compute Maximum Flow in a network?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Graph Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Max Flow",
        "options": [
            "Kruskal’s Algorithm",
            "Dijkstra’s Algorithm",
            "Ford-Fulkerson Algorithm",
            "Prim’s Algorithm"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_4",
        "question_text_full": "What is the main use of Heavy Light Decomposition?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Tree Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Heavy Light Decomposition",
        "options": [
            "Cycle detection",
            "Tree flattening",
            "Range queries on paths in trees",
            "Finding root-to-leaf path"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_5",
        "question_text_full": "Which dynamic programming technique is commonly used for counting numbers with certain digits?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Application",
        "domain": "Dynamic Programming",
        "points": "2",
        "time": "2-00",
        "topic": "Digit DP",
        "options": [
            "Path DP",
            "Bitmask DP",
            "Digit DP",
            "Tree DP"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_6",
        "question_text_full": "What is the primary advantage of using Suffix Arrays over Suffix Trees?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "String Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Suffix Arrays",
        "options": [
            "Easier updates",
            "Lower time complexity",
            "Lower space usage",
            "Faster construction"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_7",
        "question_text_full": "Which algorithm is best for substring search using hashing?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "String Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Rabin-Karp",
        "options": [
            "KMP",
            "Rabin-Karp",
            "Z-Algorithm",
            "Aho-Corasick"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_8",
        "question_text_full": "In Trie Optimization, what is a key benefit of using a Compressed Trie?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Advanced Data Structures",
        "points": "2",
        "time": "2-00",
        "topic": "Trie",
        "options": [
            "Reduced read operations",
            "Decreased height and memory usage",
            "Faster DFS traversal",
            "Easy backtracking"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_9",
        "question_text_full": "In constraint satisfaction problems, which technique is used to reduce the search space?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Backtracking",
        "options": [
            "Brute force",
            "Greedy matching",
            "Forward checking",
            "Hashing"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_10",
        "question_text_full": "What is Bitmasking primarily used for in dynamic programming?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Application",
        "domain": "Dynamic Programming",
        "points": "2",
        "time": "2-00",
        "topic": "Bitmasking",
        "options": [
            "Range sum queries",
            "Counting paths",
            "Representing subsets",
            "Optimizing recursion depth"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_11",
        "question_text_full": "Which technique is used in ternary search?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Algorithms",
        "points": "2",
        "time": "2-00",
        "topic": "Ternary Search",
        "options": [
            "Divide in two halves",
            "Divide in three parts",
            "Binary heap",
            "Fenwick tree"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_12",
        "question_text_full": "What C# construct allows for asynchronous programming with `await`?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Async/Await",
        "options": [
            "Thread",
            "Task",
            "async/await",
            "Timer"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_13",
        "question_text_full": "In parallel programming, what is used to cancel a long-running task?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Task Cancellation",
        "options": [
            "Thread.Abort()",
            "CancellationToken",
            "Stopwatch",
            "EventHandler"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_14",
        "question_text_full": "What is a key feature of concurrent collections like `ConcurrentDictionary` in .NET?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Concurrent Collections",
        "options": [
            "Uses spinlocks",
            "Lock-free access",
            "Single-threaded access",
            "Slower than Dictionary"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_15",
        "question_text_full": "What tool is commonly used for memory profiling in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": ".NET Tools",
        "points": "2",
        "time": "2-00",
        "topic": "Performance Profiling",
        "options": [
            "NuGet",
            "ILSpy",
            "dotMemory",
            "Roslyn"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_16",
        "question_text_full": "In C#, unsafe code allows the use of:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Fundamentals",
        "points": "2",
        "time": "2-00",
        "topic": "Unsafe Code",
        "options": [
            "Dynamic typing",
            "Stack-only variables",
            "Pointers",
            "Reflection"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_17",
        "question_text_full": "What does a custom TaskScheduler allow in .NET?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Task Scheduling",
        "options": [
            "Multithreading",
            "Manual thread pooling",
            "Control over task execution order",
            "Delegates"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_18",
        "question_text_full": "Which C# feature is used for dynamic assembly generation at runtime?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": ".NET Internals",
        "points": "2",
        "time": "2-00",
        "topic": "Reflection.Emit",
        "options": [
            "Reflection.Emit",
            "LINQ",
            "Expression Trees",
            "Attributes"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_experienced_19",
        "question_text_full": "What do Expression Trees enable in LINQ?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "LINQ",
        "points": "2",
        "time": "2-00",
        "topic": "Expression Trees",
        "options": [
            "Faster compilation",
            "Runtime interpretation of code structure",
            "Static binding",
            "Code obfuscation"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_20",
        "question_text_full": "Writing a custom LINQ provider primarily requires:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "LINQ",
        "points": "2",
        "time": "2-00",
        "topic": "LINQ Provider",
        "options": [
            "Creating a delegate",
            "Implementing IQueryable and IQueryProvider",
            "Using async methods",
            "Extending IEnumerable"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_21",
        "question_text_full": "What is a major advantage of event-driven architectures?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Architecture",
        "points": "2",
        "time": "2-00",
        "topic": "Event-Driven Architecture",
        "options": [
            "Tight coupling",
            "Synchronous calls",
            "Scalability and decoupling",
            "Complex dependency injection"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_22",
        "question_text_full": "Which of the following is a binary communication protocol used in microservices?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Microservices",
        "points": "2",
        "time": "2-00",
        "topic": "Communication Protocols",
        "options": [
            "REST",
            "gRPC",
            "JSON",
            "WebSocket"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_23",
        "question_text_full": "Which is used to store frequently accessed data across distributed services?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Distributed Systems",
        "points": "2",
        "time": "2-00",
        "topic": "Caching",
        "options": [
            "Local cache",
            "File storage",
            "Distributed cache",
            "Cloud queue"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_24",
        "question_text_full": "What is a benefit of using MessagePack for serialization?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Serialization",
        "points": "2",
        "time": "2-00",
        "topic": "MessagePack",
        "options": [
            "Readability",
            "Human-friendly",
            "Compact and fast",
            "Language-specific"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_25",
        "question_text_full": "Which of the following is NOT typically involved in dependency injection?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Design Patterns",
        "points": "2",
        "time": "2-00",
        "topic": "Dependency Injection",
        "options": [
            "Constructor injection",
            "Singleton resolution",
            "Event bubbling",
            "Service registration"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_26",
        "question_text_full": "Aspect-Oriented Programming in C# often uses:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Software Engineering",
        "points": "2",
        "time": "2-00",
        "topic": "AOP",
        "options": [
            "Expression Trees",
            "Async methods",
            "Attributes and Interceptors",
            "Ref locals"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_27",
        "question_text_full": "Rx.NET is used to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Reactive Programming",
        "options": [
            "Schedule tasks",
            "Work with push-based sequences",
            "Encrypt data",
            "Read files asynchronously"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_28",
        "question_text_full": "In CQRS, what is the purpose of separating Command and Query models?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Architecture",
        "points": "2",
        "time": "2-00",
        "topic": "CQRS",
        "options": [
            "Code reuse",
            "Scalability and clarity",
            "Minimize class size",
            "Avoid exceptions"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_29",
        "question_text_full": "Event Sourcing primarily involves:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Architecture",
        "points": "2",
        "time": "2-00",
        "topic": "Event Sourcing",
        "options": [
            "Recording the latest state",
            "Logging exceptions",
            "Storing all changes as a sequence of events",
            "Using database triggers"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_30",
        "question_text_full": "What makes a data structure thread-safe?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Thread Safety",
        "options": [
            "Only one thread accesses it",
            "It throws an error on race conditions",
            "It guarantees consistency under concurrent access",
            "It is declared static"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_31",
        "question_text_full": "A lock-free algorithm guarantees:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "Lock-Free Algorithms",
        "options": [
            "No race condition",
            "One thread at a time",
            "At least one thread makes progress",
            "No memory usage"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_32",
        "question_text_full": "Which class is essential for raw socket communication in .NET?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Networking",
        "points": "2",
        "time": "2-00",
        "topic": "Sockets",
        "options": [
            "TcpClient",
            "Socket",
            "StreamWriter",
            "HttpClient"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_33",
        "question_text_full": "The Task Parallel Library (TPL) is used to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Concurrency",
        "points": "2",
        "time": "2-00",
        "topic": "TPL",
        "options": [
            "Manage I/O",
            "Encrypt data",
            "Schedule and run tasks concurrently",
            "Create services"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_34",
        "question_text_full": "Which tool is best for debugging thread deadlocks in C#?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Development Tools",
        "points": "2",
        "time": "2-00",
        "topic": "Debugging",
        "options": [
            "Visual Studio Diagnostic Tools",
            "NuGet Explorer",
            "ILDASM",
            "CodeLens"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_experienced_35",
        "question_text_full": "Custom memory allocators are typically used to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Performance",
        "points": "2",
        "time": "2-00",
        "topic": "Memory Management",
        "options": [
            "Avoid GC pressure",
            "Use XML data",
            "Enable reflection",
            "Handle SQL queries"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_experienced_36",
        "question_text_full": "A new feature introduced in C# 11 is:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "C# Features",
        "points": "2",
        "time": "2-00",
        "topic": "C# 11",
        "options": [
            "var keyword",
            "Interpolated string handlers",
            "Lambda expressions",
            "Anonymous methods"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_37",
        "question_text_full": "Roslyn allows developers to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": ".NET Internals",
        "points": "2",
        "time": "2-00",
        "topic": "Roslyn",
        "options": [
            "Generate SQL queries",
            "Write runtime serializers",
            "Analyze and manipulate C# code at compile time",
            "Optimize heap allocation"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_38",
        "question_text_full": "A domain-specific language (DSL) is:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Software Engineering",
        "points": "2",
        "time": "2-00",
        "topic": "DSL",
        "options": [
            "A low-level system language",
            "A general-purpose language",
            "A mini-language tailored for a specific domain",
            "A graphics rendering engine"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_39",
        "question_text_full": "P/Invoke is used in .NET to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": ".NET Internals",
        "points": "2",
        "time": "2-00",
        "topic": "Interoperability",
        "options": [
            "Compile C code",
            "Interact with unmanaged DLLs",
            "Use JSON APIs",
            "Generate tasks"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_40",
        "question_text_full": "High-performance logging frameworks often avoid:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Application",
        "domain": "Performance",
        "points": "2",
        "time": "2-00",
        "topic": "Logging",
        "options": [
            "Timestamps",
            "File logging",
            "Locking",
            "Formatting"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_41",
        "question_text_full": "Fault-tolerant distributed systems aim to:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Distributed Systems",
        "points": "2",
        "time": "2-00",
        "topic": "Fault Tolerance",
        "options": [
            "Maximize performance",
            "Avoid network communication",
            "Continue operating despite failures",
            "Use a single database"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_42",
        "question_text_full": "A common pattern in real-time data processing pipelines is:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Architecture",
        "points": "2",
        "time": "2-00",
        "topic": "Data Pipelines",
        "options": [
            "ETL (Extract, Transform, Load)",
            "Lazy loading",
            "Singleton services",
            "MVC"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "csharp_experienced_43",
        "question_text_full": "AES is an example of:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Security",
        "points": "2",
        "time": "2-00",
        "topic": "Cryptography",
        "options": [
            "Hash function",
            "Public-key encryption",
            "Symmetric encryption",
            "Asymmetric encryption"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_44",
        "question_text_full": "Which is a best practice for writing secure .NET code?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Software Engineering",
        "points": "2",
        "time": "2-00",
        "topic": "Security",
        "options": [
            "Use weak references",
            "Avoid try-catch blocks",
            "Validate all inputs",
            "Use hardcoded secrets"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_45",
        "question_text_full": "Large Object Heap (LOH) optimizations include:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Application",
        "domain": "Performance",
        "points": "2",
        "time": "2-00",
        "topic": "Memory Management",
        "options": [
            "Using stack allocation",
            "Forcing GC.Collect",
            "Reusing large buffers",
            "Allocating in Gen 0"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_46",
        "question_text_full": "The MVVM pattern separates:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Design Patterns",
        "points": "2",
        "time": "2-00",
        "topic": "MVVM",
        "options": [
            "Model and middleware",
            "Model, View, and ViewModel",
            "Module and handler",
            "UI from database"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_47",
        "question_text_full": "What is a limitation of WCF compared to gRPC?",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Microservices",
        "points": "2",
        "time": "2-00",
        "topic": "WCF vs gRPC",
        "options": [
            "No async support",
            "Verbose XML serialization",
            "No TLS encryption",
            "No method calls"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_48",
        "question_text_full": "Span<T> is mainly used for:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Performance",
        "points": "2",
        "time": "2-00",
        "topic": "Span<T>",
        "options": [
            "Reference counting",
            "Thread safety",
            "Low-overhead memory slicing",
            "File operations"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "csharp_experienced_49",
        "question_text_full": "C# Source Generators allow:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": ".NET Internals",
        "points": "2",
        "time": "2-00",
        "topic": "Source Generators",
        "options": [
            "Runtime code analysis",
            "Compile-time code generation",
            "Manual threading",
            "SQL script parsing"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "csharp_experienced_50",
        "question_text_full": "Game engines in C# benefit from:",
        "question_type": "Multiple Choice",
        "difficulty": "Advanced",
        "depth_of_knowledge": "Knowledge",
        "domain": "Performance",
        "points": "2",
        "time": "2-00",
        "topic": "Game Development",
        "options": [
            "Manual garbage collection",
            "Dynamic typing",
            "High memory allocation rates",
            "Structs and low-level memory control"
        ],
        "correct_answers": [
            3
        ]
    }

]


class Command(BaseCommand):
    help = 'Import CSharp Questions'

    def handle(self, *args, **kwargs):
        for q in QUESTIONS:
            CSharpQuestion.objects.update_or_create(
                question_id=q["question_id"],
                defaults=q
            )
        self.stdout.write(self.style.SUCCESS('CSharp questions imported!'))