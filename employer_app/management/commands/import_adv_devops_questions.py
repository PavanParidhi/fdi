from django.core.management.base import BaseCommand
from employer_app.models import AdvancedDevOpsQuestion

QUESTIONS = [
  {
    "question_id": "devops_fresher_01",
    "question_text_full": "What is the primary purpose of Bash shell scripting in DevOps?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Bash Scripting",
    "options": [
      "Writing application backend code",
      "Automating repetitive tasks and commands",
      "Managing container orchestration",
      "Designing user interfaces"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_fresher_02",
    "question_text_full": "Which scripting method is best suited for automating file handling in Linux environments?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Bash Scripting",
    "options": [
      "JavaScript scripting",
      "Writing shell (Bash) scripts",
      "Manual file copying",
      "Using PowerShell scripts"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_fresher_03",
    "question_text_full": "In Python scripting, which module or function is commonly used for reading and writing files?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Python Scripting",
    "options": [
      "open",
      "fileinput",
      "os",
      "sys"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_04",
    "question_text_full": "Which scripting language is frequently used for parsing logs and text manipulation in DevOps?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Scripting Languages",
    "options": [
      "Perl",
      "Ruby",
      "Java",
      "C++"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_05",
    "question_text_full": "What is a common use case for scripting in deployment automation?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Deployment Automation",
    "options": [
      "Creating GUI applications",
      "Writing static website content",
      "Automating manual deployment steps",
      "Managing database schema migrations manually"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_fresher_06",
    "question_text_full": "Regular expressions in log parsing are mainly used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Regular Expressions",
    "options": [
      "Create user accounts",
      "Extract and match specific text patterns",
      "Compile code",
      "Visualize data"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_fresher_07",
    "question_text_full": "Which data formats are commonly manipulated in DevOps scripts?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Data Formats",
    "options": [
      "CSV and Excel only",
      "PDF and DOC",
      "JSON and XML",
      "HTML and CSS"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_fresher_08",
    "question_text_full": "What Python library is widely used for automating REST API calls?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Python Libraries",
    "options": [
      "flask",
      "requests",
      "tornado",
      "urllib3"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_fresher_09",
    "question_text_full": "What is the main purpose of writing cron jobs in DevOps?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Cron Jobs",
    "options": [
      "To deploy containers",
      "To run web servers",
      "To schedule recurring tasks automatically",
      "To monitor network traffic"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_fresher_10",
    "question_text_full": "Which type of scripts can help monitor CPU and memory usage on a system?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "System Monitoring",
    "options": [
      "CSS scripts",
      "Java GUI scripts",
      "HTML scripts",
      "Shell scripts using commands like top and ps"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_fresher_11",
    "question_text_full": "What command is commonly automated to change file permissions in Linux?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Linux Commands",
    "options": [
      "chown",
      "chmod",
      "ls",
      "cp"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_fresher_12",
    "question_text_full": "Which scripting language is typically used for automating database backups?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Scripting Languages",
    "options": [
      "Python or Shell scripting",
      "JavaScript",
      "Ruby",
      "C#"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_13",
    "question_text_full": "Environment variables in scripts are mainly used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Environment Variables",
    "options": [
      "Store configuration and secrets securely",
      "Format output text",
      "Create user accounts",
      "Compile source code"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_14",
    "question_text_full": "Which protocol is commonly scripted for uploading and downloading files in DevOps automation?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Network Protocols",
    "options": [
      "FTP/SFTP",
      "HTTP",
      "SMTP",
      "TCP"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_15",
    "question_text_full": "Automated testing scripts primarily help in:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Automated Testing",
    "options": [
      "Designing UI components",
      "Validating script functionality and behavior",
      "Creating database tables",
      "Writing documentation"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_fresher_16",
    "question_text_full": "Which Git operation is used to integrate changes from different branches?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Git",
    "options": [
      "push",
      "merge",
      "commit",
      "pull"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_fresher_17",
    "question_text_full": "Automating Git operations using shell commands typically involves:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Git Automation",
    "options": [
      "Writing custom shell scripts for commits and pushes",
      "Using GUI tools only",
      "Manually typing commands each time",
      "Using JavaScript commands"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_18",
    "question_text_full": "Jenkins pipelines are mainly used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Jenkins",
    "options": [
      "Automating build and deployment workflows",
      "Monitoring network traffic",
      "Managing containers",
      "Scheduling cron jobs"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_19",
    "question_text_full": "Dockerfiles are used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Docker",
    "options": [
      "Create container images",
      "Write application code",
      "Manage Kubernetes clusters",
      "Monitor server logs"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_20",
    "question_text_full": "Which scripting task is important for Docker container automation?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Docker Automation",
    "options": [
      "Building and tagging images automatically",
      "Writing website CSS",
      "Configuring firewall rules manually",
      "Installing desktop applications"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_21",
    "question_text_full": "Kubernetes YAML configs define:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Kubernetes",
    "options": [
      "Network routes",
      "Container orchestration resources and deployments",
      "User accounts",
      "Database schemas"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_fresher_22",
    "question_text_full": "Helm charts are used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Helm",
    "options": [
      "Manage Kubernetes application packages",
      "Write shell scripts",
      "Monitor CPU usage",
      "Manage Git repositories"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_23",
    "question_text_full": "Terraform is primarily used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Terraform",
    "options": [
      "Automating infrastructure provisioning",
      "Writing frontend code",
      "Building container images",
      "Scheduling cron jobs"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_24",
    "question_text_full": "Ansible playbooks are written to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Ansible",
    "options": [
      "Automate configuration management tasks",
      "Create virtual machines manually",
      "Write Python applications",
      "Monitor web traffic"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_25",
    "question_text_full": "Custom scripts in Ansible automation help to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Ansible Automation",
    "options": [
      "Extend functionality and handle complex tasks",
      "Manage UI design",
      "Write documentation",
      "Run database queries manually"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_26",
    "question_text_full": "Bash scripts monitoring Docker containers typically use:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Docker Monitoring",
    "options": [
      "Docker CLI commands to check container status",
      "SQL queries",
      "HTML scripts",
      "Java methods"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_27",
    "question_text_full": "Which Linux commands are often used for system monitoring?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Linux Commands",
    "options": [
      "top, ps, netstat",
      "git, curl, wget",
      "chmod, chown, ls",
      "mv, cp, rm"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_28",
    "question_text_full": "Log rotation scripts are essential to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Log Management",
    "options": [
      "Manage disk space by archiving old logs",
      "Schedule deployments",
      "Compile code",
      "Monitor user activity"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_29",
    "question_text_full": "SSL certificate renewal automation helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "SSL/TLS",
    "options": [
      "Automatically renew certificates before expiry",
      "Create database backups",
      "Monitor CPU load",
      "Build container images"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_30",
    "question_text_full": "Continuous deployment trigger scripts are designed to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "CI/CD",
    "options": [
      "Automatically deploy new builds after successful tests",
      "Monitor network latency",
      "Manage user permissions",
      "Writing application logic"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_31",
    "question_text_full": "AWS CLI scripts can automate tasks like:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "AWS",
    "options": [
      "Managing EC2 instances and S3 buckets",
      "Writing frontend code",
      "Compiling Java programs",
      "Scheduling cron jobs"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_32",
    "question_text_full": "Azure CLI scripting is mainly used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Azure",
    "options": [
      "Managing Azure cloud resources programmatically",
      "Building Docker images",
      "Writing Python applications",
      "Automating database queries"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_33",
    "question_text_full": "GCP command-line tools help automate:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "GCP",
    "options": [
      "Cloud resource management",
      "Linux system updates",
      "Website development",
      "Running local scripts only"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_34",
    "question_text_full": "GitHub Actions workflows are written in:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "GitHub Actions",
    "options": [
      "YAML",
      "JSON",
      "XML",
      "HTML"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_35",
    "question_text_full": "GitLab CI/CD pipelines are used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "GitLab CI/CD",
    "options": [
      "Automating testing, building, and deployment",
      "Writing frontend scripts",
      "Managing firewall settings",
      "Monitoring server uptime"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_36",
    "question_text_full": "AWS Lambda deployments can be automated using:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Serverless",
    "options": [
      "AWS CLI and scripting",
      "Manual UI only",
      "Dockerfiles",
      "HTML forms"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_37",
    "question_text_full": "Cloud-init scripts are used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud-init",
    "options": [
      "Bootstrapping cloud instances during startup",
      "Writing Kubernetes YAML files",
      "Managing Git branches",
      "Scheduling cron jobs"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_38",
    "question_text_full": "Kubernetes rolling updates are automated to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Kubernetes",
    "options": [
      "Deploy new versions without downtime",
      "Create user accounts",
      "Schedule backups",
      "Monitor disk usage"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_39",
    "question_text_full": "Prometheus Alertmanager API scripting helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Prometheus",
    "options": [
      "Manage and send alerts based on monitoring data",
      "Automate container builds",
      "Writing Python applications",
      "Schedule cron jobs"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_40",
    "question_text_full": "Monitoring dashboards can be created with scripts to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Monitoring",
    "options": [
      "Visualize system and application metrics",
      "Write Dockerfiles",
      "Manage Git repositories",
      "Automate SSL renewals"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_41",
    "question_text_full": "Which command is used to find disk usage by directory?",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Linux Commands",
    "options": [
      "du",
      "ls",
      "cp",
      "mv"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_42",
    "question_text_full": "To check if a service is running and restart if not, you would script using:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Systemd/Services",
    "options": [
      "systemctl or service commands",
      "git commands",
      "docker commands",
      "npm commands"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_43",
    "question_text_full": "Backing up files older than a certain date requires scripting with:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Linux Commands",
    "options": [
      "find and tar commands",
      "ping commands",
      "curl commands",
      "ssh commands"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_44",
    "question_text_full": "Parsing CSV logs and summarizing data is typically done using:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Python Libraries",
    "options": [
      "Python pandas library",
      "Bash grep commands only",
      "JavaScript alerts",
      "HTML tables"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_45",
    "question_text_full": "Automating user creation and permission assignment is done via:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Linux User Management",
    "options": [
      "Shell scripts using useradd and chmod",
      "Dockerfiles",
      "SQL scripts",
      "Kubernetes YAML"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_46",
    "question_text_full": "Scripts detecting failed login attempts usually parse:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Recall",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Linux Logging",
    "options": [
      "/var/log/auth.log or /var/log/secure",
      "/etc/passwd",
      "/etc/hosts",
      "/var/log/syslog only"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_47",
    "question_text_full": "Automating system updates can be achieved by scripting:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "System Updates",
    "options": [
      "apt-get or yum update commands",
      "git pull commands",
      "curl requests",
      "ssh commands"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_48",
    "question_text_full": "Parsing system logs for errors and sending alerts requires scripting with:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Log Parsing",
    "options": [
      "grep, awk, and email notifications",
      "ping and traceroute",
      "docker ps",
      "ls and cd commands"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_49",
    "question_text_full": "Automating environment variable validation involves scripting to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Scripting Best Practices",
    "options": [
      "Check for required vars and exit if missing",
      "Compile source code",
      "Monitor CPU load",
      "Build Docker images"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_fresher_50",
    "question_text_full": "Deployment rollback automation scripts help to:",
    "question_type": "Multiple Choice",
    "difficulty": "Beginner",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "CI/CD",
    "options": [
      "Revert to previous stable versions quickly",
      "Monitor disk space",
      "Schedule cron jobs",
      "Write frontend code"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_intermediate_01",
    "question_text_full": "What is the main benefit of advanced Bash scripting with error handling?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Bash Scripting",
    "options": [
      "Enhance user interface design",
      "Write frontend web applications",
      "Detect and manage errors during script execution",
      "Manage Kubernetes clusters"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_02",
    "question_text_full": "What is a common use of Python automation scripts in infrastructure management?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Python Scripting",
    "options": [
      "Deploying web servers manually",
      "Designing network topology diagrams",
      "Automating repetitive infrastructure tasks",
      "Writing CSS stylesheets"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_03",
    "question_text_full": "In log aggregation, regular expressions are primarily used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Regular Expressions",
    "options": [
      "Compress files for storage",
      "Extract patterns and parse log data",
      "Build container images",
      "Format database tables"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_04",
    "question_text_full": "What is a key feature of robust API integration scripts?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "API Integration",
    "options": [
      "Creating serverless functions manually",
      "Scheduling cron jobs only",
      "Handling API errors and retries gracefully",
      "Styling web pages dynamically"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_05",
    "question_text_full": "Jenkins declarative pipelines mainly help with:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Jenkins",
    "options": [
      "Automating CI/CD workflows with structured syntax",
      "Writing Kubernetes YAML manifests",
      "Managing cloud cost budgets",
      "Creating Dockerfiles for images"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_intermediate_06",
    "question_text_full": "Docker multi-stage builds are used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Docker",
    "options": [
      "Monitor system logs",
      "Reduce the final image size and improve build efficiency",
      "Automate patch management",
      "Manage infrastructure provisioning"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_07",
    "question_text_full": "Kubernetes pod lifecycle management includes:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Kubernetes",
    "options": [
      "Writing Terraform state files",
      "Automating SSL certificate renewal",
      "Scheduling Jenkins jobs",
      "Managing pod creation, updates, and termination"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_intermediate_08",
    "question_text_full": "Helm chart templating primarily helps in:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Helm",
    "options": [
      "Creating container security policies",
      "Defining reusable Kubernetes application configurations",
      "Automating user permissions",
      "Managing server backups"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_09",
    "question_text_full": "Terraform modules are used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Terraform",
    "options": [
      "Writing alerting rules in Prometheus",
      "Building Docker containers",
      "Structuring reusable infrastructure code components",
      "Managing Kubernetes secrets"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_10",
    "question_text_full": "Ansible roles and playbooks are designed to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Ansible",
    "options": [
      "Automate database migrations manually",
      "Write shell scripts for system monitoring",
      "Build serverless functions",
      "Automate configuration management tasks in a modular way"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_intermediate_11",
    "question_text_full": "What is a key use of automating cloud infrastructure provisioning on AWS?",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Infrastructure as Code",
    "options": [
      "Write frontend application code",
      "Automate infrastructure deployment at scale",
      "Manage local development environment",
      "Manual server configuration"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_12",
    "question_text_full": "Automating Azure DevOps pipelines and releases primarily helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Azure DevOps",
    "options": [
      "Build container images",
      "Schedule Kubernetes pods",
      "Manage server hardware",
      "Streamline build, test, and deployment workflows"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_intermediate_13",
    "question_text_full": "GCP Cloud Functions automation and scripting is mainly used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "GCP",
    "options": [
      "Writing SQL queries",
      "Building Docker images",
      "Monitoring system logs",
      "Automating serverless function deployments"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_intermediate_14",
    "question_text_full": "Writing custom monitoring scripts with Prometheus exporters involves:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Prometheus",
    "options": [
      "Creating dashboards only",
      "Managing cloud IAM roles",
      "Extracting metrics from applications for Prometheus to scrape",
      "Writing shell scripts for backups"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_15",
    "question_text_full": "Building alerting rules with Prometheus and Alertmanager is intended to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Prometheus/Alertmanager",
    "options": [
      "Write Kubernetes YAML files",
      "Manage Docker container builds",
      "Notify based on predefined metrics thresholds",
      "Automate patch deployment"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_16",
    "question_text_full": "Automating Docker container orchestration with Kubernetes jobs and cronjobs helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Kubernetes",
    "options": [
      "Build frontend apps",
      "Schedule and run batch and periodic tasks in containers",
      "Write Terraform modules",
      "Manage infrastructure cost"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_17",
    "question_text_full": "Securing containers using Docker security best practices includes:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Docker Security",
    "options": [
      "Running containers as root user",
      "Automating cloud cost reports",
      "Writing SQL migration scripts",
      "Using minimal base images and scanning for vulnerabilities"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_intermediate_18",
    "question_text_full": "Automating secrets management using HashiCorp Vault focuses on:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Secrets Management",
    "options": [
      "Scheduling Jenkins jobs",
      "Writing Terraform states",
      "Storing and dynamically providing secrets securely",
      "Creating Kubernetes pods"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_19",
    "question_text_full": "Implementing blue-green and canary deployments primarily aims to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Deployment Strategies",
    "options": [
      "Automate log rotation",
      "Manage user permissions",
      "Write shell scripts for backups",
      "Enable zero-downtime and controlled release deployments"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_intermediate_20",
    "question_text_full": "Scripting and automating database migrations helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Database Migration",
    "options": [
      "Build Docker images",
      "Consistently apply schema changes across environments",
      "Manage cloud storage buckets",
      "Manually edit database schema"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_21",
    "question_text_full": "Automating serverless deployments (AWS Lambda, Azure Functions) enables:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Serverless",
    "options": [
      "Scheduling Kubernetes jobs",
      "Automated packaging, deployment, and versioning of functions",
      "Writing shell scripts for system updates",
      "Manual deployment of cloud functions"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_22",
    "question_text_full": "Writing Terraform scripts for multi-cloud environments helps in:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Terraform",
    "options": [
      "Writing CI/CD pipeline scripts",
      "Creating Dockerfiles",
      "Deploying infrastructure consistently across multiple clouds",
      "Managing a single cloud provider only"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_23",
    "question_text_full": "Implementing GitOps workflows with Flux or ArgoCD primarily involves:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "GitOps",
    "options": [
      "Managing cloud storage policies",
      "Automating deployments using Git as the source of truth",
      "Writing database migration scripts",
      "Manual server configuration"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_24",
    "question_text_full": "Automating log rotation and archival in distributed systems is essential to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Log Management",
    "options": [
      "Avoid disk space exhaustion and maintain logs efficiently",
      "Write Prometheus alert rules",
      "Build Kubernetes operators",
      "Manage cloud IAM users"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_intermediate_25",
    "question_text_full": "Writing shell scripts for automated backup and disaster recovery ensures:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Backup & DR",
    "options": [
      "Scheduled backups and recovery testing automation",
      "Monitoring system metrics",
      "Frontend application development",
      "Manual backup of files only"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_intermediate_26",
    "question_text_full": "Kubernetes RBAC and security policies scripting is used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Kubernetes Security",
    "options": [
      "Automate container builds",
      "Manage cloud budgets",
      "Define access controls for Kubernetes resources",
      "Write Terraform modules"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_27",
    "question_text_full": "Automating SSL certificate issuance and renewal (Let's Encrypt) helps:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "SSL/TLS",
    "options": [
      "Write Dockerfiles",
      "Deploy Kubernetes pods",
      "Manually create certificates",
      "Ensure secure HTTPS by automatic certificate renewal"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_intermediate_28",
    "question_text_full": "Writing Terraform state management and locking strategies is important for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Terraform",
    "options": [
      "Scheduling Jenkins pipelines",
      "Creating Helm charts",
      "Automating patch updates",
      "Preventing concurrent changes and ensuring state consistency"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_intermediate_29",
    "question_text_full": "Automating Docker image scanning and vulnerability assessment helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Docker Security",
    "options": [
      "Detect security issues before deployment",
      "Manage Kubernetes RBAC",
      "Automate cloud cost monitoring",
      "Write shell scripts for backups"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_intermediate_30",
    "question_text_full": "Creating automated test suites for infrastructure code ensures:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Infrastructure as Code",
    "options": [
      "Writing API integration scripts",
      "Validation of infrastructure changes before applying",
      "Manual testing only",
      "Managing cloud IAM permissions"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_31",
    "question_text_full": "Automating cloud cost management and budget alerts helps:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud Cost Management",
    "options": [
      "Overspend on resources",
      "Track and alert on budget thresholds proactively",
      "Automate SSL renewals",
      "Write Kubernetes pod specs"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_32",
    "question_text_full": "Writing pipeline scripts for GitLab CI/CD with environment promotion allows:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "GitLab CI/CD",
    "options": [
      "Creating Dockerfiles",
      "Automated multi-stage deployment through environments",
      "Manual code deployment",
      "Writing Terraform modules"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_33",
    "question_text_full": "Automating container networking and service mesh setup (Istio, Linkerd) is to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Service Mesh",
    "options": [
      "Manage database migrations",
      "Build Kubernetes operators",
      "Enhance service-to-service communication and security",
      "Write shell scripts for backups"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_34",
    "question_text_full": "Writing scripts to automate configuration drift detection is useful to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Configuration Management",
    "options": [
      "Detect and fix inconsistencies in infrastructure configuration",
      "Write frontend web code",
      "Build container images",
      "Schedule Jenkins jobs"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_intermediate_35",
    "question_text_full": "Automating patch management and system updates across servers ensures:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Patch Management",
    "options": [
      "Consistent and timely updates across infrastructure",
      "Servers remain insecure",
      "Manual patching only",
      "Writing Helm charts"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_intermediate_36",
    "question_text_full": "Implementing centralized logging with ELK stack automation helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Centralized Logging",
    "options": [
      "Automate SSL renewal",
      "Manage container images",
      "Distribute logs across multiple silos",
      "Aggregate, search, and visualize logs centrally"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_intermediate_37",
    "question_text_full": "Writing Kubernetes operators using the Operator SDK is for:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Kubernetes Operators",
    "options": [
      "Automating complex Kubernetes application lifecycle",
      "Managing cloud IAM policies",
      "Scheduling batch jobs",
      "Writing Dockerfiles"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_intermediate_38",
    "question_text_full": "Automating deployment rollback and recovery scripts helps:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "CI/CD",
    "options": [
      "Write CSS stylesheets",
      "Quickly restore previous stable states on failure",
      "Manage cloud budgets",
      "Manually revert changes"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_39",
    "question_text_full": "Writing scripts for dynamic scaling of cloud resources enables:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud Scaling",
    "options": [
      "Static resource allocation",
      "Writing Prometheus alerts",
      "Automatic adjustment of resources based on demand",
      "Manual scaling only"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_40",
    "question_text_full": "Automating user and permission management in cloud IAM is important to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud IAM",
    "options": [
      "Build container images",
      "Schedule Kubernetes jobs",
      "Securely control access and audit usage",
      "Write shell scripts for backups"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_41",
    "question_text_full": "Implementing secure CI/CD with signed commits and images helps:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "CI/CD Security",
    "options": [
      "Automate patch updates",
      "Ensure code authenticity and integrity in pipelines",
      "Manage cloud budgets",
      "Write Terraform modules"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_42",
    "question_text_full": "Automating infrastructure compliance auditing with scripting allows:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Compliance Automation",
    "options": [
      "Writing API integration scripts",
      "Continuous verification against policies and standards",
      "Manual compliance checks only",
      "Managing Kubernetes pods"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_43",
    "question_text_full": "Writing scripts for multi-region disaster recovery testing helps:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Disaster Recovery",
    "options": [
      "Avoid disaster recovery planning",
      "Simulate failures and test recovery processes across regions",
      "Build Helm charts",
      "Write CSS stylesheets"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_44",
    "question_text_full": "Automating service discovery and load balancing configuration is used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Networking",
    "options": [
      "Enable dynamic routing and scaling of services",
      "Write frontend application code",
      "Manage cloud budgets",
      "Manually route traffic"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_intermediate_45",
    "question_text_full": "Writing scripts for automated incident response and remediation helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Incident Response",
    "options": [
      "Manage IAM permissions",
      "Quickly detect and respond to failures with automation",
      "Write Dockerfiles",
      "Delay incident resolution"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_intermediate_46",
    "question_text_full": "Automating container image builds with buildpacks simplifies:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Build Automation",
    "options": [
      "Manual Dockerfile writing",
      "Scheduling Jenkins pipelines",
      "Automated creation of container images from source code",
      "Writing Terraform modules"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_47",
    "question_text_full": "Implementing A/B testing automation in deployment pipelines enables:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Deployment Strategies",
    "options": [
      "Writing Kubernetes YAML manifests",
      "Manual testing only",
      "Automated traffic splitting and analysis of feature variants",
      "Managing cloud budgets"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_intermediate_48",
    "question_text_full": "Writing scripts to automate API gateway configuration helps:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Comprehension",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "API Gateway",
    "options": [
      "Automate routing, security, and throttling of APIs",
      "Manage frontend UI only",
      "Write shell scripts for backups",
      "Manage container images"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_intermediate_49",
    "question_text_full": "Automating resource tagging and cost allocation reports assists in:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud Cost Management",
    "options": [
      "Organizing resources and tracking expenses efficiently",
      "Ignoring cloud costs",
      "Writing Kubernetes pod specs",
      "Building Docker containers"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_intermediate_50",
    "question_text_full": "Implementing and automating canary analysis and monitoring allows:",
    "question_type": "Multiple Choice",
    "difficulty": "Intermediate",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Deployment Strategies",
    "options": [
      "Writing frontend code",
      "Manual infrastructure provisioning",
      "Deployments without testing",
      "Gradual rollouts with performance and error analysis"
    ],
    "correct_answers": [
      3
    ]
  },
   
  {
    "question_id": "devops_experienced_1",
    "question_text_full": "What is the primary advantage of advanced Bash scripting with error handling?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Bash Scripting",
    "options": [
      "Create RESTful APIs",
      "Manage cloud billing reports",
      "Automate user interface design",
      "Detect and handle runtime errors effectively"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_2",
    "question_text_full": "How does Python automation enhance infrastructure management?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Python Automation",
    "options": [
      "Automate repetitive deployment tasks",
      "Design complex network diagrams",
      "Write frontend JavaScript applications",
      "Manage user permissions manually"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_experienced_3",
    "question_text_full": "In log aggregation, what is the key purpose of using regular expressions?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Log Aggregation",
    "options": [
      "Extract and parse specific log patterns",
      "Compress logs for storage",
      "Deploy containerized apps",
      "Schedule batch jobs"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_experienced_4",
    "question_text_full": "What is the main goal of API integration automation?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "API Automation",
    "options": [
      "Manage cloud cost budgets",
      "Create CSS animations",
      "Automatically handle API calls and retries",
      "Schedule cron jobs in Kubernetes"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_5",
    "question_text_full": "Jenkins declarative pipelines primarily help in:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "CI/CD",
    "options": [
      "Writing Dockerfiles for container images",
      "Encrypting data at rest",
      "Designing cloud architecture diagrams",
      "Automating structured CI/CD workflows"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_6",
    "question_text_full": "What is the benefit of Docker multi-stage builds?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Docker",
    "options": [
      "Write Terraform modules",
      "Create user authentication flows",
      "Automate SSL certificate renewal",
      "Minimize final image size and speed builds"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_7",
    "question_text_full": "Kubernetes pod lifecycle management involves:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Kubernetes",
    "options": [
      "Deploying frontend apps",
      "Configuring firewall rules",
      "Managing pod creation, updates, and termination",
      "Scheduling server backups"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_8",
    "question_text_full": "Helm charts are used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Helm",
    "options": [
      "Writing shell scripts for backups",
      "Encrypting network traffic",
      "Templating reusable Kubernetes app configurations",
      "Automating database schema migrations"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_9",
    "question_text_full": "Terraform modules help with:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Terraform",
    "options": [
      "Writing Jenkins pipelines",
      "Automating SSL certificate issuance",
      "Monitoring system metrics",
      "Reusable infrastructure as code components"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_10",
    "question_text_full": "What is the purpose of Ansible roles and playbooks?",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Ansible",
    "options": [
      "Managing cloud budgets",
      "Modular automation of configuration management tasks",
      "Writing Kubernetes YAML manifests",
      "Building serverless applications"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_11",
    "question_text_full": "AWS CloudFormation is primarily used for:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "CloudFormation",
    "options": [
      "Scheduling Jenkins pipelines",
      "Creating container security policies",
      "Infrastructure as code for cloud resources",
      "Manual server setup"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_12",
    "question_text_full": "Azure DevOps pipeline automation focuses on:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Azure DevOps",
    "options": [
      "Writing database migration scripts",
      "Streamlining build, test, and release workflows",
      "Managing cloud IAM roles",
      "Creating Dockerfiles"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_13",
    "question_text_full": "Google Cloud Functions automation is aimed at:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Serverless",
    "options": [
      "Deploying serverless functions automatically",
      "Managing cloud cost reports",
      "Writing frontend UI components",
      "Monitoring Kubernetes nodes"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_experienced_14",
    "question_text_full": "Prometheus custom exporters are used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Prometheus",
    "options": [
      "Extract application metrics for monitoring",
      "Write shell backup scripts",
      "Manage cloud IAM permissions",
      "Create dashboards only"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_experienced_15",
    "question_text_full": "Prometheus alerting rules are designed to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Prometheus",
    "options": [
      "Notify based on metric thresholds",
      "Write Terraform code",
      "Automate container builds",
      "Manage cloud budgets"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_experienced_16",
    "question_text_full": "Kubernetes jobs and cronjobs automate:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Kubernetes",
    "options": [
      "API gateway configurations",
      "Running batch and scheduled container tasks",
      "Cloud cost reporting",
      "User permission management"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_17",
    "question_text_full": "Docker security best practices include:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Docker Security",
    "options": [
      "Running containers as root",
      "Writing CSS stylesheets",
      "Scheduling Jenkins jobs",
      "Using minimal base images and scanning for vulnerabilities"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_18",
    "question_text_full": "HashiCorp Vault automation helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Secrets Management",
    "options": [
      "Build container images",
      "Create Kubernetes pods",
      "Store and provide secrets securely",
      "Schedule batch jobs"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_19",
    "question_text_full": "Blue-green and canary deployments aim to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Deployment Strategies",
    "options": [
      "Enable zero-downtime and controlled rollouts",
      "Write backup shell scripts",
      "Automate patch management",
      "Manage user access roles"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_experienced_20",
    "question_text_full": "Database migration automation ensures:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Database Automation",
    "options": [
      "Cloud cost tracking",
      "Container image optimization",
      "Manual schema updates only",
      "Consistent schema changes across environments"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_21",
    "question_text_full": "Serverless deployment automation allows:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Serverless",
    "options": [
      "Kubernetes pod scheduling",
      "Writing CSS animations",
      "Automated packaging and versioning of functions",
      "Manual cloud function deployment"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_22",
    "question_text_full": "Terraform multi-cloud scripts help to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Multi-Cloud",
    "options": [
      "Create Dockerfiles",
      "Manage single cloud only",
      "Write GitOps workflows",
      "Provision infrastructure across multiple clouds"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_23",
    "question_text_full": "GitOps workflows with Flux or ArgoCD:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "GitOps",
    "options": [
      "Automate deployments using Git as source of truth",
      "Manage cloud IAM users",
      "Write database migration scripts",
      "Monitor cloud budgets"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_experienced_24",
    "question_text_full": "Distributed log rotation automation prevents:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Log Management",
    "options": [
      "Cloud billing errors",
      "Disk space exhaustion by managing logs efficiently",
      "API gateway setup",
      "Writing Kubernetes operators"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_25",
    "question_text_full": "Backup and disaster recovery automation ensures:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Backup & DR",
    "options": [
      "Kubernetes pod management",
      "Scheduled backups and recovery testing",
      "Manual backup only",
      "Frontend UI development"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_26",
    "question_text_full": "Kubernetes RBAC scripting is used to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Kubernetes RBAC",
    "options": [
      "Manage cloud budgets",
      "Define access control for Kubernetes resources",
      "Automate container builds",
      "Write Terraform modules"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_27",
    "question_text_full": "Automated SSL renewal via Let’s Encrypt helps:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "SSL/TLS",
    "options": [
      "Write Dockerfiles",
      "Schedule Kubernetes pods",
      "Manual certificate creation",
      "Automatically renew certificates for HTTPS"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_28",
    "question_text_full": "Terraform state management aims to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Terraform",
    "options": [
      "Prevent concurrent state changes and ensure consistency",
      "Schedule Jenkins pipelines",
      "Manage SSL certificates",
      "Automate patch updates"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_experienced_29",
    "question_text_full": "Docker image scanning automation helps:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Container Security",
    "options": [
      "Track cloud costs",
      "Detect vulnerabilities before deployment",
      "Write backup scripts",
      "Manage Kubernetes RBAC"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_30",
    "question_text_full": "Infrastructure code testing ensures:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "IaC Testing",
    "options": [
      "Manual testing only",
      "Writing API integration scripts",
      "Validation before applying changes",
      "Managing cloud IAM roles"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_31",
    "question_text_full": "Cloud cost management automation:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud Cost",
    "options": [
      "Enables proactive budget tracking and alerts",
      "Overspends on cloud resources",
      "Writes Kubernetes YAML",
      "Automates SSL renewals"
    ],
    "correct_answers": [
      0
    ]
  },
  {
    "question_id": "devops_experienced_32",
    "question_text_full": "GitLab CI/CD pipelines support:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "CI/CD",
    "options": [
      "Manual deployments only",
      "Writing Terraform modules",
      "Creating Docker images",
      "Multi-stage automated deployments with environment promotion"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_33",
    "question_text_full": "Service mesh automation (Istio, Linkerd) improves:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Service Mesh",
    "options": [
      "Database migrations",
      "Backup scripting",
      "Kubernetes operator development",
      "Secure and reliable service-to-service communication"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_34",
    "question_text_full": "Configuration drift detection scripts help to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Configuration Management",
    "options": [
      "Write frontend code",
      "Schedule Jenkins jobs",
      "Identify and fix infrastructure inconsistencies",
      "Build container images"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_35",
    "question_text_full": "Patch management automation ensures:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Patch Management",
    "options": [
      "Helm chart creation",
      "Timely and consistent system updates",
      "Servers remain unpatched",
      "Manual patching only"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_36",
    "question_text_full": "ELK stack automation in logging allows:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "ELK Stack",
    "options": [
      "Container image builds",
      "SSL certificate renewal",
      "Centralized aggregation, search, and visualization",
      "Distributed logs across silos"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_37",
    "question_text_full": "Kubernetes operator development automates:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Kubernetes Operators",
    "options": [
      "Dockerfile creation",
      "Batch job scheduling",
      "Complex app lifecycle management",
      "Cloud IAM policies"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_38",
    "question_text_full": "Deployment rollback automation enables:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Deployment",
    "options": [
      "Cloud budgeting",
      "Quick restoration of stable versions on failure",
      "Manual recovery only",
      "Writing CSS stylesheets"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_39",
    "question_text_full": "Dynamic cloud scaling automation allows:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Auto-scaling",
    "options": [
      "Writing Prometheus alerts",
      "Static resource allocation",
      "Manual scaling only",
      "Resource adjustment based on demand"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_40",
    "question_text_full": "Cloud IAM automation helps:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud IAM",
    "options": [
      "Kubernetes scheduling",
      "Secure access and audit control",
      "Container image building",
      "Backup scripting"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_41",
    "question_text_full": "Secure CI/CD pipelines with signing ensure:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "CI/CD Security",
    "options": [
      "Cloud budget tracking",
      "Code authenticity and integrity",
      "Terraform module writing",
      "Patch update automation"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_42",
    "question_text_full": "Infrastructure compliance auditing automation:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Compliance",
    "options": [
      "Kubernetes pod management",
      "Continuous policy verification",
      "API script writing",
      "Manual checks only"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_43",
    "question_text_full": "Multi-region disaster recovery testing automates:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Disaster Recovery",
    "options": [
      "Helm chart writing",
      "Avoiding recovery plans",
      "CSS styling",
      "Simulated failures and testing across regions"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_44",
    "question_text_full": "Service discovery automation enables:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Service Discovery",
    "options": [
      "Budget management",
      "Manual traffic routing",
      "Dynamic routing and load balancing",
      "Frontend coding"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_45",
    "question_text_full": "Writing scripts for automated incident response and remediation helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Incident Response",
    "options": [
      "Manage IAM permissions",
      "Quickly detect and respond to failures with automation",
      "Write Dockerfiles",
      "Delay incident resolution"
    ],
    "correct_answers": [
      1
    ]
  },
  {
    "question_id": "devops_experienced_46",
    "question_text_full": "Automating container image builds with buildpacks simplifies:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Containerization",
    "options": [
      "Manual Dockerfile writing",
      "Scheduling Jenkins pipelines",
      "Automated creation of container images from source code",
      "Writing Terraform modules"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_47",
    "question_text_full": "Implementing A/B testing automation in deployment pipelines enables:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "A/B Testing",
    "options": [
      "Writing Kubernetes YAML manifests",
      "Manual testing only",
      "Traffic splitting and feature analysis",
      "Cloud budget management"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_48",
    "question_text_full": "API gateway automation helps to:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "API Gateway",
    "options": [
      "Backup scripting",
      "Manage UI only",
      "Automate API routing, security, and throttling",
      "Container image management"
    ],
    "correct_answers": [
      2
    ]
  },
  {
    "question_id": "devops_experienced_49",
    "question_text_full": "Resource tagging automation assists in:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Cloud Management",
    "options": [
      "Kubernetes pod writing",
      "Docker container building",
      "Ignoring cloud costs",
      "Organizing resources and tracking expenses"
    ],
    "correct_answers": [
      3
    ]
  },
  {
    "question_id": "devops_experienced_50",
    "question_text_full": "Canary analysis automation allows:",
    "question_type": "Multiple Choice",
    "difficulty": "Advanced",
    "depth_of_knowledge": "Application",
    "domain": "DevOps",
    "points": "2",
    "time": "2-00",
    "topic": "Deployment Strategies",
    "options": [
      "Gradual rollouts with performance monitoring",
      "Untested deployments",
      "Manual infra provisioning",
      "Frontend development"
    ],
    "correct_answers": [
      0
    ]
  }
]

class Command(BaseCommand):
    help = 'Import Advanced DevOps Questions'

    def handle(self, *args, **kwargs):
        for q in QUESTIONS:
            AdvancedDevOpsQuestion.objects.update_or_create(
                question_id=q["question_id"],
                defaults=q
            )
        self.stdout.write(self.style.SUCCESS('Advanced DevOps questions imported!'))