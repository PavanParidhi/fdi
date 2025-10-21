from django.core.management.base import BaseCommand
from employer_app.models import SQLQuestion

QUESTIONS = [
#   // --- SQL BASIC LEVEL QUESTIONS ---
  {
    "question_id": "sql_basic_1",
    "question_text_full": "What does SQL stand for?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Fundamentals",
    "options": [
      "Simple Query Language",
      "Structured Question Language",
      "Structured Query Language",
      "Standard Query Language"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_basic_2",
    "question_text_full": "What is MySQL?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DBMS",
    "options": [
      "A query editor",
      "A programming language",
      "A relational database management system",
      "A database design tool"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_basic_3",
    "question_text_full": "Which of these is a Data Definition Language (DDL) command?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DDL",
    "options": [
      "INSERT",
      "SELECT",
      "CREATE",
      "COMMIT"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_basic_4",
    "question_text_full": "Which clause is used to filter grouped records?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Filtering",
    "options": [
      "SELECT",
      "WHERE",
      "HAVING",
      "ORDER BY"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_basic_5",
    "question_text_full": "Which keyword retrieves unique values?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Data Retrieval",
    "options": [
      "SINGLE",
      "UNIQUE",
      "DISTINCT",
      "FILTER"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_basic_6",
    "question_text_full": "Which type of join returns all records when there's a match in either table?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Joins",
    "options": [
      "INNER JOIN",
      "LEFT JOIN",
      "RIGHT JOIN",
      "FULL JOIN"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "sql_basic_7",
    "question_text_full": "What is a correlated subquery?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Subqueries",
    "options": [
      "Independent query",
      "Query inside FROM",
      "Subquery referencing outer query",
      "Static value checker"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_basic_8",
    "question_text_full": "Which function calculates the average value?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Aggregate Functions",
    "options": [
      "SUM",
      "AVG",
      "COUNT",
      "MAX"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_9",
    "question_text_full": "Which clause sorts query results?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Sorting",
    "options": [
      "FILTER BY",
      "WHERE",
      "ORDER BY",
      "GROUP BY"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_basic_10",
    "question_text_full": "What does the AS keyword do?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Aliases",
    "options": [
      "Create alias",
      "Delete records",
      "Rename table permanently",
      "None of the above"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_11",
    "question_text_full": "What does UNION ALL do?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Set Operators",
    "options": [
      "Removes duplicates",
      "Combines results and keeps duplicates",
      "Joins tables",
      "Filters columns"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_12",
    "question_text_full": "Which constraint ensures all values are unique?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Constraints",
    "options": [
      "CHECK",
      "NOT NULL",
      "UNIQUE",
      "DEFAULT"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_basic_13",
    "question_text_full": "Which command deletes all rows but keeps the table?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DML",
    "options": [
      "DROP",
      "DELETE",
      "TRUNCATE",
      "REMOVE"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_basic_14",
    "question_text_full": "What does ACID stand for in SQL environment?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Transactions",
    "options": [
      "Atomicity, Consistency, Isolation, Durability",
      "Access, Connect, Insert, Delete",
      "Atomic, Clean, Isolated, Durable",
      "Automatic, Concurrent, Integrated, Defined"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_15",
    "question_text_full": "What is normalization designed to reduce?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Database Design",
    "options": [
      "Speed",
      "Redundancy",
      "Data types",
      "Query limits"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_16",
    "question_text_full": "Which command changes table structure?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DDL",
    "options": [
      "ALTER",
      "MODIFY",
      "UPDATE",
      "CHANGE"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_17",
    "question_text_full": "What is a stored procedure?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Stored Procedures",
    "options": [
      "View",
      "Precompiled SQL code",
      "Table template",
      "Function alias"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_18",
    "question_text_full": "Which keyword retrieves rows that meet a condition?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Filtering",
    "options": [
      "GROUP BY",
      "HAVING",
      "WHERE",
      "ORDER BY"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_basic_19",
    "question_text_full": "What is the difference between CHAR and VARCHAR?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Data Types",
    "options": [
      "Both fixed-length",
      "CHAR variable, VARCHAR fixed",
      "CHAR fixed-length, VARCHAR variable-length",
      "Both dynamic-length"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_basic_20",
    "question_text_full": "What command grants permissions?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DCL",
    "options": [
      "ALLOW",
      "GRANT",
      "PERMIT",
      "SET"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_21",
    "question_text_full": "What command starts a transaction?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Transactions",
    "options": [
      "BEGIN TRANSACTION",
      "START LOG",
      "COMMIT",
      "OPEN TABLE"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_22",
    "question_text_full": "Which type of function returns a table?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Functions",
    "options": [
      "Scalar",
      "Table-valued function",
      "Aggregate",
      "System"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_23",
    "question_text_full": "What is the purpose of a schema?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Schema",
    "options": [
      "Define logical structure",
      "Store backups",
      "Process queries",
      "Encrypt data"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_24",
    "question_text_full": "CREATE TABLE LIKE copies what?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DDL",
    "options": [
      "Data only",
      "Schema structure only",
      "Both data and structure",
      "Neither"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_25",
    "question_text_full": "INTERSECT operator does what?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Set Operators",
    "options": [
      "Combines all results",
      "Returns common rows",
      "Excludes duplicates",
      "Sorts data"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_26",
    "question_text_full": "CTE stands for what?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "CTE",
    "options": [
      "Core Table Expression",
      "Common Table Expression",
      "Complete Table Example",
      "Computed Table Entity"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_27",
    "question_text_full": "Which operator filters by pattern?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Filtering",
    "options": [
      "EQUALS",
      "LIKE",
      "PATTERN",
      "CONTAINS"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_28",
    "question_text_full": "How is NULL different from empty string?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "NULLs",
    "options": [
      "NULL equals empty",
      "NULL means unknown value",
      "NULL sums to zero",
      "NULL means zero"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_29",
    "question_text_full": "What does COUNT(*) do?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Aggregate Functions",
    "options": [
      "Counts non-null values",
      "Counts all rows",
      "Skips duplicates",
      "Filters nulls"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_30",
    "question_text_full": "Which operator is used in conditional logic?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Operators",
    "options": [
      "AND",
      "WITH",
      "JOIN",
      "FILTER"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_31",
    "question_text_full": "What does a view represent?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Views",
    "options": [
      "Physical table",
      "Virtual table",
      "Temporary structure",
      "Full backup"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_32",
    "question_text_full": "Self join is used to join table with itself.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Joins",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_33",
    "question_text_full": "BETWEEN operator includes:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Operators",
    "options": [
      "Only upper bound",
      "Inclusive range",
      "Only lower bound",
      "Exclusive range"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_34",
    "question_text_full": "What is a primary key?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Keys",
    "options": [
      "Unique record identifier",
      "Foreign reference",
      "Indexed key only",
      "Logical record count"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_35",
    "question_text_full": "A foreign key ensures:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Keys",
    "options": [
      "Unique values",
      "Referential integrity",
      "Text search",
      "Encryption"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_36",
    "question_text_full": "DEFAULT constraint:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Constraints",
    "options": [
      "Sets fallback value",
      "Filters nulls",
      "Enforces uniqueness",
      "Prevents delete"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_37",
    "question_text_full": "DELETE removes specific rows based on condition.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DML",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_38",
    "question_text_full": "TRUNCATE can be rolled back.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DML",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_39",
    "question_text_full": "A clustered index:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Indexes",
    "options": [
      "Is separate from data",
      "Defines physical order",
      "Slows insertion",
      "Only for text data"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_40",
    "question_text_full": "EXCEPT (or MINUS) operator returns:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Set Operators",
    "options": [
      "Common rows",
      "Records in first not second",
      "All rows",
      "Rows with nulls"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_41",
    "question_text_full": "Window functions like RANK() are used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Window Functions",
    "options": [
      "Group aggregation",
      "Row-wise calculations with partitioning",
      "Schema definition",
      "Data deletion"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_basic_42",
    "question_text_full": "PRIMARY KEY is also UNIQUE and NOT NULL by default.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Keys",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_43",
    "question_text_full": "Composite key uses multiple columns.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Keys",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_44",
    "question_text_full": "INSERT adds data to a table.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DML",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_45",
    "question_text_full": "UPDATE modifies existing data.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DML",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_46",
    "question_text_full": "A trigger activates on data events like INSERT.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Triggers",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_47",
    "question_text_full": "UNION removes duplicates between queries.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Set Operators",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_48",
    "question_text_full": "HAVING filters after aggregation.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Filtering",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_49",
    "question_text_full": "A transaction that fails partially will be rolled back due to atomicity.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Transactions",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_basic_50",
    "question_text_full": "A schema defines tables, fields, and relationships logically.",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Schema",
    "options": [
      "True",
      "False"
    ],
    "correct_answers": [0]
  },
#   // --- SQL INTERMEDIATE LEVEL QUESTIONS ---
  {
    "question_id": "sql_intermediate_1",
    "question_text_full": "What is the use of a subquery?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Subqueries",
    "options": [
      "Insert rows only",
      "Nested query inside another query",
      "Drop table",
      "Create index"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_2",
    "question_text_full": "Which clause filters grouped results?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Filtering",
    "options": [
      "WHERE",
      "ORDER BY",
      "GROUP BY",
      "HAVING"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "sql_intermediate_3",
    "question_text_full": "Why use an index?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Indexing",
    "options": [
      "Hide data",
      "Increase query performance",
      "Encrypt results",
      "Delete duplicates"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_4",
    "question_text_full": "What is a view?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Views",
    "options": [
      "A physical table",
      "A virtual table created from a query",
      "A database log file",
      "A backup copy"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_5",
    "question_text_full": "Which command ends a transaction by saving changes?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Transactions",
    "options": [
      "BEGIN",
      "COMMIT",
      "ROLLBACK",
      "SAVEPOINT"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_6",
    "question_text_full": "SELECT is part of which language subset?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Language Subsets",
    "options": [
      "DML",
      "DDL",
      "DCL",
      "TCL"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_7",
    "question_text_full": "What does UNION ALL do compared to UNION?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Set Operators",
    "options": [
      "Removes duplicates",
      "Includes duplicates",
      "Only sorts data",
      "Performs cross join"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_8",
    "question_text_full": "What does DISTINCT do?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Data Retrieval",
    "options": [
      "Applies an alias",
      "Retrieves unique values",
      "Deletes empty rows",
      "Joins tables"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_9",
    "question_text_full": "Which function returns the average?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Aggregate Functions",
    "options": [
      "SUM",
      "COUNT",
      "AVG",
      "MAX"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_intermediate_10",
    "question_text_full": "How do you sort results descending?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Sorting",
    "options": [
      "ORDER BY … DESC",
      "SORT BY … ASC",
      "GROUP BY … DESC",
      "FILTER BY … DESC"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_11",
    "question_text_full": "What does AS do?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Aliases",
    "options": [
      "Drops a table",
      "Creates an alias",
      "Deletes rows",
      "Merges tables"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_12",
    "question_text_full": "What removes all rows but keeps the table structure?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DML",
    "options": [
      "DELETE",
      "DROP",
      "TRUNCATE",
      "UPDATE"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_intermediate_13",
    "question_text_full": "Which constraint enforces uniqueness?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Constraints",
    "options": [
      "FOREIGN KEY",
      "UNIQUE",
      "CHECK",
      "DEFAULT"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_14",
    "question_text_full": "What’s the purpose of normalization?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Database Design",
    "options": [
      "Increase redundancy",
      "Reduce redundancy",
      "Encrypt data",
      "Add constraints"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_15",
    "question_text_full": "What is a composite key?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Keys",
    "options": [
      "Key on multiple columns",
      "Key on a single column",
      "A default value",
      "A view alias"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_16",
    "question_text_full": "What is a stored procedure?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Stored Procedures",
    "options": [
      "A compiled SQL block",
      "A type of view",
      "A schema object",
      "A temporary table"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_17",
    "question_text_full": "What’s a table-valued function?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Functions",
    "options": [
      "Returns a table",
      "Deletes rows",
      "Alters structure",
      "Drops table"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_18",
    "question_text_full": "What does SAVEPOINT do?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Transactions",
    "options": [
      "Saves transaction state",
      "Deletes data",
      "Grants permission",
      "Creates an alias"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_19",
    "question_text_full": "Which index defines physical data order?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Indexing",
    "options": [
      "Non-clustered index",
      "Clustered index",
      "Unique index",
      "Composite index"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_20",
    "question_text_full": "How is a view different from a table?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Views",
    "options": [
      "View stores data",
      "View is virtual, no stored data",
      "View can delete rows",
      "View creates indexes"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_21",
    "question_text_full": "What is a CTE?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "CTE",
    "options": [
      "Function",
      "Temporary named result set",
      "Stored procedure",
      "Physical table"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_22",
    "question_text_full": "What does a recursive CTE support?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "CTE",
    "options": [
      "Single table scans",
      "Hierarchical data traversal",
      "Index creation",
      "Query deleting"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_23",
    "question_text_full": "What does ROW_NUMBER() do?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Window Functions",
    "options": [
      "Deletes row by number",
      "Assigns sequential number within partition",
      "Counts rows only",
      "Joins rows"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_24",
    "question_text_full": "A CROSS JOIN produces:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Joins",
    "options": [
      "Only columns",
      "Cartesian product of two tables",
      "Intersection of tables",
      "Union of tables"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_25",
    "question_text_full": "What is a correlated subquery?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Subqueries",
    "options": [
      "Independent query",
      "Subquery dependent on outer query",
      "View creation",
      "Join alias"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_26",
    "question_text_full": "Why use EXPLAIN plan?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Performance Tuning",
    "options": [
      "Encrypt query",
      "Analyze optimization plan",
      "Drop table",
      "Grant permission"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_27",
    "question_text_full": "EXISTS operator checks for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Operators",
    "options": [
      "Duplicate rows",
      "Existence of rows in subquery",
      "Unique constraint",
      "Null values"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_28",
    "question_text_full": "What is table partitioning used for?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Database Design",
    "options": [
      "Improve manageability and performance",
      "Hide data",
      "Delete partitions",
      "Create indexes"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_29",
    "question_text_full": "What is sharding?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Database Architecture",
    "options": [
      "Vertical partitioning",
      "Horizontal scaling across servers",
      "Query tuning",
      "Temporary table"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_30",
    "question_text_full": "What function handles nulls gracefully?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Functions",
    "options": [
      "IFNULL",
      "COALESCE",
      "NVL",
      "ALL of the above"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "sql_intermediate_31",
    "question_text_full": "Materialized views:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Views",
    "options": [
      "Virtual",
      "Stored results physically",
      "Dropped automatically",
      "Alias for views"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_32",
    "question_text_full": "Temporary table vs CTE:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Temporary Structures",
    "options": [
      "CTE persists session",
      "Temporary table is materialized",
      "CTE is indexed",
      "Temporary table is virtual"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_33",
    "question_text_full": "How are NULL values filtered?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Filtering",
    "options": [
      "FILTER NULL",
      "IS NULL / IS NOT NULL",
      "LIKE NULL",
      "= NULL"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_34",
    "question_text_full": "What transforms rows into columns?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Data Transformation",
    "options": [
      "UNPIVOT only",
      "PIVOT / UNPIVOT",
      "SELECT",
      "JOIN"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_35",
    "question_text_full": "What does COALESCE do?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Functions",
    "options": [
      "Picks first non-null value",
      "Splits values",
      "Counts duplicates",
      "Sorts data"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_36",
    "question_text_full": "Execution plans compare:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Performance Tuning",
    "options": [
      "Updates vs selects",
      "Joins vs subqueries",
      "Views vs tables",
      "Constraints"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_37",
    "question_text_full": "Isolation levels prevent:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Transactions",
    "options": [
      "Dirty reads, non-repeatable reads, phantom reads",
      "Joins",
      "Stored proc usage",
      "Indexing"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_38",
    "question_text_full": "Concurrency is controlled using:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Transactions",
    "options": [
      "Triggers",
      "Isolation levels and locks",
      "Views",
      "Aliases"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_39",
    "question_text_full": "Use of triggers is for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Triggers",
    "options": [
      "Automate reactions on data changes",
      "Create indexes",
      "Join tables",
      "Sort data"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_40",
    "question_text_full": "A user-defined function (UDF):",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Functions",
    "options": [
      "Precompiled SQL procedure",
      "Custom reusable logic",
      "View alias",
      "Temporary table"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_41",
    "question_text_full": "CROSS APPLY enables:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Joins",
    "options": [
      "Vertical joins",
      "Row-by-row table function application",
      "Column addition",
      "Window calculations"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_42",
    "question_text_full": "Dynamic SQL is:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic SQL",
    "options": [
      "Static only",
      "SQL constructed at runtime",
      "View definition",
      "System function"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_43",
    "question_text_full": "PL/SQL vs T-SQL:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Database Dialects",
    "options": [
      "Both are identical",
      "Vendor-specific dialect differences",
      "Both are views",
      "Both are indexes"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_44",
    "question_text_full": "OLTP systems focus on:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Database Types",
    "options": [
      "Complex aggregates",
      "Transaction processing",
      "Data warehousing",
      "Static reports"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_45",
    "question_text_full": "Execution hints like HASH or NESTED LOOPS:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Performance Tuning",
    "options": [
      "Change join types for performance",
      "Rename columns",
      "Create backups",
      "Encrypt data"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_46",
    "question_text_full": "Why use cursors?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Cursors",
    "options": [
      "For row-by-row logic",
      "Table creation",
      "Join optimization",
      "View building"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_47",
    "question_text_full": "How to query JSON in SQL?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "JSON",
    "options": [
      "JSON functions like JSON_EXTRACT",
      "SELECT only",
      "JOIN only",
      "DELETE JSON"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_intermediate_48",
    "question_text_full": "Error handling in SQL uses:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Error Handling",
    "options": [
      "BEGIN/END",
      "TRY/CATCH blocks",
      "Commit only",
      "JOIN operations"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_49",
    "question_text_full": "Window functions require:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Window Functions",
    "options": [
      "GROUP BY clause",
      "OVER() clause",
      "ORDER BY only",
      "WHERE clause"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_intermediate_50",
    "question_text_full": "EXISTS vs IN:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Operators",
    "options": [
      "EXISTS checks subquery row existence efficiently",
      "IN is faster always",
      "EXISTS drops table",
      "IN indexes only"
    ],
    "correct_answers": [0]
  },
  
  {
    "question_id": "sql_advanced_01",
    "question_text_full": "What enables hierarchical queries using recursion?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Hierarchical Queries",
    "options": [
      "Window function",
      "Stored procedure",
      "View",
      "Recursive CTE"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "sql_advanced_02",
    "question_text_full": "Which function assigns rankings over partitions?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Window Functions",
    "options": [
      "TRIGGER",
      "WINDOW FUNCTION (e.g., RANK)",
      "SUBQUERY",
      "VIEW"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_03",
    "question_text_full": "What tool helps optimize query performance by showing execution details?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Query Optimization",
    "options": [
      "GROUP BY",
      "VIEW",
      "EXPLAIN plan",
      "SELECT * query"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_advanced_04",
    "question_text_full": "Which index type determines physical data order?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Indexing",
    "options": [
      "Clustered index",
      "Full-text index",
      "Unique index",
      "Spatial index"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_05",
    "question_text_full": "Which join produces all combinations of rows between tables?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Joins",
    "options": [
      "INNER JOIN",
      "LEFT JOIN",
      "FULL JOIN",
      "CROSS JOIN"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "sql_advanced_06",
    "question_text_full": "What makes a subquery correlated?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Subqueries",
    "options": [
      "It references outer query values",
      "It uses UNION",
      "It's in the GROUP BY clause",
      "It returns constant values"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_07",
    "question_text_full": "What stores query results for faster repeated use?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Views",
    "options": [
      "Temporary table",
      "View",
      "Materialized view",
      "CTE"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_advanced_08",
    "question_text_full": "What strategy involves dividing data across servers?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Database Architecture",
    "options": [
      "Sharding",
      "Normalization",
      "Indexing",
      "View creation"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_09",
    "question_text_full": "How do you query structured JSON/XML data in SQL?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Data Types",
    "options": [
      "Using GROUP BY",
      "Using UNION",
      "Using VIEW only",
      "Using JSON/XML functions"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "sql_advanced_10",
    "question_text_full": "Which function calculates differences between dates?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Date Functions",
    "options": [
      "DATEDIFF",
      "ROUND",
      "SUBSTRING",
      "COALESCE"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_11",
    "question_text_full": "What allows dynamic SQL safely at runtime?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Dynamic SQL",
    "options": [
      "Join hint",
      "Prepared statement",
      "Static query",
      "View"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_12",
    "question_text_full": "How do you encapsulate custom logic reusable by queries?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Functions",
    "options": [
      "ORDER BY",
      "DISTINCT clause",
      "UDF",
      "LIMIT clause"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_advanced_13",
    "question_text_full": "How can hierarchical logic be processed procedurally?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Procedural SQL",
    "options": [
      "View",
      "Index",
      "Recursive stored procedure",
      "Simple SELECT"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_advanced_14",
    "question_text_full": "Which operator transforms rows into columns?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Pivoting",
    "options": [
      "UNION",
      "Pivot/Unpivot",
      "JOIN",
      "WINDOW"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_15",
    "question_text_full": "What SQL statement combines update and insert operations?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "DML",
    "options": [
      "MERGE",
      "DELETE",
      "CREATE",
      "SELECT"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_16",
    "question_text_full": "How are exceptions handled within transactions?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Transactions",
    "options": [
      "GROUP BY",
      "VIEW",
      "TRY/CATCH",
      "EXPLAIN"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_advanced_17",
    "question_text_full": "What handles concurrency and read consistency?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Concurrency Control",
    "options": [
      "VIEW",
      "Isolation levels",
      "UNION",
      "SELECT *"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_18",
    "question_text_full": "Which is more readable for modular query building?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Query Structure",
    "options": [
      "SQL comment",
      "ROUND function",
      "CTE",
      "HAVING clause"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_advanced_19",
    "question_text_full": "What operator applies table-valued functions per row?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Operators",
    "options": [
      "ROLLUP",
      "APPLY (e.g., CROSS APPLY)",
      "UNION",
      "DISTINCT"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_20",
    "question_text_full": "What clause enables multi-dimensional aggregation?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Aggregation",
    "options": [
      "ROLLUP / CUBE / GROUPING SETS",
      "ORDER BY",
      "WHERE",
      "JOIN"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_21",
    "question_text_full": "What helps avoid repetitive aggregation logic?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Aggregation",
    "options": [
      "WHERE clause",
      "GROUPING SETS",
      "VIEW",
      "ORDER BY"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_22",
    "question_text_full": "What helps with skewed query optimizations?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Query Optimization",
    "options": [
      "View creation",
      "NoSQL",
      "Union all",
      "Updating statistics"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "sql_advanced_23",
    "question_text_full": "What is a 'Sargable' predicate?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Indexing",
    "options": [
      "Index-friendly condition",
      "Subquery",
      "View",
      "Nested join"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_24",
    "question_text_full": "How does optimizer choose join order?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Query Optimization",
    "options": [
      "Random choice",
      "Dynamic programming",
      "Fixed order",
      "Alphabetical"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_25",
    "question_text_full": "How do you construct hierarchical paths efficiently?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Hierarchical Queries",
    "options": [
      "Recursive CTE",
      "Regular subquery",
      "View",
      "Union all"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_26",
    "question_text_full": "What's a structured approach to schema updates?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Schema Management",
    "options": [
      "Select statement",
      "Union",
      "View creation",
      "Migration scripts"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "sql_advanced_27",
    "question_text_full": "What type of view is optimized for performance?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Views",
    "options": [
      "Indexed or materialized view",
      "Inline view",
      "Temporary view only",
      "Window view"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_28",
    "question_text_full": "How do you compute moving totals or running sums?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Window Functions",
    "options": [
      "GROUP BY",
      "Window functions",
      "JOIN",
      "WHERE"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_29",
    "question_text_full": "What's used for partial rollbacks within a transaction?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Transactions",
    "options": [
      "Savepoint",
      "Pivot",
      "Join",
      "Index"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_30",
    "question_text_full": "What design pattern is used in data warehousing for historical data?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Data Warehousing",
    "options": [
      "Snowflake schema",
      "SCD Type II",
      "SCD Type I",
      "Star schema"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_31",
    "question_text_full": "How can complex SQL be made more efficient?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Query Optimization",
    "options": [
      "Query rewriting",
      "SELECT * usage",
      "No join",
      "Using DISTINCT always"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_32",
    "question_text_full": "What balances lookup speed and cost?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Normalization",
    "options": [
      "Denormalization",
      "SELECT *",
      "HAVING clause",
      "No index"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_33",
    "question_text_full": "What's a key difference between PL/SQL and T‑SQL?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "SQL Dialects",
    "options": [
      "Dialect differences",
      "Same dialect",
      "Union function only",
      "No difference"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_34",
    "question_text_full": "How do you isolate reusable database logic?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Procedural SQL",
    "options": [
      "Stored procedures",
      "Temporary tables",
      "Direct query only",
      "Index"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_35",
    "question_text_full": "How automate data validation upon changes?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Triggers",
    "options": [
      "Trigger",
      "Join",
      "Window function",
      "View"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_36",
    "question_text_full": "How do storage engines support modular SQL APIs?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "APIs",
    "options": [
      "SELECT *",
      "Inline query",
      "HAVING clause",
      "UDF or stored routines"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "sql_advanced_37",
    "question_text_full": "What combination helps scale large datasets?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Scaling",
    "options": [
      "View only",
      "No index + normalization",
      "Flat files",
      "Index + partitioning"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "sql_advanced_38",
    "question_text_full": "Where does RECURSIVE keyword appear?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "CTE",
    "options": [
      "In JOIN only",
      "In GROUP BY",
      "In WHERE clause",
      "WITH RECURSIVE CTE"
    ],
    "correct_answers": [3]
  },
  {
    "question_id": "sql_advanced_39",
    "question_text_full": "Which technique handles tree traversal in SQL?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Hierarchical Queries",
    "options": [
      "Clustered index",
      "Recursive CTE",
      "Self join only",
      "View"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_40",
    "question_text_full": "Which clause adds hierarchical level roll-up?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Aggregation",
    "options": [
      "ORDER BY",
      "HAVING",
      "ROLLUP",
      "WHERE"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_advanced_41",
    "question_text_full": "What prevents infinite recursion in CTEs?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "CTE",
    "options": [
      "Termination condition",
      "UNION only",
      "No condition",
      "JOIN"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_42",
    "question_text_full": "How is materialized view different from CTE?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Views",
    "options": [
      "Virtual only",
      "Precomputed storage",
      "CTE slower",
      "No difference"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_43",
    "question_text_full": "What helps encapsulate error handling logic?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Error Handling",
    "options": [
      "Union",
      "TRY/CATCH",
      "Index",
      "Window function"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_44",
    "question_text_full": "Why use EXPLAIN plans?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Query Optimization",
    "options": [
      "Tune execution performance",
      "Manage indexes",
      "Display table rows",
      "Insert data"
    ],
    "correct_answers": [0]
  },
  {
    "question_id": "sql_advanced_45",
    "question_text_full": "What's essential for recursion termination?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Recursion",
    "options": [
      "ORDER BY",
      "DISTINCT",
      "Base case",
      "HAVING"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_advanced_46",
    "question_text_full": "What enhances multi-dimensional aggregations?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Aggregation",
    "options": [
      "VIEW",
      "CUBE",
      "DISTINCT",
      "UNION"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_47",
    "question_text_full": "What ensures efficient query logic reuse?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Query Optimization",
    "options": [
      "HAVING clause",
      "SELECT *",
      "Query rewriting patterns",
      "No index"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_advanced_48",
    "question_text_full": "What structural balance improves schema performance?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Database Design",
    "options": [
      "Flat table",
      "Use SELECT *",
      "Normalization and denormalization",
      "No index only"
    ],
    "correct_answers": [2]
  },
  {
    "question_id": "sql_advanced_49",
    "question_text_full": "How do you bridge SQL with BI systems?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Integration",
    "options": [
      "VIEW only",
      "UDF integration",
      "HAVING clause",
      "Temporary tables"
    ],
    "correct_answers": [1]
  },
  {
    "question_id": "sql_advanced_50",
    "question_text_full": "What provides row-level security in SQL?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Recall",
    "domain": "SQL",
    "points": "2",
    "time": "2-00",
    "topic": "Security",
    "options": [
      "GRANT statement",
      "Row-Level Security policies",
      "Triggers",
      "Stored procedures"
    ],
    "correct_answers": [1]
  }


]


class Command(BaseCommand):
    help = 'Import SQL Questions'

    def handle(self, *args, **kwargs):
        for q in QUESTIONS:
            SQLQuestion.objects.update_or_create(
                question_id=q["question_id"],
                defaults=q
            )
        self.stdout.write(self.style.SUCCESS('SQL questions imported!'))