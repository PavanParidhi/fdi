import json
from django.core.management.base import BaseCommand
from employer_app.models import JavaQuestion
QUESTIONS =[
  
  {
    "question_id": "java_fresher_01",
    "question_text_full": "Which of the following leads to portability and security in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "JVM",
    "options": [
      "Dynamic binding between objects",
      "Bytecode is executed by JVM",
      "Use of exception handling",
      "The applet makes the Java code secure and portable"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_02",
    "question_text_full": "What is the correct order of execution in a Java class with static block, instance block, constructor, and method?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Class Initialization",
    "options": [
      "Constructor, static block, method, and instance block",
      "Method, constructor, static block, and instance block",
      "Static block, instance block, constructor, and method",
      "Instance block, method, static block, and constructor"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_fresher_03",
    "question_text_full": "Which keyword is used to define a class in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Syntax",
    "options": [
      "object",
      "class",
      "define",
      "struct"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_04",
    "question_text_full": "Which of these is a valid loop structure in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Control Flow",
    "options": [
      "try",
      "switch",
      "for",
      "if"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_fresher_05",
    "question_text_full": "Which tool is used to find and fix bugs in Java programs?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "JDK Tools",
    "options": [
      "JRE",
      "JVM",
      "JDK",
      "JDB"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_fresher_06",
    "question_text_full": "Which of the following is a valid declaration of a `char` in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Data Types",
    "options": [
      "char ch = '\\utea';",
      "char cc = '\\itea';",
      "char ca = 'tea';",
      "char cr = \\u0223;"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_07",
    "question_text_full": "What is the return type of the `hashCode()` method in the Object class?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Object Class",
    "options": [
      "Object",
      "void",
      "long",
      "int"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_fresher_08",
    "question_text_full": "Which of the following is a valid long literal?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Literals",
    "options": [
      "0xnf029L",
      "ABH8097",
      "904423",
      "L990023"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_fresher_09",
    "question_text_full": "What does the expression `float a = 35 / 0;` return?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Floating Point Arithmetic",
    "options": [
      "Not a Number",
      "Infinity",
      "0",
      "Run-time exception"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_10",
    "question_text_full": "If x = 3, y = 5, z = 10, what is the result of `++z + y - y + z + x++`?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Operators",
    "options": [
      "23",
      "25",
      "20",
      "24"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_11",
    "question_text_full": "What is the output of a loop printing \"***\" for odd and \"+++++\" for even up to count 15?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Control Flow",
    "options": [
      "15 times ***",
      "8 times *** and 7 times +++++",
      "Both will print only once",
      "15 times +++++"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_12",
    "question_text_full": "Which tool generates HTML documentation from doc comments in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "JDK Tools",
    "options": [
      "javap",
      "javah",
      "Javadoc",
      "javaw"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_fresher_13",
    "question_text_full": "How do you create a List of 3 items with multiple selection enabled in Java AWT?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "AWT",
    "options": [
      "new List(3, true)",
      "new List(false, 3)",
      "new List(true, 3)",
      "new List(3, false)"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_14",
    "question_text_full": "Which for loop declaration is invalid?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Loops",
    "options": [
      "for (int i = 20; i >= 2; --i)",
      "for (int i = 99; i >= 0; i / 9)",
      "for (int i = 2; i <= 20; i = 2 * i)",
      "for (int i = 7; i <= 77; i += 7)"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_15",
    "question_text_full": "Which method gets the class name as a String from a class object?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Reflection",
    "options": [
      "toString()",
      "getClass()",
      "intern()",
      "getName()"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_fresher_16",
    "question_text_full": "What is it called when a local variable has the same name as an instance variable?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Scope",
    "options": [
      "Variable Shadowing",
      "Abstraction",
      "Serialization",
      "Multi-threading"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_17",
    "question_text_full": "What is true about an anonymous inner class?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Inner Classes",
    "options": [
      "It has a fixed class name",
      "Objects can't be created",
      "It has only methods",
      "It has no class name"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_fresher_18",
    "question_text_full": "In which package is the Random class available?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Packages",
    "options": [
      "java.io",
      "java.util",
      "java.awt",
      "java.lang"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_19",
    "question_text_full": "What is a nameless object in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Objects",
    "options": [
      "An object created without a name but with a reference",
      "An object created using new keyword",
      "An object with no reference",
      "An object of a superclass created in a subclass"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_fresher_20",
    "question_text_full": "What is an interface with no fields or methods called?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Interfaces",
    "options": [
      "Runnable Interface",
      "Marker Interface",
      "Abstract Interface",
      "CharSequence Interface"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_21",
    "question_text_full": "Which is a direct subclass of Panel in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "AWT",
    "options": [
      "Frame",
      "Applet",
      "Window",
      "Dialog"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_22",
    "question_text_full": "Which is false about the final keyword in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Final Keyword",
    "options": [
      "A final class cannot be extended",
      "A final method can be inherited",
      "A final class cannot extend other classes",
      "A final method cannot be overridden"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_fresher_23",
    "question_text_full": "What are direct subclasses of Throwable class?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Exception Hierarchy",
    "options": [
      "Error and Exception",
      "RuntimeException and Error",
      "IOException and VirtualMachineError",
      "Exception and VirtualMachineError"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_24",
    "question_text_full": "What is a chained exception in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Exceptions",
    "options": [
      "An exception caused by other exceptions",
      "An exception discarded during debugging",
      "Exceptions caused by VirtualMachineError",
      "None of the above"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_25",
    "question_text_full": "Where is a String stored when created using `new` operator?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "String Pool",
    "options": [
      "Stack",
      "Heap memory",
      "String memory",
      "Random storage space"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_26",
    "question_text_full": "What does the `intern()` method do?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "String Interning",
    "options": [
      "Creates a new string in the database",
      "Returns the existing string from memory",
      "Modifies an existing string",
      "None of the above"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_27",
    "question_text_full": "Which of the following is a marker interface?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Marker Interfaces",
    "options": [
      "Readable",
      "Runnable",
      "Remote",
      "Result"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_fresher_28",
    "question_text_full": "Which is a reserved keyword in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Keywords",
    "options": [
      "strictfp",
      "object",
      "system",
      "main"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_29",
    "question_text_full": "Which keyword is used to access package features in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Packages",
    "options": [
      "extends",
      "import",
      "export",
      "package"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_30",
    "question_text_full": "What does JAR stand for in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "JAR",
    "options": [
      "Java Archive Runner",
      "Java Application Runner",
      "Java Application Resource",
      "None of the above"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_fresher_31",
    "question_text_full": "What will the program output after modifying a `StringBuffer` object?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "StringBuffer",
    "options": [
      "Cimpletd",
      "Coipletd",
      "Iomplede",
      "Complete"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_32",
    "question_text_full": "Which statement about `rt.jar` is false?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "JRE",
    "options": [
      "It is an optional jar file",
      "It contains all compiled class files",
      "The JVM knows all classes in rt.jar",
      "rt.jar stands for runtime jar"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_33",
    "question_text_full": "What does `\\w` represent in Java regex?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Regex",
    "options": [
      "Whitespace character",
      "Word character",
      "Non-whitespace character",
      "Non-word character"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_34",
    "question_text_full": "Which methods are in the Object class?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Multithreading",
    "options": [
      "notify(), notifyAll(), wait()",
      "interrupt(), wait(), notifyAll()",
      "synchronized(), notify(), wait()",
      "sleep(), wait(), notify()"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_35",
    "question_text_full": "When is method overloading determined in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Polymorphism",
    "options": [
      "Compile time",
      "Run time",
      "Execution time",
      "Coding time"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_36",
    "question_text_full": "Which statements are true about Java packages?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Packages",
    "options": [
      "Packages prevent name clashes",
      "Packages require identical class names",
      "Every class belongs to a package",
      "All classes in a file must share the same package"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_fresher_37",
    "question_text_full": "Which is true about `transient` keyword in serialization?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Serialization",
    "options": [
      "It prevents field from being serialized by default",
      "Field is forced to null before serialization",
      "It is invisible to reflection APIs",
      "It can't be serialized manually"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_38",
    "question_text_full": "Which is a valid way to create a thread in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "Extending Thread class",
      "Using the ExecutorService",
      "Directly calling run()",
      "Instantiating Runnable class"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_39",
    "question_text_full": "Which is true about interfaces in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Interfaces",
    "options": [
      "Interfaces can be instantiated directly",
      "Interface can contain default methods (Java 8+)",
      "Interfaces support only abstract methods",
      "Interface cannot be extended"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_40",
    "question_text_full": "Which is a valid way to handle multiple exceptions?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Exception Handling",
    "options": [
      "Using | operator in catch block",
      "Using a general catch block before specific ones",
      "Using separate catch blocks",
      "Nesting try-catch blocks"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_41",
    "question_text_full": "Which is not an OOP concept in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "OOP Concepts",
    "options": [
      "Encapsulation",
      "Inheritance",
      "Compilation",
      "Polymorphism"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_fresher_42",
    "question_text_full": "Which are valid Java access modifiers?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Access Modifiers",
    "options": [
      "public",
      "protect",
      "internal",
      "private"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_43",
    "question_text_full": "Which statement about Strings in Java is true?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "String Class",
    "options": [
      "String objects are immutable",
      "String is a primitive type",
      "String can’t be concatenated",
      "Two same-value Strings have same reference"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_44",
    "question_text_full": "Which class is part of Java Collections Framework?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Collections Framework",
    "options": [
      "Hashtable",
      "ArrayList",
      "BufferedReader",
      "HashMap"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_45",
    "question_text_full": "Which exception is unchecked in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Exceptions",
    "options": [
      "IOException",
      "ArithmeticException",
      "ArrayIndexOutOfBoundsException",
      "NullPointerException"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_fresher_46",
    "question_text_full": "Which is a valid functional interface in Java 8+?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Functional Interfaces",
    "options": [
      "Cloneable",
      "Callable",
      "Runnable",
      "Comparator"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_fresher_47",
    "question_text_full": "Which causes compile-time error?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Errors and Exceptions",
    "options": [
      "Comparing Strings with `==`",
      "Overriding with weaker access modifier",
      "Declaring two same-signature methods with different return types",
      "Calling non-static method from static context"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_fresher_48",
    "question_text_full": "Which is a valid primitive type in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Data Types",
    "options": [
      "double",
      "String",
      "boolean",
      "char"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_fresher_49",
    "question_text_full": "Which `for` loop syntax is valid in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Loops",
    "options": [
      "for(;;) { }",
      "for(int i = 0; i < 10; i++) { }",
      "for(int x : array) { }",
      "for(i=0);"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_fresher_50",
    "question_text_full": "Which of the following statements about final keyword in Java is true?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Final Keyword",
    "options": [
      "A final method cannot be overridden",
      "A final variable can be reassigned after initialization",
      "A final class can be subclassed",
      "final can only be used with variables"
    ],
    "correct_answers": [0]
  },


  {
    "question_id": "java_intermediate_01",
    "question_text_full": "Which data type in Java is used to store a 64-bit integer value?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Data Types",
    "options": [
      "float",
      "long",
      "short",
      "double"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_intermediate_02",
    "question_text_full": "What is the output of a switch statement if no case matches and no default case is provided?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Control Flow",
    "options": [
      "Throws a compile-time error",
      "Skips the switch block",
      "Executes default case",
      "Executes last case"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_intermediate_03",
    "question_text_full": "Which loop guarantees execution at least once?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Loops",
    "options": [
      "while",
      "do-while",
      "for",
      "foreach"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_intermediate_04",
    "question_text_full": "What happens if you try to access an index outside the bounds of an array in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Arrays",
    "options": [
      "NullPointerException",
      "ClassCastException",
      "ArrayIndexOutOfBoundsException",
      "ArithmeticException"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_intermediate_05",
    "question_text_full": "Which String method is used to compare two strings for equality ignoring case?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "String Class",
    "options": [
      "equalsIgnoreCase()",
      "compareTo()",
      "contains()",
      "equals()"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_06",
    "question_text_full": "Which block in Java exception handling always executes, whether an exception is thrown or not?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Exception Handling",
    "options": [
      "finally",
      "catch",
      "throw",
      "try"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_07",
    "question_text_full": "Which principle allows a subclass to provide a specific implementation of a method declared in a superclass?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "OOP Concepts",
    "options": [
      "Polymorphism",
      "Encapsulation",
      "Abstraction",
      "Inheritance"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_08",
    "question_text_full": "Which keyword is used to declare an interface in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Interfaces",
    "options": [
      "abstract",
      "implements",
      "interface",
      "class"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_intermediate_09",
    "question_text_full": "What type of inner class has no name and is declared and instantiated all at once?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Inner Classes",
    "options": [
      "Named inner class",
      "Local inner class",
      "Anonymous inner class",
      "Static inner class"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_intermediate_10",
    "question_text_full": "Which Java collection class implements the Map interface?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Collections Framework",
    "options": [
      "HashMap",
      "LinkedList",
      "ArrayList",
      "HashSet"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_11",
    "question_text_full": "What is the benefit of using generics in Java collections?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Generics",
    "options": [
      "Enables type safety at compile time",
      "Allows dynamic typing",
      "Supports primitive types only",
      "Improves runtime performance"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_12",
    "question_text_full": "Which Java 8 feature allows processing collections in a functional style?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Java 8",
    "options": [
      "Enumeration",
      "Streams",
      "Iterator",
      "Arrays"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_intermediate_13",
    "question_text_full": "Which of the following is a functional interface in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Functional Interfaces",
    "options": [
      "Comparator",
      "Cloneable",
      "Runnable",
      "Serializable"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_intermediate_14",
    "question_text_full": "Which class is primarily used for reading files in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "File I/O",
    "options": [
      "BufferedReader",
      "FileInputStream",
      "FileReader",
      "Scanner"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_intermediate_15",
    "question_text_full": "Which keyword ensures that only one thread at a time can execute a method?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "static",
      "transient",
      "volatile",
      "synchronized"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_intermediate_16",
    "question_text_full": "Which method must be implemented when creating a thread by implementing Runnable?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "run()",
      "sleep()",
      "start()",
      "wait()"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_17",
    "question_text_full": "Which part of Java automatically frees memory by removing unused objects?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Memory Management",
    "options": [
      "Heap",
      "Garbage collector",
      "Stack",
      "JVM"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_intermediate_18",
    "question_text_full": "What is the purpose of annotations in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Annotations",
    "options": [
      "Provide metadata about code",
      "Control program flow",
      "Increase program speed",
      "Manage exceptions"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_19",
    "question_text_full": "Which keyword is used to define an enum type?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Enums",
    "options": [
      "final",
      "enum",
      "interface",
      "class"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_intermediate_20",
    "question_text_full": "Which Java package introduced the new Date-Time API in Java 8?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Date-Time API",
    "options": [
      "java.sql",
      "java.text",
      "java.util",
      "java.time"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_intermediate_21",
    "question_text_full": "Which interface requires implementing the compareTo method?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Collections Framework",
    "options": [
      "Iterable",
      "Comparable",
      "Comparator",
      "Serializable"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_intermediate_22",
    "question_text_full": "What does the transient keyword do?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Serialization",
    "options": [
      "Prevents field serialization",
      "Makes a method final",
      "Marks a field as volatile",
      "Marks a field as thread-safe"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_23",
    "question_text_full": "When are static initialization blocks executed?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Class Initialization",
    "options": [
      "When an instance is created",
      "When the class is loaded",
      "When a method is called",
      "Before constructors"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_intermediate_24",
    "question_text_full": "What is the String pool used for?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "String Pool",
    "options": [
      "Store interned String literals",
      "Manage string memory manually",
      "Store concatenated strings",
      "Store all String objects"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_25",
    "question_text_full": "What is autoboxing in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Autoboxing",
    "options": [
      "Converting primitive to wrapper objects automatically",
      "Wrapping exceptions automatically",
      "Using boxing for serialization",
      "Manually casting objects"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_26",
    "question_text_full": "What does the bitwise AND operator (&) do?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Bitwise Operators",
    "options": [
      "Sets bits to 1 only if both operands have bit 1",
      "Sets bits to 1 if either operand has bit 1",
      "Inverts bits",
      "Shifts bits to the left"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_27",
    "question_text_full": "In Java regex, what does \\d represent?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Regex",
    "options": [
      "Any digit",
      "Word boundary",
      "Non-digit character",
      "Any whitespace"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_28",
    "question_text_full": "Which API is used for Java database connectivity?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Database Connectivity",
    "options": [
      "JNDI",
      "JDBC",
      "JPA",
      "Hibernate"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_intermediate_29",
    "question_text_full": "Which design pattern ensures a class has only one instance?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Design Patterns",
    "options": [
      "Singleton",
      "Builder",
      "Factory",
      "Prototype"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_30",
    "question_text_full": "Which Java class is used to create client sockets?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Networking",
    "options": [
      "Socket",
      "DatagramSocket",
      "ServerSocket",
      "URL"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_31",
    "question_text_full": "How do you define a custom exception?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Custom Exceptions",
    "options": [
      "Extend Exception",
      "Extend Throwable",
      "Extend RuntimeException",
      "Implement Runnable"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_32",
    "question_text_full": "Which Java 8 feature allows representing optional values?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Java 8",
    "options": [
      "Stream",
      "CompletableFuture",
      "Optional",
      "Future"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_intermediate_33",
    "question_text_full": "What is method overloading?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Polymorphism",
    "options": [
      "Defining multiple methods with the same name but different parameters",
      "Overriding a method in subclass",
      "Defining methods with the same signature in parent and child class",
      "Calling a method multiple times"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_34",
    "question_text_full": "What can Java Reflection API do?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Reflection",
    "options": [
      "Inspect classes, methods, and fields at runtime",
      "Modify source code at runtime",
      "Compile Java code dynamically",
      "Generate Java bytecode"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_35",
    "question_text_full": "Which access modifier restricts access to the same package only?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Access Modifiers",
    "options": [
      "default (no modifier)",
      "protected",
      "public",
      "private"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_36",
    "question_text_full": "Which Java utility allows managing threads efficiently?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "ExecutorService",
      "ThreadPoolExecutor",
      "ForkJoinPool",
      "All of the above"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_intermediate_37",
    "question_text_full": "What is the main purpose of Java modules?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Modularity",
    "options": [
      "Organize code and dependencies",
      "Provide GUI framework",
      "Manage memory",
      "Handle exceptions"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_38",
    "question_text_full": "Which library provides GUI support in JavaFX?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "GUI",
    "options": [
      "javafx.scene",
      "java.awt",
      "javax.swing",
      "java.awt.event"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_39",
    "question_text_full": "What does the assert statement do?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Debugging",
    "options": [
      "Performs debugging checks during execution",
      "Generates exceptions",
      "Handles errors gracefully",
      "Stops program execution"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_40",
    "question_text_full": "What causes a memory leak in Java?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Memory Management",
    "options": [
      "Unused object references retained",
      "Excessive use of final variables",
      "Too many static variables",
      "Using too many threads"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_41",
    "question_text_full": "What is the role of the Garbage Collector?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Memory Management",
    "options": [
      "Frees memory by removing unreachable objects",
      "Manages thread synchronization",
      "Compiles Java bytecode",
      "Handles exceptions"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_42",
    "question_text_full": "JNI allows Java to interact with:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "JNI",
    "options": [
      "Native code written in other languages",
      "Java bytecode directly",
      "Network services",
      "Databases"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_43",
    "question_text_full": "Which package statement is correct?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Packages",
    "options": [
      "package com.example.project;",
      "import java.util.*;",
      "class com.example;",
      "module com.example.project;"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_44",
    "question_text_full": "What is a static member?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Static Members",
    "options": [
      "A method or variable associated with a class, not instances",
      "An instance variable",
      "A method that can be overridden",
      "A variable that changes per object"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_45",
    "question_text_full": "Which Java collection class provides sorting functionality?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Collections",
    "options": [
      "TreeSet",
      "LinkedList",
      "HashMap",
      "PriorityQueue"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_46",
    "question_text_full": "What does ? extends Number mean in generics?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Generics",
    "options": [
      "Accepts Number or its subclasses",
      "Accepts Number or its superclasses",
      "Accepts only Number",
      "Accepts any object"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_47",
    "question_text_full": "Which method reference syntax is valid in Java 8?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Java 8",
    "options": [
      "All of the above",
      "ClassName::staticMethod",
      "ClassName::instanceMethod",
      "object::nonStaticMethod"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_48",
    "question_text_full": "What does Optional help to avoid?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Java 8",
    "options": [
      "NullPointerException",
      "OutOfMemoryError",
      "Checked exceptions",
      "Infinite loops"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_49",
    "question_text_full": "What is the purpose of Java Cryptography Architecture (JCA)?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Security",
    "options": [
      "Secure data encryption and decryption",
      "GUI development",
      "Network communication",
      "File operations"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_intermediate_50",
    "question_text_full": "Which practice improves Java program performance?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Performance Tuning",
    "options": [
      "Using StringBuffer for string concatenation in loops",
      "Avoiding final variables",
      "Disabling garbage collection",
      "Excessive object creation"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_advanced_01",
    "question_text_full": "What data structure is commonly used to check if a binary tree is height-balanced?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Data Structures",
    "options": [
      "HashMap",
      "Tree",
      "AVL Tree",
      "Segment Tree"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_02",
    "question_text_full": "Which data structure allows efficient range queries and updates on an array?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Data Structures",
    "options": [
      "Stack",
      "Trie",
      "Segment Tree",
      "Linked List"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_03",
    "question_text_full": "Which tree structure is ideal for fast prefix searches on strings?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Data Structures",
    "options": [
      "Binary Search Tree",
      "Heap",
      "Trie",
      "AVL Tree"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_04",
    "question_text_full": "What algorithm is commonly used to find the shortest path in a weighted graph?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Algorithms",
    "options": [
      "Breadth First Search",
      "Kruskal’s Algorithm",
      "Dijkstra's Algorithm",
      "Depth First Search"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_05",
    "question_text_full": "Which algorithm is used to order vertices of a Directed Acyclic Graph (DAG) linearly?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Algorithms",
    "options": [
      "Floyd-Warshall",
      "Topological Sort",
      "Dijkstra's Algorithm",
      "Prim's Algorithm"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_06",
    "question_text_full": "What data structure helps efficiently manage disjoint sets and supports union and find operations?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Data Structures",
    "options": [
      "Priority Queue",
      "Linked List",
      "HashSet",
      "Disjoint Set Union (Union-Find)"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_advanced_07",
    "question_text_full": "Which technique solves problems by breaking them down into overlapping subproblems?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Algorithms",
    "options": [
      "Divide and Conquer",
      "Backtracking",
      "Dynamic Programming",
      "Greedy Algorithms"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_08",
    "question_text_full": "Which technique helps find subarrays or substrings that satisfy a condition using two pointers?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Algorithms",
    "options": [
      "Recursion",
      "Sliding Window",
      "Binary Search",
      "Backtracking"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_09",
    "question_text_full": "Which approach systematically searches for solutions by trying partial candidates?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Algorithms",
    "options": [
      "Divide and Conquer",
      "Greedy Algorithms",
      "Dynamic Programming",
      "Backtracking"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_advanced_10",
    "question_text_full": "What algorithmic paradigm makes the locally optimal choice at each step?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Algorithms",
    "options": [
      "Backtracking",
      "Dynamic Programming",
      "Greedy Algorithms",
      "Brute Force"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_11",
    "question_text_full": "Which pattern ensures a class has only one instance accessible globally?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Design Patterns",
    "options": [
      "Singleton Pattern",
      "Prototype Pattern",
      "Factory Pattern",
      "Builder Pattern"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_advanced_12",
    "question_text_full": "What Java feature allows safe access to shared variables between threads?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "Garbage Collection",
      "Atomic Variables",
      "Thread Synchronization",
      "ClassLoaders"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_13",
    "question_text_full": "Which Java utility manages thread execution pools?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "Timer",
      "ExecutorService",
      "ThreadGroup",
      "ThreadFactory"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_14",
    "question_text_full": "What provides atomic read-modify-write operations on variables?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "Volatile Keyword",
      "Semaphore",
      "Atomic Variables",
      "Locks"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_15",
    "question_text_full": "What situation occurs when two or more threads wait indefinitely for resources?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "Thread Leak",
      "Deadlock",
      "Starvation",
      "Race Condition"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_16",
    "question_text_full": "What kind of data structures allow concurrent access without external synchronization?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "Immutable Objects",
      "Concurrent Data Structures",
      "Linked Lists",
      "Blocking Queues"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_17",
    "question_text_full": "Which Java class helps compose asynchronous tasks and manage their completion?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "CompletableFuture",
      "TimerTask",
      "Thread",
      "FutureTask"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "java_advanced_18",
    "question_text_full": "Which concurrency problem involves producers creating and consumers consuming data?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "Thread Starvation",
      "Dining Philosophers",
      "Producer-Consumer Problem",
      "Readers-Writers Problem"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_19",
    "question_text_full": "What do you call a thread pool designed by the user with customized behavior?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "ForkJoinPool",
      "ScheduledExecutorService",
      "Custom Thread Pool",
      "ExecutorService"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_20",
    "question_text_full": "What synchronization aids can be used to control thread execution order?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "Executors",
      "CountDownLatch and Semaphores",
      "ThreadLocal Variables",
      "Atomic Variables"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_21",
    "question_text_full": "Which design pattern separates object creation from usage?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Design Patterns",
    "options": [
      "Decorator Pattern",
      "Singleton Pattern",
      "Factory Pattern",
      "Observer Pattern"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_22",
    "question_text_full": "Which design principle promotes loosely coupled code?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Design Principles",
    "options": [
      "Factory Pattern",
      "Dependency Injection",
      "Singleton Pattern",
      "Static Methods"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_23",
    "question_text_full": "What set of principles helps create maintainable, scalable OOP code?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Design Principles",
    "options": [
      "DRY Principles",
      "YAGNI Principles",
      "KISS Principles",
      "SOLID Principles"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_advanced_24",
    "question_text_full": "What architectural style designs loosely coupled distributed services?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Architecture",
    "options": [
      "Monolithic Architecture",
      "Client-Server Architecture",
      "Peer-to-Peer",
      "Microservices Design"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_advanced_25",
    "question_text_full": "Which design paradigm focuses on stateless, resource-oriented services?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Architecture",
    "options": [
      "GraphQL",
      "SOAP API",
      "REST API",
      "RPC"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_26",
    "question_text_full": "What architecture uses events to trigger service communication?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Architecture",
    "options": [
      "Microkernel Architecture",
      "Client-Server Architecture",
      "Event-driven Architecture",
      "Layered Architecture"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_27",
    "question_text_full": "What technique is used to improve response time by storing frequently accessed data?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Performance Tuning",
    "options": [
      "Replication",
      "Load Balancing",
      "Data Sharding",
      "Caching Strategies"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_advanced_28",
    "question_text_full": "What approach is necessary for handling increasing load in Java applications?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Scalability",
    "options": [
      "Polling",
      "Scalable Java Applications",
      "Vertical Scaling",
      "Single Threading"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_29",
    "question_text_full": "Which Java version introduced functional programming concepts like streams and lambdas?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Java 8 Features",
    "options": [
      "Java 6",
      "Java 9",
      "Java 8",
      "Java 7"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_30",
    "question_text_full": "What Java API allows runtime inspection and modification of classes?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Reflection",
    "options": [
      "Collections API",
      "Reflection API",
      "JDBC API",
      "Stream API"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_31",
    "question_text_full": "Which Java feature enables type safety with parameterized classes?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Generics",
    "options": [
      "Lambda Expressions",
      "Annotations",
      "Generics",
      "Reflection"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_32",
    "question_text_full": "What Java feature allows passing behavior as an argument?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Lambda Expressions",
    "options": [
      "Threads",
      "Lambda Expressions",
      "Reflection",
      "Generics"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_33",
    "question_text_full": "Which API allows functional-style operations on streams of elements?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Stream API",
    "options": [
      "JDBC API",
      "Reflection API",
      "Stream API",
      "Collections API"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_34",
    "question_text_full": "What provides metadata information about Java code elements?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Annotations",
    "options": [
      "Threads",
      "Annotations",
      "Generics",
      "Interfaces"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_35",
    "question_text_full": "Which interfaces enable Java object serialization?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Serialization",
    "options": [
      "Cloneable and Iterable",
      "Serializable and Externalizable",
      "Comparable and Comparator",
      "Runnable and Callable"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_36",
    "question_text_full": "What Java feature controls class loading and modularization?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Modularity",
    "options": [
      "Reflection API",
      "JVM Tuning",
      "Garbage Collection",
      "ClassLoaders and Module System"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_advanced_37",
    "question_text_full": "What technique allows modification of Java bytecode at runtime?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Bytecode Manipulation",
    "options": [
      "Serialization",
      "JNI",
      "Bytecode Manipulation",
      "Reflection API"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_38",
    "question_text_full": "What technology allows Java to call native code written in C or C++?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "JNI",
    "options": [
      "JMX",
      "JNDI",
      "JNI (Java Native Interface)",
      "JPA"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_39",
    "question_text_full": "What can modify Java application behavior during runtime using instrumentation?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Instrumentation",
    "options": [
      "Reflection API",
      "Java Agents",
      "JVM Flags",
      "Annotations"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_40",
    "question_text_full": "Which cache eviction policies are common in Java caching?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Caching",
    "options": [
      "FIFO and LIFO",
      "MRU and LFU",
      "LRU and LFU",
      "Random and MRU"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_41",
    "question_text_full": "Which concurrent Java collection provides thread-safe key-value mappings?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Collections",
    "options": [
      "Hashtable",
      "TreeMap",
      "HashMap",
      "ConcurrentHashMap"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_advanced_42",
    "question_text_full": "What does the regex \\d match in Java pattern matching?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Regex",
    "options": [
      "Any special character",
      "Any digit",
      "Any letter",
      "Any whitespace"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_43",
    "question_text_full": "What is expression parsing typically used for?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Algorithms",
    "options": [
      "Database queries",
      "Sorting lists",
      "Evaluating mathematical formulas",
      "Managing threads"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_44",
    "question_text_full": "Which technique can speed up sorting by utilizing multiple threads?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "Bubble Sort",
      "Multi-threaded Sorting",
      "Quick Sort",
      "Selection Sort"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_45",
    "question_text_full": "Which Java classes assist in reading and processing files efficiently?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "File I/O",
    "options": [
      "Thread Pools",
      "JDBC Drivers",
      "Socket Programming",
      "File Processing Utilities"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_advanced_46",
    "question_text_full": "What design pattern uses double-checked locking for instance control?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Design Patterns",
    "options": [
      "Builder Pattern",
      "Observer Pattern",
      "Singleton with Double-checked Locking",
      "Factory Pattern"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_47",
    "question_text_full": "What causes memory leaks in Java applications?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Memory Management",
    "options": [
      "Frequent garbage collection",
      "Excessive use of final variables",
      "Too many static variables",
      "Unreleased object references"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "java_advanced_48",
    "question_text_full": "What Java class is used for thread-safe producer-consumer queues?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "ArrayList",
      "LinkedList",
      "BlockingQueue",
      "HashMap"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "java_advanced_49",
    "question_text_full": "What is a key feature of ThreadPoolExecutor design?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency",
    "options": [
      "Avoiding thread synchronization",
      "Reusing threads to improve performance",
      "Single-thread execution",
      "Creating new threads on every task"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "java_advanced_50",
    "question_text_full": "Which practice improves Java application runtime performance?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "Java",
    "points": "2",
    "time": "2-00",
    "topic": "Performance Tuning",
    "options": [
      "Disabling garbage collection",
      "Efficient memory management and tuning",
      "Excessive object creation",
      "Avoiding final variables"
    ],
    "correct_answers": [1]
  }

]


class Command(BaseCommand):
    help = 'Import Java questions from the QUESTIONS list'

    def handle(self, *args, **kwargs):
        for item in QUESTIONS:
            JavaQuestion.objects.update_or_create(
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
        self.stdout.write(self.style.SUCCESS('Successfully imported Java questions'))