from django.core.management.base import BaseCommand
from employer_app.models import TestingQuestion

QUESTIONS = [
   {
    "question_id": "testing_fresher_1",
    "question_text_full": "What is the primary purpose of Software Testing?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Software Testing Fundamentals",
    "options": [
      "Writing code",
      "Finding defects in software",
      "Designing databases",
      "Project management"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_2",
    "question_text_full": "What does SDLC stand for in software development?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "SDLC and STLC",
    "options": [
      "Software Deployment Lifecycle",
      "Software Development Life Cycle",
      "System Design Logic Cycle",
      "Software Debugging Life Cycle"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_3",
    "question_text_full": "Which phase of STLC involves creating test cases?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "SDLC and STLC",
    "options": [
      "Test Execution",
      "Test Planning",
      "Test Case Design",
      "Test Closure"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "testing_fresher_4",
    "question_text_full": "What is the difference between Verification and Validation?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Software Testing Fundamentals",
    "options": [
      "Verification checks if the product meets requirements, Validation checks if it meets user needs",
      "Verification is done after product release, Validation before release",
      "Verification involves coding, Validation involves documentation",
      "Verification is for hardware, Validation is for software"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_5",
    "question_text_full": "What is the main goal of Test Planning?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "SDLC and STLC",
    "options": [
      "To execute tests",
      "To define the scope and approach of testing",
      "To write code",
      "To deploy software"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_6",
    "question_text_full": "What is a Test Case?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Documentation",
    "options": [
      "A document specifying conditions to test software",
      "A bug report",
      "A software requirement",
      "A development methodology"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_7",
    "question_text_full": "During which phase of STLC are tests run on the software?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "SDLC and STLC",
    "options": [
      "Test Closure",
      "Test Execution",
      "Test Planning",
      "Test Design"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_8",
    "question_text_full": "What is the main purpose of Test Reporting?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Documentation",
    "options": [
      "To write code",
      "To report defects and summarize test results",
      "To design the system architecture",
      "To develop test cases"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_9",
    "question_text_full": "Which testing level focuses on testing individual components?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Levels",
    "options": [
      "Integration Testing",
      "System Testing",
      "Unit Testing",
      "Acceptance Testing"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "testing_fresher_10",
    "question_text_full": "What type of testing validates the software as a whole system?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Levels",
    "options": [
      "Unit Testing",
      "Integration Testing",
      "System Testing",
      "Sanity Testing"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "testing_fresher_11",
    "question_text_full": "What is the focus of Acceptance Testing (UAT)?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Levels",
    "options": [
      "Testing individual modules",
      "Checking software performance under load",
      "Validating software against user requirements",
      "Verifying code quality"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "testing_fresher_12",
    "question_text_full": "Which type of testing verifies the functionalities of the software?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Types",
    "options": [
      "Functional Testing",
      "Non-Functional Testing",
      "Performance Testing",
      "Security Testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_13",
    "question_text_full": "Non-functional testing focuses on which aspect?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Types",
    "options": [
      "Software functionality",
      "Performance and usability",
      "Bug fixing",
      "Test case writing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_14",
    "question_text_full": "Regression Testing is performed to ensure that?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Types",
    "options": [
      "New code breaks existing functionality",
      "Existing functionality still works after changes",
      "Software meets design specifications",
      "Code quality is improved"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_15",
    "question_text_full": "Smoke Testing is used to?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Types",
    "options": [
      "Test all possible scenarios",
      "Verify critical functionalities work after build",
      "Check for UI consistency",
      "Validate database integrity"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_16",
    "question_text_full": "Sanity Testing is mainly to?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Types",
    "options": [
      "Check detailed functionality",
      "Verify specific functionality after changes",
      "Test non-functional requirements",
      "Perform security audits"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_17",
    "question_text_full": "End-to-End (E2E) Testing checks?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Types",
    "options": [
      "Individual units in isolation",
      "Data flow and integration from start to finish",
      "Only the user interface",
      "Database performance"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_18",
    "question_text_full": "Which of the following is a Static Testing Technique?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Testing Methodologies",
    "options": [
      "Unit Testing",
      "Code Reviews",
      "Integration Testing",
      "Load Testing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_19",
    "question_text_full": "Dynamic Testing involves?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Testing Methodologies",
    "options": [
      "Checking documentation only",
      "Executing code to validate behavior",
      "Writing test plans",
      "Static code analysis"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_20",
    "question_text_full": "White-Box Testing focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Testing Methodologies",
    "options": [
      "Testing internal structures or code",
      "User interface validation",
      "Performance testing",
      "Usability testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_21",
    "question_text_full": "Black-Box Testing ignores?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Testing Methodologies",
    "options": [
      "User requirements",
      "Code structure",
      "Functional behavior",
      "Test cases"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_22",
    "question_text_full": "Gray-Box Testing is a combination of?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Testing Methodologies",
    "options": [
      "White-box and Black-box testing",
      "Regression and Smoke testing",
      "Unit and System testing",
      "Manual and Automated testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_23",
    "question_text_full": "Boundary Value Analysis is used to?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Design Techniques",
    "options": [
      "Test values at the edge of input domains",
      "Verify UI design",
      "Check database constraints",
      "Test error handling only"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_24",
    "question_text_full": "Equivalence Partitioning divides input data into?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Design Techniques",
    "options": [
      "Identical groups with expected similar behavior",
      "Random test cases",
      "Code modules",
      "Performance benchmarks"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_25",
    "question_text_full": "Decision Table Testing is used for?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Design Techniques",
    "options": [
      "Database testing",
      "Handling combinations of inputs and outputs",
      "UI validation",
      "Security testing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_26",
    "question_text_full": "State Transition Testing focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Design Techniques",
    "options": [
      "Testing software states and state changes",
      "API response time",
      "Database migration",
      "Load balancing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_27",
    "question_text_full": "Pattern Testing is related to?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Design Techniques",
    "options": [
      "Identifying test scenarios based on common patterns",
      "User feedback analysis",
      "Stress testing",
      "Compatibility testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_28",
    "question_text_full": "Orthogonal Array Testing helps to?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Design Techniques",
    "options": [
      "Reduce test cases while maintaining coverage",
      "Automate UI testing",
      "Manage test plans",
      "Perform security scans"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_29",
    "question_text_full": "Performance Testing evaluates?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Non-Functional Testing",
    "options": [
      "Software usability",
      "Speed, scalability, and responsiveness",
      "Code correctness",
      "Test coverage"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_30",
    "question_text_full": "Security Testing aims to?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Non-Functional Testing",
    "options": [
      "Identify vulnerabilities and threats",
      "Check UI consistency",
      "Verify database schemas",
      "Validate test cases"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_31",
    "question_text_full": "Usability Testing evaluates?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Non-Functional Testing",
    "options": [
      "User experience and interface ease",
      "Software performance",
      "Code quality",
      "Network latency"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_32",
    "question_text_full": "Compatibility Testing ensures?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Non-Functional Testing",
    "options": [
      "Software works across different environments",
      "Database normalization",
      "Code refactoring",
      "Regression fixes"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_33",
    "question_text_full": "Exploratory Testing is?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Exploratory Testing",
    "options": [
      "Scripted test execution",
      "Informal, simultaneous learning and testing",
      "Automated test execution",
      "Security audit"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_34",
    "question_text_full": "Test Management Tools help in?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Software Testing Tools",
    "options": [
      "Writing code",
      "Planning, executing, and tracking testing activities",
      "Network monitoring",
      "Database design"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_35",
    "question_text_full": "Selenium is used for?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Software Testing Tools",
    "options": [
      "Manual testing",
      "Automated web application testing",
      "Performance testing",
      "Security testing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_36",
    "question_text_full": "Apache JMeter is a tool for?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Software Testing Tools",
    "options": [
      "Unit testing",
      "Load and performance testing",
      "Code review",
      "Database testing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_37",
    "question_text_full": "Postman is primarily used for?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Software Testing Tools",
    "options": [
      "API testing",
      "UI automation",
      "Database migration",
      "Performance testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_38",
    "question_text_full": "Jenkins is a tool for?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Software Testing Tools",
    "options": [
      "Continuous Integration and Delivery (CI/CD)",
      "Manual testing",
      "Test case design",
      "Security scanning"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_39",
    "question_text_full": "Allure is used to?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Software Testing Tools",
    "options": [
      "Manage test cases",
      "Generate test reports",
      "Automate testing",
      "Write test scripts"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_40",
    "question_text_full": "Cucumber supports which testing methodology?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Software Testing Tools",
    "options": [
      "Manual Testing",
      "Behavior-Driven Development (BDD)",
      "Load Testing",
      "Security Testing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_41",
    "question_text_full": "Shift-Left Testing means?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Trends",
    "options": [
      "Testing is done earlier in the development lifecycle",
      "Testing is done after deployment",
      "Testing only UI components",
      "Automated testing only"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_42",
    "question_text_full": "Cloud Testing involves?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Trends",
    "options": [
      "Testing software on cloud platforms",
      "Testing network hardware",
      "Manual test case execution",
      "Database optimization"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_43",
    "question_text_full": "Appium is used for?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Software Testing Tools",
    "options": [
      "Mobile application automation testing",
      "Security testing",
      "API testing",
      "Performance testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_44",
    "question_text_full": "AI-assisted Testing uses?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Trends",
    "options": [
      "Artificial intelligence to improve testing efficiency",
      "Manual test case design",
      "Code debugging",
      "Load balancing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_45",
    "question_text_full": "Codeless Automation Tools help testers by?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Trends",
    "options": [
      "Writing code manually",
      "Enabling test creation without programming knowledge",
      "Automating database tasks",
      "Managing defects"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_fresher_46",
    "question_text_full": "IoT Testing focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Trends",
    "options": [
      "Testing internet-connected devices",
      "UI testing",
      "Manual regression testing",
      "Database migration"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_47",
    "question_text_full": "Blockchain Testing is concerned with?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Trends",
    "options": [
      "Validating transactions and smart contracts",
      "UI testing",
      "API performance",
      "Network configuration"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_48",
    "question_text_full": "Big Data Testing involves?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Trends",
    "options": [
      "Validating large datasets and data processing systems",
      "Security testing",
      "Mobile app testing",
      "Unit testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_49",
    "question_text_full": "Infrastructure as Code (IaC) Testing involves?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Trends",
    "options": [
      "Testing infrastructure configurations via code",
      "Manual hardware checks",
      "UI testing",
      "Performance testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_fresher_50",
    "question_text_full": "What is the key benefit of Test Reporting?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Documentation",
    "options": [
      "Helps stakeholders understand test outcomes",
      "Automates bug fixes",
      "Writes test cases automatically",
      "Deploys software"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_1",
    "question_text_full": "What is the main goal of advanced test case design techniques?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation Frameworks",
    "options": [
      "Automate deployment",
      "Increase test coverage with fewer test cases",
      "Write user manuals",
      "Manage project timelines"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_2",
    "question_text_full": "What does a test automation framework primarily provide?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation Frameworks",
    "options": [
      "Code review guidelines",
      "Reusable libraries and test execution structure",
      "Database schema",
      "Network monitoring"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_3",
    "question_text_full": "REST and SOAP are types of what testing target?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "API Testing",
    "options": [
      "UI components",
      "APIs",
      "Databases",
      "Operating systems"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_4",
    "question_text_full": "SQL query testing primarily validates what?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Database Testing",
    "options": [
      "User interface flow",
      "Data accuracy and integrity",
      "API response time",
      "Security vulnerabilities"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_5",
    "question_text_full": "Data-driven testing allows testers to?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Automation",
    "options": [
      "Write tests based on hardcoded data",
      "Run the same tests with multiple sets of data",
      "Test only user interfaces",
      "Deploy software faster"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_6",
    "question_text_full": "Keyword-driven testing separates test design from?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Automation",
    "options": [
      "Code development",
      "Test data management",
      "Test execution logic",
      "UI design"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "testing_intermediate_7",
    "question_text_full": "What best describes hybrid testing frameworks?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation Frameworks",
    "options": [
      "Combining manual and automated tests",
      "Merging data-driven and keyword-driven approaches",
      "Using only keyword-driven tests",
      "Avoiding automation altogether"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_8",
    "question_text_full": "What is essential in test environment setup?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Environment Management",
    "options": [
      "Installing project management tools",
      "Configuring hardware, software, and network similar to production",
      "Writing test cases",
      "Automating API tests"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_9",
    "question_text_full": "CI/CD pipelines help in?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "CI/CD & DevOps",
    "options": [
      "Increasing manual testing",
      "Automating build, test, and deployment processes",
      "Designing database schemas",
      "Writing user stories"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_10",
    "question_text_full": "Selenium WebDriver is primarily used for?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation Tools",
    "options": [
      "Automating mobile testing",
      "Automating web browsers",
      "Load testing",
      "Security scanning"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_11",
    "question_text_full": "Mobile app testing strategies often include?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Mobile Testing",
    "options": [
      "Code debugging only",
      "Device fragmentation and network condition testing",
      "Database indexing",
      "UI mockup creation"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_12",
    "question_text_full": "Cross-browser testing ensures that?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Compatibility Testing",
    "options": [
      "Software runs well on multiple web browsers",
      "APIs respond correctly",
      "Databases are normalized",
      "Test cases are properly documented"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_13",
    "question_text_full": "Performance testing using JMeter primarily measures?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Performance Testing",
    "options": [
      "UI responsiveness",
      "Load handling and response times",
      "Security vulnerabilities",
      "Code quality"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_14",
    "question_text_full": "OWASP Top 10 focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Security Testing",
    "options": [
      "Common security vulnerabilities",
      "UI testing methods",
      "Test case writing",
      "Performance optimization"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_15",
    "question_text_full": "Penetration testing aims to?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Security Testing",
    "options": [
      "Validate database schema",
      "Identify exploitable security weaknesses",
      "Automate UI testing",
      "Monitor server uptime"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_16",
    "question_text_full": "Automated UI testing best practices recommend?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation",
    "options": [
      "Testing only backend components",
      "Using stable locators and modular scripts",
      "Writing tests without planning",
      "Ignoring test failures"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_17",
    "question_text_full": "Test data management involves?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Data Management",
    "options": [
      "Designing user interfaces",
      "Creating and maintaining data for testing purposes",
      "Writing deployment scripts",
      "Documenting bugs"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_18",
    "question_text_full": "Code coverage metrics help to measure?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Testing Metrics",
    "options": [
      "The amount of code executed during testing",
      "The number of users of an application",
      "Deployment frequency",
      "Software licensing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_19",
    "question_text_full": "Mocking in tests is used to?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Testing Concepts",
    "options": [
      "Simulate external dependencies",
      "Automate UI interactions",
      "Test database schemas",
      "Create test documentation"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_20",
    "question_text_full": "API contract testing validates?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "API Testing",
    "options": [
      "Code quality",
      "Agreement between API providers and consumers",
      "User interface consistency",
      "Performance under load"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_21",
    "question_text_full": "Behavior-Driven Development (BDD) uses?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Agile Testing",
    "options": [
      "Only manual tests",
      "Natural language specifications to guide tests",
      "Database triggers",
      "Static code analysis"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_22",
    "question_text_full": "Test orchestration tools help in?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation",
    "options": [
      "Scheduling and managing test executions across multiple environments",
      "Writing source code",
      "Configuring databases",
      "Creating UI mockups"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_23",
    "question_text_full": "Debugging techniques focus on?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Debugging",
    "options": [
      "Finding root causes of defects",
      "Writing test plans",
      "Automating deployments",
      "Documenting requirements"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_24",
    "question_text_full": "Exception handling testing verifies?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Exception Handling",
    "options": [
      "User interface alignment",
      "Proper system response to unexpected inputs or errors",
      "API load handling",
      "Database backup processes"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_25",
    "question_text_full": "Why should testers learn Git?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Management",
    "options": [
      "To write automation scripts",
      "To version control test artifacts and collaborate",
      "To design UI",
      "To monitor server logs"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_26",
    "question_text_full": "Risk-based testing prioritizes?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Strategy",
    "options": [
      "Tests with highest impact and likelihood of failure",
      "Random test cases",
      "UI testing only",
      "Performance testing only"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_27",
    "question_text_full": "Database testing focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Database Testing",
    "options": [
      "Data integrity, consistency, and query validation",
      "Frontend usability",
      "API contract compliance",
      "Logging system errors"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_28",
    "question_text_full": "Integration testing in microservices verifies?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Microservices Testing",
    "options": [
      "Single module functionality",
      "Interactions between multiple microservices",
      "Network latency",
      "UI layout"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_29",
    "question_text_full": "Service virtualization is used to?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Environment Management",
    "options": [
      "Simulate unavailable or costly services during testing",
      "Write test cases faster",
      "Deploy applications to cloud",
      "Monitor CPU usage"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_30",
    "question_text_full": "Automated accessibility testing checks?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Specialized Testing",
    "options": [
      "Software security",
      "Compliance with accessibility standards for users with disabilities",
      "Performance metrics",
      "Database integrity"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_31",
    "question_text_full": "Parallel testing aims to?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Automation",
    "options": [
      "Test multiple features sequentially",
      "Run multiple tests simultaneously to reduce testing time",
      "Automate deployment",
      "Verify database backups"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_32",
    "question_text_full": "Cloud-based testing solutions enable?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud Testing",
    "options": [
      "Testing on scalable and diverse environments without hardware investment",
      "Manual test execution only",
      "Writing unit tests",
      "Server hardware upgrades"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_33",
    "question_text_full": "Docker in testing is used for?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "CI/CD & DevOps",
    "options": [
      "Containerizing applications for consistent test environments",
      "Writing test scripts",
      "Automating performance tests",
      "Security scanning"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_34",
    "question_text_full": "DevOps encourages test automation?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "CI/CD & DevOps",
    "options": [
      "Only after production deployment",
      "Early and continuous testing throughout development",
      "Without version control",
      "Ignoring test failures"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_intermediate_35",
    "question_text_full": "Logging in test automation helps?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation",
    "options": [
      "Capture execution details for troubleshooting and analysis",
      "Deploy software",
      "Write test cases",
      "Design UI"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_36",
    "question_text_full": "Newman is used with Postman to?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "API Testing",
    "options": [
      "Run API tests from command line in automated pipelines",
      "Automate UI tests",
      "Monitor network traffic",
      "Deploy code"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_37",
    "question_text_full": "GraphQL API testing primarily involves?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "API Testing",
    "options": [
      "Testing query and mutation responses",
      "Database normalization",
      "UI load testing",
      "Security audits"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_38",
    "question_text_full": "Pact is a tool for?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "API Testing",
    "options": [
      "Contract testing between service providers and consumers",
      "Performance testing",
      "UI automation",
      "Security scanning"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_39",
    "question_text_full": "Static code analysis tools check?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Code Quality",
    "options": [
      "Code quality and potential errors without executing code",
      "Load handling",
      "Database indexing",
      "API contracts"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_40",
    "question_text_full": "Load testing evaluates?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Performance Testing",
    "options": [
      "Application behavior under expected user loads",
      "Code syntax",
      "UI element responsiveness",
      "Security compliance"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_41",
    "question_text_full": "Chaos engineering helps to?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Concepts",
    "options": [
      "Test system resilience by injecting failures",
      "Automate deployments",
      "Write test plans",
      "Monitor UI consistency"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_42",
    "question_text_full": "Flaky tests are problematic because?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation",
    "options": [
      "They produce inconsistent results, leading to unreliable test suites",
      "They never fail",
      "They increase deployment speed",
      "They improve test coverage"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_43",
    "question_text_full": "Test reporting tools assist in?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Reporting",
    "options": [
      "Tracking test results and metrics for stakeholders",
      "Writing source code",
      "Managing cloud infrastructure",
      "Designing databases"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_44",
    "question_text_full": "Visual testing is used to?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation",
    "options": [
      "Compare UI screenshots for visual differences",
      "Automate API testing",
      "Check database integrity",
      "Analyze server logs"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_45",
    "question_text_full": "AI-assisted test automation improves?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Concepts",
    "options": [
      "Efficiency by predicting test cases and detecting anomalies",
      "Manual test writing",
      "Database backups",
      "Network configuration"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_46",
    "question_text_full": "SAST tools analyze?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Security Testing",
    "options": [
      "Source code for security vulnerabilities before execution",
      "Network traffic",
      "UI responsiveness",
      "API contracts"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_47",
    "question_text_full": "Blockchain testing focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Concepts",
    "options": [
      "Verifying smart contract logic and transaction integrity",
      "UI accessibility",
      "Database indexing",
      "Load testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_48",
    "question_text_full": "IoT device testing challenges include?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Concepts",
    "options": [
      "Handling diverse hardware and network conditions",
      "UI automation only",
      "API contract testing",
      "Database normalization"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_49",
    "question_text_full": "Big data testing validates?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Emerging Testing Concepts",
    "options": [
      "Large volume data accuracy and processing workflows",
      "Mobile app UI",
      "API response time",
      "Security vulnerabilities"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_intermediate_50",
    "question_text_full": "Infrastructure testing with Terraform focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "CI/CD & DevOps",
    "options": [
      "Validating infrastructure as code deployments",
      "Writing test cases",
      "UI testing",
      "Performance tuning"
    ],
    "correct_answers": [
      0
    ]
  },
  
  {
    "question_id": "testing_experienced_1",
    "question_text_full": "What is the primary challenge when scaling a test automation framework?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Framework Scalability",
    "options": [
      "Increasing manual test cases",
      "Managing maintainability and reusability of test scripts",
      "Writing deployment scripts",
      "Designing UI mockups"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_experienced_2",
    "question_text_full": "GraphQL and gRPC are primarily used for testing which type of interfaces?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "API Testing",
    "options": [
      "File systems",
      "APIs",
      "Databases",
      "Network protocols"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_experienced_3",
    "question_text_full": "Mutation testing is used to assess what aspect of a test suite?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Testing Methodologies",
    "options": [
      "Code performance",
      "Effectiveness in detecting faults",
      "UI responsiveness",
      "Security compliance"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_experienced_4",
    "question_text_full": "Bottleneck analysis in performance engineering focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Performance Engineering",
    "options": [
      "Identifying system components limiting throughput",
      "Database indexing",
      "UI design improvements",
      "Test data generation"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_5",
    "question_text_full": "Chaos engineering is best described as?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Testing Methodologies",
    "options": [
      "Automated UI testing",
      "Injecting failures to test system resilience",
      "Writing test cases faster",
      "Monitoring server uptime"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_experienced_6",
    "question_text_full": "Advanced penetration testing aims to?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Security Testing",
    "options": [
      "Identify complex security vulnerabilities",
      "Optimize test automation scripts",
      "Improve database performance",
      "Automate UI validation"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_7",
    "question_text_full": "AI/ML-based predictive analytics in defect detection helps to?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "AI in Testing",
    "options": [
      "Automatically fix bugs",
      "Predict potential defect-prone areas",
      "Write manual test cases",
      "Perform UI testing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_experienced_8",
    "question_text_full": "Visual regression testing with computer vision is primarily used for?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation",
    "options": [
      "Detecting visual changes in UI over time",
      "API performance testing",
      "Security vulnerability scanning",
      "Database consistency checks"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_9",
    "question_text_full": "Consumer-driven contract testing ensures?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "API Testing",
    "options": [
      "Database integrity",
      "API compatibility between services",
      "UI responsiveness",
      "Load balancing"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_experienced_10",
    "question_text_full": "Kubernetes testing often involves?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud-Native Testing",
    "options": [
      "Testing container orchestration and deployments",
      "UI automation",
      "Manual regression testing",
      "Network cable testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_11",
    "question_text_full": "Service mesh testing in cloud-native apps mainly verifies?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud-Native Testing",
    "options": [
      "API gateway functionality",
      "Inter-service communication and security",
      "Database replication",
      "Manual test execution"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_experienced_12",
    "question_text_full": "Test data masking is used to?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Data Management",
    "options": [
      "Hide sensitive data during testing",
      "Increase test execution speed",
      "Write UI scripts",
      "Deploy applications"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_13",
    "question_text_full": "Continuous testing in DevSecOps helps to?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "DevOps & Security",
    "options": [
      "Automate only UI tests",
      "Integrate security testing into CI/CD pipelines",
      "Remove performance testing",
      "Write user documentation"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_experienced_14",
    "question_text_full": "Infrastructure as Code (IaC) testing validates?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "DevOps & Cloud",
    "options": [
      "Manual test case writing",
      "Correctness of automated infrastructure deployments",
      "API contract",
      "UI layout"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_experienced_15",
    "question_text_full": "Blockchain smart contract testing focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Specialized Testing",
    "options": [
      "UI responsiveness",
      "Correctness and security of contract code",
      "Database indexing",
      "API load handling"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_experienced_16",
    "question_text_full": "Automated accessibility testing at scale ensures?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Specialized Testing",
    "options": [
      "Compliance with accessibility standards across large apps",
      "Faster database queries",
      "UI color scheme testing",
      "API performance"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_17",
    "question_text_full": "Edge computing testing requires focus on?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Specialized Testing",
    "options": [
      "Network latency and device heterogeneity",
      "Database schema design",
      "UI mockups",
      "Security token testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_18",
    "question_text_full": "Big data pipeline testing mainly verifies?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Big Data Testing",
    "options": [
      "Data accuracy and processing correctness at scale",
      "UI responsiveness",
      "API documentation",
      "Manual test coverage"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_19",
    "question_text_full": "Event-driven architecture testing focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Architecture Testing",
    "options": [
      "Validating event flows and processing correctness",
      "UI responsiveness",
      "Database normalization",
      "Static code analysis"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_20",
    "question_text_full": "AI-assisted script generation in test automation helps?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "AI in Testing",
    "options": [
      "Write tests faster by auto-generating scripts",
      "Perform manual exploratory testing",
      "Design test environments",
      "Monitor server logs"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_21",
    "question_text_full": "Self-healing test automation frameworks are designed to?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation",
    "options": [
      "Automatically fix broken test scripts",
      "Write manual test cases",
      "Deploy infrastructure",
      "Perform security audits"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_22",
    "question_text_full": "Parallel test execution in the cloud aims to?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud Testing",
    "options": [
      "Run multiple tests simultaneously for faster feedback",
      "Increase manual testing",
      "Simplify UI design",
      "Write test plans"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_23",
    "question_text_full": "Observability tools assist in?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Reporting",
    "options": [
      "Root cause analysis by monitoring logs and metrics",
      "Writing test cases",
      "Automating deployment",
      "UI design"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_24",
    "question_text_full": "Contract-first API development prioritizes?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "API Testing",
    "options": [
      "Writing UI scripts first",
      "Defining API contracts before implementation",
      "Database backup",
      "Security testing only"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "testing_experienced_25",
    "question_text_full": "Mutation analysis helps in?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Testing Methodologies",
    "options": [
      "Measuring test suite fault detection power",
      "Increasing manual testing",
      "Writing deployment scripts",
      "UI testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_26",
    "question_text_full": "Performance testing in serverless architectures focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Architecture Testing",
    "options": [
      "Cold start latency and scalability",
      "Database indexing",
      "UI layout",
      "Manual test case writing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_27",
    "question_text_full": "SAST and DAST tools differ in that?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Security Testing",
    "options": [
      "SAST scans source code, DAST scans running apps",
      "Both scan databases",
      "SAST is manual, DAST is automated",
      "Both perform UI testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_28",
    "question_text_full": "Automated risk analysis in testing helps to?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Strategy",
    "options": [
      "Identify and prioritize testing based on risk impact",
      "Write test scripts manually",
      "Deploy infrastructure",
      "Perform UI automation only"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_29",
    "question_text_full": "Multi-tenancy testing in SaaS ensures?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "SaaS Testing",
    "options": [
      "Data isolation and access control between tenants",
      "Faster UI load times",
      "API contract compliance",
      "Network configuration"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_30",
    "question_text_full": "Data consistency testing in CQRS systems verifies?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Architecture Testing",
    "options": [
      "Synchronization between command and query models",
      "UI responsiveness",
      "Static code quality",
      "Security tokens"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_31",
    "question_text_full": "Continuous monitoring in production helps?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Observability",
    "options": [
      "Detect issues and alert teams in real-time",
      "Write test cases",
      "Automate UI testing",
      "Deploy code"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_32",
    "question_text_full": "Advanced mocking techniques in testing enable?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Test Automation",
    "options": [
      "Simulating complex dependencies and behaviors",
      "Writing manual test scripts",
      "Designing databases",
      "Network load testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_33",
    "question_text_full": "AI-powered test case prioritization aims to?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "AI in Testing",
    "options": [
      "Order test cases to maximize defect detection efficiency",
      "Increase test execution time",
      "Automate database backups",
      "Design UI mockups"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_34",
    "question_text_full": "Automated compliance testing helps organizations?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Compliance Testing",
    "options": [
      "Ensure adherence to regulations via automated checks",
      "Write deployment scripts",
      "Increase manual testing",
      "Design network topologies"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_35",
    "question_text_full": "Testing machine learning models involves?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "AI in Testing",
    "options": [
      "Validating data quality and model predictions",
      "UI responsiveness",
      "Static code analysis",
      "API load testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_36",
    "question_text_full": "Infrastructure orchestration tools like Terraform help in?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "DevOps & Cloud",
    "options": [
      "Automating test environment provisioning",
      "Writing manual test cases",
      "Designing UI",
      "Security scanning"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_37",
    "question_text_full": "GraphQL query complexity testing aims to?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "API Testing",
    "options": [
      "Prevent expensive queries affecting performance",
      "Validate UI colors",
      "Automate deployment",
      "Backup databases"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_38",
    "question_text_full": "OAuth testing primarily verifies?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Security Testing",
    "options": [
      "Authentication and authorization mechanisms",
      "UI responsiveness",
      "Database normalization",
      "API response speed"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_39",
    "question_text_full": "Chaos testing improves?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Testing Methodologies",
    "options": [
      "System resilience under unexpected failures",
      "Manual test writing",
      "UI design",
      "Database indexing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_40",
    "question_text_full": "API gateway testing includes?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "API Testing",
    "options": [
      "Validating rate limiting and routing",
      "Manual regression testing",
      "Database schema design",
      "UI mockups"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_41",
    "question_text_full": "Multi-cloud deployment testing focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud Testing",
    "options": [
      "Ensuring application compatibility across cloud providers",
      "Writing UI scripts",
      "Database tuning",
      "Security token validation"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_42",
    "question_text_full": "Real User Monitoring (RUM) collects?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Observability",
    "options": [
      "Data from actual users to analyze performance and errors",
      "Static code metrics",
      "API contracts",
      "Database snapshots"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_43",
    "question_text_full": "Predictive quality insights use?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "AI in Testing",
    "options": [
      "Advanced analytics to forecast defect trends",
      "Manual test planning",
      "UI color testing",
      "Database replication"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_44",
    "question_text_full": "Event-driven architecture testing validates?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Architecture Testing",
    "options": [
      "Message broker reliability and event flow correctness",
      "UI responsiveness",
      "API documentation",
      "Static code analysis"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_45",
    "question_text_full": "Behavioral analytics in testing helps?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "AI in Testing",
    "options": [
      "Understand user interaction patterns and anomalies",
      "Write deployment scripts",
      "Automate database backups",
      "Design UI mockups"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_46",
    "question_text_full": "Automated code review tools assist in?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Code Quality",
    "options": [
      "Identifying security and style issues in code automatically",
      "Writing manual test scripts",
      "Network monitoring",
      "UI testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_47",
    "question_text_full": "GDPR compliance testing ensures?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Compliance Testing",
    "options": [
      "Proper handling and protection of personal data",
      "UI responsiveness",
      "Database indexing",
      "API rate limiting"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_48",
    "question_text_full": "Container security testing focuses on?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Security Testing",
    "options": [
      "Vulnerability scanning and secure configurations of containers",
      "UI automation",
      "Manual test execution",
      "API contract validation"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_49",
    "question_text_full": "Hybrid cloud environment testing verifies?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud Testing",
    "options": [
      "Seamless operation across on-premises and cloud resources",
      "UI responsiveness",
      "Database schema design",
      "Security token testing"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "testing_experienced_50",
    "question_text_full": "Micro-frontend architecture testing involves?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "Software Testing",
    "points": "2",
    "time": "2-00",
    "topic": "Advanced Architecture Testing",
    "options": [
      "End-to-end testing of independently deployable frontend modules",
      "Backend API load testing",
      "Database normalization",
      "Manual regression tests"
    ],
    "correct_answers": [
      0
    ]
  }


]

class Command(BaseCommand):
    help = 'Import Testing Questions'

    def handle(self, *args, **kwargs):
        for q in QUESTIONS:
            TestingQuestion.objects.update_or_create(
                question_id=q["question_id"],
                defaults=q
            )
        self.stdout.write(self.style.SUCCESS('Testing questions imported!'))