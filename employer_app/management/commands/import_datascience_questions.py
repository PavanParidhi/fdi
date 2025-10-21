from django.core.management.base import BaseCommand
from employer_app.models import DataScienceQuestion

QUESTIONS = [
  {
    "question_id": "ds_basic_1",
    "question_text_full": "What data type is the value `True` in Python?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Python Fundamentals",
    "options": [
      "Integer",
      "String",
      "Boolean",
      "Float"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_basic_2",
    "question_text_full": "Which of these is immutable in Python?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Python Fundamentals",
    "options": [
      "List",
      "Dictionary",
      "Tuple",
      "Set"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_basic_3",
    "question_text_full": "What will `\"hello\".upper()` return?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Python Fundamentals",
    "options": [
      "hello",
      "HELLO",
      "Hello",
      "hELLO"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_4",
    "question_text_full": "Which keyword is used for conditional branching in Python?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Python Fundamentals",
    "options": [
      "for",
      "if",
      "while",
      "switch"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_5",
    "question_text_full": "What is the output of a function that calls itself with a base case?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Python Fundamentals",
    "options": [
      "Infinite loop",
      "Recursion ends at base case",
      "Syntax error",
      "No output"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_6",
    "question_text_full": "Which mode in `open()` function is used to write and overwrite a file?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Python Fundamentals",
    "options": [
      "r",
      "w",
      "a",
      "x"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_7",
    "question_text_full": "What exception does Python raise for division by zero?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Python Fundamentals",
    "options": [
      "TypeError",
      "ValueError",
      "ZeroDivisionError",
      "IndexError"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_basic_8",
    "question_text_full": "Which of these creates a list of squares of numbers from 1 to 5 using list comprehension?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Python Fundamentals",
    "options": [
      "[x^2 for x in range(1,6)]",
      "[x*x for x in range(1,6)]",
      "[square(x) for x in 1 to 5]",
      "list(x**2)"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_9",
    "question_text_full": "What does the `map()` function return in Python 3?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Python Fundamentals",
    "options": [
      "List",
      "Set",
      "Iterator",
      "Dictionary"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_basic_10",
    "question_text_full": "Which NumPy function is used to create an array of zeros?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "NumPy",
    "options": [
      "np.zeros()",
      "np.empty()",
      "np.ones()",
      "np.arange()"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_11",
    "question_text_full": "How do you get the shape of a NumPy array `arr`?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "NumPy",
    "options": [
      "arr.size",
      "arr.shape",
      "arr.length",
      "arr.dim"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_12",
    "question_text_full": "Which Pandas function reads a CSV file into a DataFrame?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Pandas",
    "options": [
      "pd.read_csv()",
      "pd.load_csv()",
      "pd.import_csv()",
      "pd.open_csv()"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_13",
    "question_text_full": "What method is used to check for missing values in a Pandas DataFrame?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Pandas",
    "options": [
      "df.isnull()",
      "df.empty()",
      "df.clean()",
      "df.checknull()"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_14",
    "question_text_full": "How do you filter rows in a DataFrame where column 'A' > 5?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Pandas",
    "options": [
      "df['A'] > 5",
      "df.filter(df['A'] > 5)",
      "df[df['A'] > 5]",
      "df.select('A' > 5)"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_basic_15",
    "question_text_full": "Which Pandas method groups data by a column?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Pandas",
    "options": [
      "df.group()",
      "df.groupby()",
      "df.aggregate()",
      "df.split()"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_16",
    "question_text_full": "What library is used for creating statistical plots in Python?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Data Visualization",
    "options": [
      "Matplotlib",
      "Numpy",
      "Seaborn",
      "Pandas"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_basic_17",
    "question_text_full": "What is the mean of the data set [1, 2, 3, 4, 5]?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Statistics & Probability",
    "options": [
      "3",
      "2.5",
      "4",
      "5"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_18",
    "question_text_full": "Probability of an event happening always lies between:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Statistics & Probability",
    "options": [
      "0 and 1",
      "-1 and 1",
      "1 and 2",
      "-∞ and +∞"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_19",
    "question_text_full": "Which Python module is used to work with dates and times?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Python Libraries",
    "options": [
      "datetime",
      "timeit",
      "calendar",
      "time"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_20",
    "question_text_full": "Which method normalizes data between 0 and 1?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Data Preprocessing",
    "options": [
      "StandardScaler",
      "MinMaxScaler",
      "PCA",
      "KMeans"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_21",
    "question_text_full": "Which of these measures linear relationship between two variables?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Statistics & Probability",
    "options": [
      "Mean",
      "Correlation",
      "Median",
      "Mode"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_22",
    "question_text_full": "What is the goal of linear regression?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Machine Learning Models",
    "options": [
      "Classify data",
      "Cluster data",
      "Predict continuous output",
      "Reduce dimensions"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_basic_23",
    "question_text_full": "Logistic regression is used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Machine Learning Models",
    "options": [
      "Regression",
      "Classification",
      "Clustering",
      "Dimensionality reduction"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_24",
    "question_text_full": "K-Nearest Neighbors (KNN) is a:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Machine Learning Models",
    "options": [
      "Regression algorithm",
      "Classification algorithm",
      "Both regression and classification",
      "Clustering algorithm"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_basic_25",
    "question_text_full": "Decision trees are used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Machine Learning Models",
    "options": [
      "Dimensionality reduction",
      "Classification and regression",
      "Clustering",
      "Data visualization"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_26",
    "question_text_full": "What is the typical ratio for train/test split?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Model Evaluation",
    "options": [
      "50/50",
      "80/20",
      "30/70",
      "100/0"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_27",
    "question_text_full": "Which encoding technique assigns unique integers to categories?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Data Preprocessing",
    "options": [
      "One-Hot Encoding",
      "Label Encoding",
      "Scaling",
      "Normalization"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_28",
    "question_text_full": "Which SQL command retrieves all records from a table?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "SQL",
    "options": [
      "SELECT * FROM table;",
      "GET * FROM table;",
      "FETCH * FROM table;",
      "SHOW * FROM table;"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_29",
    "question_text_full": "Which SQL join returns only matching rows from both tables?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "SQL",
    "options": [
      "LEFT JOIN",
      "RIGHT JOIN",
      "INNER JOIN",
      "FULL JOIN"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_basic_30",
    "question_text_full": "What does EDA stand for?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Data Science Concepts",
    "options": [
      "Estimated Data Analysis",
      "Exploratory Data Analysis",
      "Efficient Data Access",
      "Extract Data Algorithm"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_31",
    "question_text_full": "Which method detects extreme values in data?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Data Preprocessing",
    "options": [
      "Outlier detection",
      "Clustering",
      "Regression",
      "Scaling"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_32",
    "question_text_full": "What is the term for selecting a subset of data from a larger dataset?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Data Science Concepts",
    "options": [
      "Sampling",
      "Scaling",
      "Clustering",
      "Classification"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_33",
    "question_text_full": "What is feature engineering?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Feature Engineering",
    "options": [
      "Cleaning data",
      "Creating new features from existing data",
      "Selecting rows",
      "Normalizing data"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_34",
    "question_text_full": "Which of the following is a time series data characteristic?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Time Series",
    "options": [
      "No order",
      "Sequential order",
      "Randomness only",
      "Categorical data only"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_35",
    "question_text_full": "Tokenization in text processing means:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "NLP",
    "options": [
      "Removing punctuation",
      "Splitting text into words",
      "Converting text to numbers",
      "Detecting language"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_36",
    "question_text_full": "What does regex stand for?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Regex",
    "options": [
      "Regular Expression",
      "Random Expression",
      "Recursive Expression",
      "Relevant Expression"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_37",
    "question_text_full": "K-means clustering requires the number of clusters to be:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Clustering",
    "options": [
      "Zero",
      "Unknown",
      "Specified before training",
      "Automatically detected"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_basic_38",
    "question_text_full": "PCA is used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Dimensionality Reduction",
    "options": [
      "Increase dimensions",
      "Reduce dimensions",
      "Cluster data",
      "Normalize data"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_39",
    "question_text_full": "Accuracy measures:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Model Evaluation",
    "options": [
      "True positives / Total positives",
      "Correct predictions / Total predictions",
      "False negatives / Total samples",
      "Incorrect predictions / Total predictions"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_40",
    "question_text_full": "A confusion matrix summarizes:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Model Evaluation",
    "options": [
      "Feature importance",
      "Model performance in classification",
      "Data distribution",
      "Regression errors"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_41",
    "question_text_full": "Which Python library is used for web scraping?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Data Collection",
    "options": [
      "NumPy",
      "BeautifulSoup",
      "Pandas",
      "Seaborn"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_42",
    "question_text_full": "An API is used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Software Engineering",
    "options": [
      "Store data locally",
      "Connect and interact with other software",
      "Visualize data",
      "Create machine learning models"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_43",
    "question_text_full": "Which function fits a model in Scikit-learn?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Machine Learning",
    "options": [
      "model.train()",
      "model.fit()",
      "model.learn()",
      "model.apply()"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_44",
    "question_text_full": "Neural networks are inspired by:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Deep Learning",
    "options": [
      "Biological brains",
      "Decision trees",
      "Linear regression",
      "Clustering methods"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_45",
    "question_text_full": "Hyperparameter tuning is used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Model Optimization",
    "options": [
      "Clean data",
      "Optimize model performance",
      "Collect data",
      "Visualize results"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_46",
    "question_text_full": "How are missing values commonly handled?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Data Preprocessing",
    "options": [
      "Deleting rows or imputing values",
      "Ignoring them",
      "Converting to strings",
      "Doubling them"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_basic_47",
    "question_text_full": "What does feature scaling do?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Data Preprocessing",
    "options": [
      "Removes features",
      "Brings all features to a similar scale",
      "Changes categorical data",
      "Reduces dataset size"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_48",
    "question_text_full": "Silhouette score is used to evaluate:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Clustering",
    "options": [
      "Regression models",
      "Clustering quality",
      "Classification accuracy",
      "Data visualization"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_49",
    "question_text_full": "Data bias occurs when:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "Data Ethics",
    "options": [
      "Data perfectly represents population",
      "Data is skewed or unrepresentative",
      "Data is cleaned",
      "Data is large"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_basic_50",
    "question_text_full": "What is the first step in a data science project?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "2",
    "time": "2-00",
    "topic": "ML Workflow",
    "options": [
      "Model building",
      "Data collection and understanding",
      "Hyperparameter tuning",
      "Deployment"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_1",
    "question_text_full": "Which Python data structure supports fast appends and pops from both ends?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Advanced Python",
    "options": [
      "List",
      "Heap",
      "Deque",
      "Set"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_intermediate_2",
    "question_text_full": "Which string matching algorithm uses a prefix table for efficient searching?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Algorithms",
    "options": [
      "Rabin-Karp",
      "KMP",
      "Boyer-Moore",
      "Naive Search"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_3",
    "question_text_full": "What Python method efficiently merges two dictionaries?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Advanced Python",
    "options": [
      "dict.update()",
      "dict.merge()",
      "dict.add()",
      "dict.append()"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_intermediate_4",
    "question_text_full": "Memoization is primarily used to optimize which technique?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Algorithms",
    "options": [
      "Iterative loops",
      "Recursion",
      "Sorting",
      "Searching"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_5",
    "question_text_full": "What does O(n log n) represent in algorithm analysis?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Algorithms",
    "options": [
      "Space complexity",
      "Time complexity",
      "Constant time",
      "Linear time"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_6",
    "question_text_full": "Which approach helps reduce memory usage when working with large datasets?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Data Handling",
    "options": [
      "Using lists instead of arrays",
      "Data streaming",
      "Duplicating data",
      "Loading entire dataset at once"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_7",
    "question_text_full": "In Pandas, which operation allows creating a hierarchical index?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Advanced Pandas",
    "options": [
      "reset_index()",
      "groupby()",
      "multi-index",
      "pivot_table()"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_intermediate_8",
    "question_text_full": "What is the advantage of vectorization in NumPy?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "NumPy",
    "options": [
      "Slower code execution",
      "Faster looping",
      "Avoids explicit loops",
      "Uses more memory"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_intermediate_9",
    "question_text_full": "What is data munging primarily used for?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Data Preprocessing",
    "options": [
      "Data cleaning and transformation",
      "Data visualization",
      "Model training",
      "Data storage"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_intermediate_10",
    "question_text_full": "What technique is commonly used to address imbalanced datasets?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Model Training",
    "options": [
      "Underfitting",
      "Oversampling minority class",
      "Reducing features",
      "Increasing noise"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_11",
    "question_text_full": "Recursive Feature Elimination (RFE) is used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Feature Selection",
    "options": [
      "Feature scaling",
      "Feature selection",
      "Model evaluation",
      "Data cleaning"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_12",
    "question_text_full": "Which ensemble method combines weak learners sequentially?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Ensemble Methods",
    "options": [
      "Random Forest",
      "Gradient Boosting",
      "Bagging",
      "Voting"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_13",
    "question_text_full": "Grid Search is used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Hyperparameter Tuning",
    "options": [
      "Select features",
      "Tune hyperparameters",
      "Evaluate model accuracy",
      "Normalize data"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_14",
    "question_text_full": "SHAP values help in:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Model Interpretability",
    "options": [
      "Model training",
      "Model interpretability",
      "Data cleaning",
      "Feature scaling"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_15",
    "question_text_full": "Which time series model accounts for seasonality and trend?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Time Series",
    "options": [
      "Linear Regression",
      "ARIMA",
      "K-Means",
      "Decision Tree"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_16",
    "question_text_full": "LSTMs are primarily used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Deep Learning",
    "options": [
      "Image classification",
      "Time series and sequence data",
      "Clustering",
      "Regression analysis"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_17",
    "question_text_full": "Word2Vec is an example of:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "NLP",
    "options": [
      "Dimensionality reduction",
      "Text embedding",
      "Clustering",
      "Classification"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_18",
    "question_text_full": "Which SQL function allows you to compute running totals?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "SQL",
    "options": [
      "Aggregate functions",
      "Window functions",
      "Join functions",
      "Subqueries"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_19",
    "question_text_full": "Which graph algorithm finds the shortest path from one node to others?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Algorithms",
    "options": [
      "BFS",
      "DFS",
      "Dijkstra's algorithm",
      "Kruskal's algorithm"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_intermediate_20",
    "question_text_full": "DBSCAN is a clustering algorithm that:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Clustering",
    "options": [
      "Requires number of clusters as input",
      "Identifies clusters of arbitrary shape",
      "Works only on numeric data",
      "Is a supervised algorithm"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_21",
    "question_text_full": "t-SNE is mainly used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Dimensionality Reduction",
    "options": [
      "Classification",
      "Clustering",
      "Dimensionality reduction and visualization",
      "Regression"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "ds_intermediate_22",
    "question_text_full": "Anomaly detection is used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Model Applications",
    "options": [
      "Detect common patterns",
      "Detect rare events or outliers",
      "Classify data",
      "Reduce dimensions"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_23",
    "question_text_full": "Reinforcement learning primarily involves:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Reinforcement Learning",
    "options": [
      "Learning from labeled data",
      "Learning via trial and error through rewards",
      "Clustering data",
      "Dimensionality reduction"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_24",
    "question_text_full": "What is a key step after training a machine learning model before production?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "MLOps",
    "options": [
      "Data cleaning",
      "Model deployment and monitoring",
      "Feature engineering",
      "Data collection"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_25",
    "question_text_full": "ETL stands for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Data Engineering",
    "options": [
      "Extract, Transform, Load",
      "Evaluate, Test, Learn",
      "Encode, Train, Label",
      "Extract, Train, Load"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_intermediate_26",
    "question_text_full": "What is a benefit of using Spark in data processing?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Big Data",
    "options": [
      "Single-thread processing",
      "Distributed computing and scalability",
      "Uses less memory than Pandas",
      "Only works with small datasets"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_27",
    "question_text_full": "Plotly is mainly used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Data Visualization",
    "options": [
      "Data cleaning",
      "Interactive data visualization",
      "Model training",
      "Data storage"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_28",
    "question_text_full": "Bayesian inference involves:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Statistics & Probability",
    "options": [
      "Frequentist probability",
      "Updating probabilities with new data",
      "Ignoring prior knowledge",
      "Only deterministic models"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_29",
    "question_text_full": "Hidden Markov Models are used to model:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Time Series",
    "options": [
      "Time-independent data",
      "Sequences with hidden states",
      "Clustering data",
      "Dimensionality reduction"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_30",
    "question_text_full": "AutoML tools automate:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "AutoML",
    "options": [
      "Data collection",
      "Model selection and hyperparameter tuning",
      "Data visualization",
      "Data cleaning"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_31",
    "question_text_full": "Transfer learning allows:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Deep Learning",
    "options": [
      "Training models from scratch always",
      "Using pre-trained models on new tasks",
      "Avoiding model training",
      "Ignoring new data"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_32",
    "question_text_full": "GANs are used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Deep Learning",
    "options": [
      "Classification",
      "Data generation",
      "Dimensionality reduction",
      "Regression"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_33",
    "question_text_full": "Streaming data processing is characterized by:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Big Data",
    "options": [
      "Batch processing only",
      "Real-time data input and processing",
      "Data stored offline only",
      "Static datasets"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_34",
    "question_text_full": "Which of the following ensures data privacy in ML?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Data Ethics",
    "options": [
      "Data duplication",
      "Data anonymization",
      "Feature scaling",
      "Hyperparameter tuning"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_35",
    "question_text_full": "Which SQL clause optimizes queries by avoiding unnecessary data reads?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "SQL",
    "options": [
      "WHERE",
      "ORDER BY",
      "GROUP BY",
      "HAVING"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_intermediate_36",
    "question_text_full": "Which variant of gradient descent updates weights after each training example?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Deep Learning",
    "options": [
      "Batch Gradient Descent",
      "Stochastic Gradient Descent",
      "Mini-batch Gradient Descent",
      "None of the above"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_37",
    "question_text_full": "For time series cross-validation, which method is appropriate?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Time Series",
    "options": [
      "Random split",
      "Rolling window validation",
      "Stratified k-fold",
      "Leave-one-out"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_38",
    "question_text_full": "A/B testing is primarily used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Statistical Methods",
    "options": [
      "Feature selection",
      "Comparing two versions to find which performs better",
      "Dimensionality reduction",
      "Clustering"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_39",
    "question_text_full": "Synthetic data is used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Data Generation",
    "options": [
      "Replace real data for privacy or augmentation",
      "Visualize real data",
      "Reduce dimensionality",
      "Train models only on labels"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_intermediate_40",
    "question_text_full": "Feature embedding is commonly used in:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Feature Engineering",
    "options": [
      "Image preprocessing",
      "Text and categorical data representation",
      "Scaling features",
      "Removing missing values"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_41",
    "question_text_full": "Matrix factorization is widely used in:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Model Applications",
    "options": [
      "Regression",
      "Recommendation systems",
      "Classification",
      "Clustering"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_42",
    "question_text_full": "Sentiment analysis classifies text as:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "NLP",
    "options": [
      "Numeric values",
      "Positive, negative, or neutral",
      "Clusters",
      "Embeddings"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_43",
    "question_text_full": "Which image processing technique enhances edges?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Image Processing",
    "options": [
      "Blurring",
      "Sharpening",
      "Scaling",
      "Rotation"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_44",
    "question_text_full": "Graph Neural Networks (GNNs) are designed to work on:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Deep Learning",
    "options": [
      "Grid data",
      "Graph-structured data",
      "Time series data",
      "Text data"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_45",
    "question_text_full": "LIME is a tool for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "XAI",
    "options": [
      "Data cleaning",
      "Explaining machine learning model predictions",
      "Model training",
      "Data augmentation"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_46",
    "question_text_full": "Multi-label classification differs from multi-class classification in that:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Machine Learning",
    "options": [
      "Multiple classes can be assigned to one sample",
      "Only one class per sample",
      "No classes assigned",
      "Classes are numeric only"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_intermediate_47",
    "question_text_full": "Survival analysis is used to model:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Statistics & Probability",
    "options": [
      "Time until event occurrence",
      "Classification accuracy",
      "Clustering quality",
      "Dimensionality reduction"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_intermediate_48",
    "question_text_full": "What is hyperparameter tuning important for?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Model Optimization",
    "options": [
      "Improving model performance",
      "Data cleaning",
      "Feature scaling",
      "Data collection"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_intermediate_49",
    "question_text_full": "Which step is last in an end-to-end ML workflow?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "ML Workflow",
    "options": [
      "Data collection",
      "Model deployment",
      "Feature engineering",
      "Model training"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_intermediate_50",
    "question_text_full": "Which of the following best defines ETL?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "3",
    "time": "3-00",
    "topic": "Data Engineering",
    "options": [
      "Extract, Transform, Load",
      "Explore, Train, Label",
      "Evaluate, Test, Learn",
      "Encode, Transfer, Learn"
    ],
    "correct_answers": [
      0
    ]
  },
  
  {
    "question_id": "ds_experienced_1",
    "question_text_full": "Which algorithm is used to find the maximum flow in a flow network?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Analysis",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Algorithms",
    "options": [
      "Ford-Fulkerson",
      "Kruskal",
      "Dijkstra",
      "Bellman-Ford"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_2",
    "question_text_full": "Fenwick Trees are also known as:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Analysis",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Data Structures",
    "options": [
      "Segment Trees",
      "Binary Indexed Trees",
      "AVL Trees",
      "Red-Black Trees"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_3",
    "question_text_full": "What data structure is most efficient for prefix matching in strings?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Analysis",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Data Structures",
    "options": [
      "Trie",
      "Heap",
      "Queue",
      "Graph"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_4",
    "question_text_full": "Bitmask DP is commonly used to solve:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Algorithms",
    "options": [
      "Graph traversal",
      "Subset problems",
      "Sorting algorithms",
      "String matching"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_5",
    "question_text_full": "Which data structure efficiently stores suffixes of a string for pattern matching?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Analysis",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Data Structures",
    "options": [
      "Trie",
      "Suffix Tree",
      "Heap",
      "Queue"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_6",
    "question_text_full": "Recursive Common Table Expressions (CTEs) are primarily used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "SQL",
    "options": [
      "Aggregation",
      "Hierarchical queries",
      "Filtering",
      "Sorting"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_7",
    "question_text_full": "Which of the following is a distributed computing framework?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Big Data & Distributed Systems",
    "options": [
      "Spark",
      "Pandas",
      "NumPy",
      "TensorFlow"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_8",
    "question_text_full": "Which technique helps optimize large-scale data processing jobs?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Big Data & Distributed Systems",
    "options": [
      "Caching intermediate data",
      "Increasing batch size infinitely",
      "Ignoring data skew",
      "Avoiding partitioning"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_9",
    "question_text_full": "Which architecture processes data as it arrives in real-time?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Big Data & Distributed Systems",
    "options": [
      "Batch processing",
      "Real-time stream processing",
      "Offline processing",
      "Static data processing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_10",
    "question_text_full": "Bloom Filters are used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Algorithms",
    "options": [
      "Exact membership testing",
      "Approximate membership testing",
      "Sorting data",
      "Graph traversal"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_11",
    "question_text_full": "What technique is commonly used in object detection?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Deep Learning",
    "options": [
      "CNNs",
      "RNNs",
      "K-Means",
      "Linear Regression"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_12",
    "question_text_full": "Attention mechanisms were first popularized in:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Deep Learning",
    "options": [
      "Transformer models",
      "CNNs",
      "SVMs",
      "Decision Trees"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_13",
    "question_text_full": "Explainable AI primarily focuses on:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "XAI",
    "options": [
      "Model accuracy",
      "Model interpretability",
      "Model compression",
      "Model speed"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_14",
    "question_text_full": "Multi-armed bandit algorithms are used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Reinforcement Learning",
    "options": [
      "Clustering",
      "Online decision making",
      "Regression",
      "Classification"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_15",
    "question_text_full": "Policy gradient methods are part of:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Reinforcement Learning",
    "options": [
      "Supervised learning",
      "Reinforcement learning",
      "Unsupervised learning",
      "Transfer learning"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_16",
    "question_text_full": "Neural Architecture Search automates:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Deep Learning",
    "options": [
      "Hyperparameter tuning",
      "Neural network design",
      "Data preprocessing",
      "Model deployment"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_17",
    "question_text_full": "Federated learning is designed to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Data Privacy",
    "options": [
      "Train models on centralized data",
      "Train models without sharing raw data",
      "Compress models",
      "Accelerate GPU training"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_18",
    "question_text_full": "Autoencoders are mainly used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Deep Learning",
    "options": [
      "Classification",
      "Dimensionality reduction",
      "Clustering",
      "Regression"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_19",
    "question_text_full": "Graph embeddings help to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Deep Learning",
    "options": [
      "Visualize high dimensional data",
      "Represent graph nodes in vector space",
      "Clean data",
      "Cluster data points"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_20",
    "question_text_full": "Multi-modal learning combines:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Deep Learning",
    "options": [
      "Multiple algorithms",
      "Multiple data types",
      "Multiple datasets",
      "Multiple loss functions"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_21",
    "question_text_full": "Which technique is suitable for detecting anomalies in time series?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Analysis",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Time Series",
    "options": [
      "ARIMA",
      "Isolation Forest",
      "KNN",
      "PCA"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_22",
    "question_text_full": "Convex optimization problems have:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Optimization",
    "options": [
      "Multiple local minima",
      "Single global minimum",
      "No minima",
      "Random minima"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_23",
    "question_text_full": "Few-shot learning aims to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Machine Learning",
    "options": [
      "Learn from large datasets",
      "Learn from few examples",
      "Learn unsupervised",
      "Learn reinforcement policies"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_24",
    "question_text_full": "Distributed training helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "MLOps",
    "options": [
      "Reduce training time by parallelization",
      "Increase model size infinitely",
      "Reduce accuracy",
      "Simplify hyperparameter tuning"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_25",
    "question_text_full": "Adversarial machine learning focuses on:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Data Security",
    "options": [
      "Defending against malicious inputs",
      "Improving model speed",
      "Reducing model size",
      "Data cleaning"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_26",
    "question_text_full": "Instrumental variables are used in causal inference to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Analysis",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Causal Inference",
    "options": [
      "Predict outcomes",
      "Control for confounding",
      "Increase model complexity",
      "Reduce data size"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_27",
    "question_text_full": "Design of Experiments (DOE) helps in:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Statistical Methods",
    "options": [
      "Reducing bias in experiments",
      "Increasing model size",
      "Visualizing data",
      "Deploying models"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_28",
    "question_text_full": "Spectral clustering is based on:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Analysis",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Clustering",
    "options": [
      "Graph Laplacian eigenvectors",
      "Euclidean distances only",
      "Decision trees",
      "Random sampling"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_29",
    "question_text_full": "GPT-like models are used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "NLP",
    "options": [
      "Natural Language Generation",
      "Clustering",
      "Regression",
      "Image classification"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_30",
    "question_text_full": "Knowledge graphs represent:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Knowledge Representation",
    "options": [
      "Tabular data",
      "Entities and their relationships",
      "Time series data",
      "Images"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_31",
    "question_text_full": "AutoML systems automate:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "AutoML",
    "options": [
      "Data cleaning only",
      "Model selection and tuning",
      "Feature engineering only",
      "Deployment only"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_32",
    "question_text_full": "Bayesian networks represent:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Probabilistic Models",
    "options": [
      "Neural networks",
      "Probabilistic dependencies",
      "Clustering results",
      "Time series trends"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_33",
    "question_text_full": "Differential privacy ensures:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Data Privacy",
    "options": [
      "Model interpretability",
      "Data anonymization and privacy",
      "Model compression",
      "Faster training"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_34",
    "question_text_full": "Neural symbolic reasoning combines:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Hybrid AI",
    "options": [
      "Neural networks and symbolic logic",
      "Regression and classification",
      "Clustering and dimensionality reduction",
      "Supervised and unsupervised learning"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_35",
    "question_text_full": "Counterfactual explanations provide:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "XAI",
    "options": [
      "Model predictions only",
      "Explanations by altering inputs to change output",
      "Data cleaning strategies",
      "Hyperparameter tuning methods"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_36",
    "question_text_full": "Bayesian optimization is useful for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Model Optimization",
    "options": [
      "Gradient-based training",
      "Hyperparameter tuning without derivatives",
      "Data augmentation",
      "Feature scaling"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_37",
    "question_text_full": "Flow-based models are a type of:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Generative Models",
    "options": [
      "Discriminative model",
      "Generative model",
      "Clustering algorithm",
      "Regression model"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_38",
    "question_text_full": "Optimization in high-dimensional spaces is challenging because of:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Optimization",
    "options": [
      "Curse of dimensionality",
      "Data sparsity",
      "Model overfitting",
      "All of the above"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_39",
    "question_text_full": "Complex Event Processing (CEP) is used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Big Data & Distributed Systems",
    "options": [
      "Analyze static datasets",
      "Detect patterns in real-time event streams",
      "Clean data",
      "Train models"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_40",
    "question_text_full": "Real-time fraud detection systems require:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "System Design",
    "options": [
      "Batch processing",
      "Low latency processing",
      "Static data",
      "Large memory only"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_41",
    "question_text_full": "Robustness in ML models refers to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "MLOps",
    "options": [
      "Model’s ability to handle noisy or adversarial data",
      "Model speed",
      "Model interpretability",
      "Model size"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_42",
    "question_text_full": "Data lineage in ML pipelines helps with:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "MLOps",
    "options": [
      "Tracking data origin and transformations",
      "Visualizing model accuracy",
      "Deploying models",
      "Hyperparameter tuning"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "ds_experienced_43",
    "question_text_full": "ML model governance ensures:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "MLOps",
    "options": [
      "Code readability",
      "Compliance and risk management",
      "Faster training",
      "Larger models"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_44",
    "question_text_full": "Federated analytics extends federated learning by:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Data Privacy",
    "options": [
      "Sharing raw data",
      "Computing analytics without centralizing data",
      "Increasing data size",
      "Reducing privacy"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_45",
    "question_text_full": "Graph signal processing focuses on:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Deep Learning",
    "options": [
      "Signals on regular grids",
      "Signals defined on graph nodes",
      "Image filtering",
      "Audio processing only"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_46",
    "question_text_full": "Sequence-to-sequence models are commonly used in:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "NLP",
    "options": [
      "Image classification",
      "Machine translation",
      "Clustering",
      "Regression"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_47",
    "question_text_full": "A feature store is designed to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "MLOps",
    "options": [
      "Store raw data only",
      "Centralize and serve ML features",
      "Train models",
      "Monitor deployments"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_48",
    "question_text_full": "Knowledge distillation transfers:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Deep Learning",
    "options": [
      "Features from one dataset to another",
      "Knowledge from a large model to a smaller model",
      "Data between databases",
      "Hyperparameters between models"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_49",
    "question_text_full": "CI/CD in ML pipelines automates:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "MLOps",
    "options": [
      "Data labeling",
      "Model building, testing, and deployment",
      "Data cleaning",
      "Feature engineering"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "ds_experienced_50",
    "question_text_full": "Algorithmic fairness aims to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Knowledge",
    "domain": "Data Science",
    "points": "5",
    "time": "5-00",
    "topic": "Data Ethics",
    "options": [
      "Increase model speed",
      "Reduce bias and ensure equitable outcomes",
      "Maximize accuracy only",
      "Simplify models"
    ],
    "correct_answers": [
      1
    ]
  }
]




class Command(BaseCommand):
    help = 'Import Data Science Questions'

    def handle(self, *args, **kwargs):
        for q in QUESTIONS:
            DataScienceQuestion.objects.update_or_create(
                question_id=q["question_id"],
                defaults=q
            )
        self.stdout.write(self.style.SUCCESS('Data Science questions imported!'))