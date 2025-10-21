from django.core.management.base import BaseCommand
from employer_app.models import CybersecurityQuestion_Adv

questions = [

    {
        "question_id": "cs_basic_q_1",
        "question_text_full": "What does the CIA triad in cybersecurity stand for?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Confidentiality, Integrity, Availability",
            "Control, Implementation, Audit",
            "Confidentiality, Information, Access",
            "Control, Integrity, Authorization"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_2",
        "question_text_full": "Which of the following is a type of malware?",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Trojan",
            "Firewall",
            "VPN",
            "IDS"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_3",
        "question_text_full": "Phishing is primarily prevented by:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Avoiding suspicious links and training users",
            "Installing more RAM",
            "Using complex passwords only",
            "Disabling firewalls"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_4",
        "question_text_full": "Symmetric encryption differs from asymmetric encryption in that it uses:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "The same key for encryption and decryption",
            "No key at all",
            "Public and private key pairs",
            "Only public keys"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_5",
        "question_text_full": "A fundamental purpose of a hash function is to:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Detect accidental data changes",
            "Encrypt data",
            "Manage user sessions",
            "Block malware"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_6",
        "question_text_full": "A firewall works by:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Blocking unauthorized incoming and outgoing traffic",
            "Encrypting all traffic",
            "Authenticating users",
            "Hashing passwords"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_7",
        "question_text_full": "A VPN primarily provides:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "A secure tunnel for encrypted network communication",
            "Faster browsing speed",
            "Firewall replacement",
            "Antivirus protection"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_8",
        "question_text_full": "A DDoS attack aims to:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Overwhelm system resources to deny legitimate access",
            "Hijack email accounts",
            "Encrypt files for ransom",
            "Steal user credentials"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_9",
        "question_text_full": "Social engineering involves:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Tricking users into revealing confidential information",
            "Hacking routers",
            "Installing software updates",
            "Encrypting disks"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_10",
        "question_text_full": "A strong password security measure includes:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Using complex and unique passwords stored in a password manager",
            "Writing them on a sticky note",
            "Using “password123”",
            "Sharing them via email"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_11",
        "question_text_full": "Two‑factor authentication (2FA) requires:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Two independent credential types to verify identity",
            "Two passwords simultaneously",
            "Only a fingerprint",
            "No password at all"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_12",
        "question_text_full": "PKI refers to:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Public Key Infrastructure",
            "Private Key Integration",
            "Protected Kinetic Interface",
            "Personal Key Index"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_13",
        "question_text_full": "SQL injection can be prevented by:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Using parameterized queries",
            "Disabling JavaScript",
            "Installing antivirus",
            "Using clear-text passwords"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_14",
        "question_text_full": "XSS attacks exploit:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Vulnerabilities in web pages to inject malicious scripts",
            "Firewall weaknesses",
            "Outdated hardware",
            "Email attachments only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_15",
        "question_text_full": "A man-in-the-middle (MITM) attack occurs when an attacker:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Intercepts communication between two parties",
            "Deletes all files on a computer",
            "Changes URLs",
            "Sends spam emails"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_16",
        "question_text_full": "An IDS primarily:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Detects potential unauthorized activities or intrusions",
            "Encrypts data at rest",
            "Filters outgoing emails",
            "Scans for viruses only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_17",
        "question_text_full": "Malware sandboxing refers to:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Running suspicious code in an isolated environment",
            "Blocking malware automatically",
            "Updating antivirus definitions",
            "Encrypting malware"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_18",
        "question_text_full": "Antivirus software’s main function is to:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Detect and remove known malware",
            "Encrypt files",
            "Block network access entirely",
            "Manage passwords"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_19",
        "question_text_full": "Digital certificates are used to:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Verify the identity of digital entities",
            "Encrypt files permanently",
            "Authenticate hardware only",
            "Block phishing"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_20",
        "question_text_full": "TCP/IP security concerns include:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Ensuring encrypted and authenticated communication",
            "Speeding up RAM access",
            "Disabling cookies",
            "Deleting logs"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_21",
        "question_text_full": "Brute force attacks involve:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Trying many password combinations until the correct one is found",
            "Injecting SQL code",
            "Sending spam emails",
            "Mimicking users"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_22",
        "question_text_full": "Ransomware typically:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Encrypts files and demands payment for decryption",
            "Deletes files permanently",
            "Sends phishing emails",
            "Creates new user accounts"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_23",
        "question_text_full": "Cookies in web security manage:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Session information and state between client and server",
            "Malware detection",
            "Network firewalls",
            "Password encryption"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_24",
        "question_text_full": "Patch management is essential because it:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Fixes known software vulnerabilities",
            "Encrypts data automatically",
            "Filters spam",
            "Blocks ransomware only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_25",
        "question_text_full": "Access control ensures:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Only authorized users can access specific resources",
            "All users have full access",
            "Malware is blocked",
            "Passwords expire automatically"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_26",
        "question_text_full": "A vulnerability differs from an exploit in that:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "A vulnerability is a weakness; an exploit is malicious use of that weakness",
            "They mean the same",
            "Vulnerability is software only",
            "Exploit is harmless"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_27",
        "question_text_full": "Encryption at rest and in transit protects data when:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Stored and during network transfer, respectively",
            "Always unencrypted",
            "Only on cloud servers",
            "Never encrypted"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_28",
        "question_text_full": "GDPR and HIPAA are examples of:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Cybersecurity compliance standards",
            "Types of malware",
            "Antivirus brands",
            "Firewall models"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_29",
        "question_text_full": "A security audit typically:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Assesses an organization’s security posture and compliance",
            "Installs antivirus software",
            "Encrypts databases",
            "Blocks network traffic"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_30",
        "question_text_full": "Penetration testing (pentesting) involves:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Authorized simulated attacks to identify vulnerabilities",
            "Encrypting data at rest",
            "Training users only",
            "Installing firewalls"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_31",
        "question_text_full": "A zero-day vulnerability is:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "An unknown flaw with no available patch",
            "Already patched flaw",
            "Never exploited",
            "A software update"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_32",
        "question_text_full": "WPA2 in wireless networks provides:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Strong encryption for Wi-Fi security",
            "No encryption",
            "Open access",
            "VPN services only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_33",
        "question_text_full": "A honeypot is a:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Decoy system used to lure attackers",
            "Encryption tool",
            "Firewall replacement",
            "Malware removal tool"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_34",
        "question_text_full": "Social engineering awareness training helps to:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Prevent users from being deceived into revealing info",
            "Hack firewalls",
            "Encrypt data",
            "Remove malware"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_35",
        "question_text_full": "Endpoint security protects:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Devices like laptops and mobile phones from threats",
            "Just servers",
            "Physical data centers",
            "Email only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_36",
        "question_text_full": "Key management in encryption ensures:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Secure generation, storage, and access of encryption keys",
            "Expiration of passwords",
            "Blocking phishing",
            "Network scanning"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_37",
        "question_text_full": "A white-hat hacker is one who:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Ethically tests systems with permission",
            "Illicitly steals data",
            "Creates malware",
            "Sells exploits"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_38",
        "question_text_full": "The principle of least privilege means:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Users only get permissions necessary for their tasks",
            "Giving admin rights to all",
            "Blocking all access",
            "Sharing passwords"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_39",
        "question_text_full": "Software sandboxing helps by:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Running code in isolated environments to limit damage",
            "Encrypting hard drives",
            "Installing patches",
            "Blocking firewalls"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_40",
        "question_text_full": "Data leakage refers to:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Unauthorized data exposure outside secure systems",
            "Encrypted data",
            "Successful backups only",
            "Security updates"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_41",
        "question_text_full": "Multi-factor authentication (MFA) requires:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Two or more independent identity factors",
            "Only a single password",
            "No authentication",
            "Biometric only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_42",
        "question_text_full": "Network segmentation improves security by:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Isolating network segments to contain breaches",
            "Merging networks",
            "Disabling firewalls",
            "Encrypting files only"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_43",
        "question_text_full": "Threat modeling helps to:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Identify and prioritize security threats before designing systems",
            "Encrypt data",
            "Create phishing emails",
            "Manage passwords"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_44",
        "question_text_full": "OWASP Top 10 outlines:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Common web application vulnerabilities",
            "Types of antivirus software",
            "Wi-Fi protocols only",
            "Phishing techniques"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_45",
        "question_text_full": "Phishing simulations are used to:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Train users by sending mock phishing tests",
            "Encrypt emails",
            "Update firewalls",
            "Patch systems"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_46",
        "question_text_full": "SIEM systems are used for:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Centralizing and analyzing security events/logs",
            "Encrypting hard drives",
            "Blocking pop-ups",
            "Managing passwords"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_47",
        "question_text_full": "Cryptojacking involves:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Unauthorized use of someone's device to mine cryptocurrency",
            "Locking files for ransom",
            "Email phishing",
            "Installing firewalls"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_48",
        "question_text_full": "Secure coding practices include:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Input validation and avoiding insecure functions",
            "Writing code faster",
            "Ignoring errors",
            "Disabling encryption"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_49",
        "question_text_full": "A botnet is:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "A network of compromised machines controlled by an attacker",
            "Legitimate software updates",
            "Antivirus software",
            "Strong passwords"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_basic_q_50",
        "question_text_full": "Identity and Access Management (IAM) ensures:",
        "question_type": "Multiple Choice",
        "difficulty": "Beginner",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Cybersecurity Fundamentals",
        "options": [
            "Proper authentication, authorization, and user lifecycle management",
            "Only firewall protection",
            "Antivirus scans",
            "Phishing filters only"
        ],
        "correct_answers": [
            0
        ]
    },


    {
        "question_id": "cs_intermediate_q_1",
        "question_text_full": "Which technique is commonly used to exploit SQL Injection vulnerabilities?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Buffer overflow",
            "Inserting unauthorized database queries",
            "DNS spoofing",
            "Session fixation"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_2",
        "question_text_full": "What is a common method to prevent Cross-Site Scripting (XSS)?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Encrypting the database",
            "Using firewalls",
            "Input sanitization",
            "Using VPN"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_3",
        "question_text_full": "What is the main purpose of a DDoS attack?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Modify application source code",
            "Steal user credentials",
            "Overwhelm a system to cause unavailability",
            "Scan open ports"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_4",
        "question_text_full": "Which method helps prevent ARP poisoning?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Static ARP entries",
            "DNS filtering",
            "IP tunneling",
            "Port scanning"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_intermediate_q_5",
        "question_text_full": "How does a MitM (Man-in-the-Middle) attacker intercept data?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Hashing credentials",
            "Blocking ports",
            "Intercepting communication between two parties",
            "Encrypting sessions"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_6",
        "question_text_full": "What is a key difference between symmetric and asymmetric encryption?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Symmetric uses different keys",
            "Asymmetric uses a single key",
            "Asymmetric uses a key pair",
            "Symmetric requires no key"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_7",
        "question_text_full": "What is the purpose of salting in password storage?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Encrypt the entire database",
            "Add randomness to hashes",
            "Replace usernames",
            "Create tokens for users"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_8",
        "question_text_full": "What component in PKI issues digital certificates?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "DNS server",
            "Authentication module",
            "Certificate Authority",
            "SIEM"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_9",
        "question_text_full": "What does the SSL/TLS handshake primarily achieve?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "User authentication",
            "Browser caching",
            "Secure key exchange",
            "Network segmentation"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_10",
        "question_text_full": "What is the main benefit of using a VPN?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Increases website speed",
            "Blocks cookies",
            "Creates an encrypted tunnel",
            "Provides public IP"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_11",
        "question_text_full": "What is the main role of an IDS?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Prevent traffic",
            "Detect suspicious activity",
            "Manage credentials",
            "Scan for viruses"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_12",
        "question_text_full": "Why is network segmentation used?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "To reduce bandwidth",
            "To separate networks for security",
            "To hide DNS records",
            "To encrypt traffic"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_13",
        "question_text_full": "What type of firewall inspects traffic at the application level?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Packet filter",
            "Proxy firewall",
            "Circuit-level gateway",
            "NAT"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_14",
        "question_text_full": "What is the function of a Web Application Firewall (WAF)?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Encrypts web traffic",
            "Blocks DNS attacks",
            "Filters HTTP/HTTPS traffic",
            "Changes port numbers"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_15",
        "question_text_full": "Which authentication method uses time-sensitive one-time codes?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Basic Auth",
            "2FA",
            "SSO",
            "IP filtering"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_16",
        "question_text_full": "What protocol is used for delegated authorization?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "DNS",
            "OAuth",
            "SSH",
            "TCP"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_17",
        "question_text_full": "What is a key concern when using JWTs?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Password storage",
            "Token expiration and signature validation",
            "Port scanning",
            "VPN routing"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_18",
        "question_text_full": "Which HTTP flag helps secure cookies?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Secure-Only",
            "Expires",
            "SameSite",
            "Path"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_19",
        "question_text_full": "What is session fixation?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Encrypting session IDs",
            "Hijacking a session ID before login",
            "Logging out the user",
            "Hashing the password"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_20",
        "question_text_full": "What is a common way to detect brute-force login attempts?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Counting failed login attempts",
            "Logging out users",
            "Port blocking",
            "Packet inspection"
        ],
        "correct_answers": [
            0
        ]
    },
    {
        "question_id": "cs_intermediate_q_21",
        "question_text_full": "What is the purpose of a honeypot?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Patch software",
            "Encrypt traffic",
            "Attract and log attackers",
            "Block firewalls"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_22",
        "question_text_full": "What is a common tool used for port scanning?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Wireshark",
            "Burp Suite",
            "Nmap",
            "Metasploit"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_23",
        "question_text_full": "How does penetration testing differ from vulnerability scanning?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "It checks ports",
            "It simulates real attacks",
            "It encrypts data",
            "It scans only open ports"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_24",
        "question_text_full": "Which malware type disguises itself as legitimate software?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Virus",
            "Worm",
            "Trojan",
            "Spyware"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_25",
        "question_text_full": "What causes a buffer overflow?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Excess memory in the heap",
            "Improper password",
            "Writing more data than buffer size",
            "Encrypted data"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_26",
        "question_text_full": "In SSDLC, when should security be introduced?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "After deployment",
            "During development",
            "At the end of testing",
            "Before backup"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_27",
        "question_text_full": "What does the STRIDE model analyze?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Data encryption",
            "Threat types",
            "Port scans",
            "Malware signatures"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_28",
        "question_text_full": "What is the purpose of a risk assessment?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Encrypt files",
            "Define user roles",
            "Identify potential threats",
            "Optimize DNS"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_29",
        "question_text_full": "What is the final phase of the incident response lifecycle?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Detection",
            "Containment",
            "Lessons learned",
            "Identification"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_30",
        "question_text_full": "What is digital forensics used for?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Encrypting emails",
            "Analyzing security logs",
            "Recovering evidence after an attack",
            "Creating VPNs"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_31",
        "question_text_full": "What is a function of SIEM tools?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Virus removal",
            "Key generation",
            "Centralized log monitoring",
            "Penetration testing"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_32",
        "question_text_full": "What is a best practice for security logging?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Avoid logging user data",
            "Store logs locally only",
            "Log only during office hours",
            "Use log rotation and central storage"
        ],
        "correct_answers": [
            3
        ]
    },
    {
        "question_id": "cs_intermediate_q_33",
        "question_text_full": "What does cloud security focus on?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "On-premise systems",
            "Web server speed",
            "Protecting cloud resources",
            "Reducing login time"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_34",
        "question_text_full": "What is the main goal of DLP systems?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Detect brute-force attacks",
            "Prevent data exfiltration",
            "Control traffic",
            "Track cookies"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_35",
        "question_text_full": "What is Zero Trust based on?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Trust but verify",
            "Always trust internal traffic",
            "Never trust, always verify",
            "Open access"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_36",
        "question_text_full": "What is the Principle of Least Privilege?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Giving users all access",
            "Only giving necessary access",
            "Granting admin rights by default",
            "Hiding user roles"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_37",
        "question_text_full": "What is the focus of Role-Based Access Control?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "User behavior",
            "Access by location",
            "Access based on job roles",
            "Password length"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_38",
        "question_text_full": "Which protocol is secure for transferring files?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "FTP",
            "Telnet",
            "SFTP",
            "HTTP"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_39",
        "question_text_full": "Which is an example of social engineering?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "SQL injection",
            "Brute-force login",
            "Phishing email",
            "Buffer overflow"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_40",
        "question_text_full": "What defines an insider threat?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Attack from external hackers",
            "Virus in software",
            "Unauthorized access by a trusted user",
            "Use of outdated encryption"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_41",
        "question_text_full": "What is a mobile security risk?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Too many open ports",
            "Unpatched apps",
            "Excessive RAM",
            "No public IP"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_42",
        "question_text_full": "What does OWASP Top 10 refer to?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "10 best VPNs",
            "10 password strategies",
            "Top web application security risks",
            "Top 10 firewalls"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_43",
        "question_text_full": "What is a common cause of security misconfiguration?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Weak encryption",
            "Default credentials",
            "Multi-Factor Authentication",
            "Token validation"
        ],
        "correct_answers": [
            1
        ]
    },
    {
        "question_id": "cs_intermediate_q_44",
        "question_text_full": "What is a key aspect of secure API development?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Faster response time",
            "No authentication",
            "Input validation",
            "Using GET only"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_45",
        "question_text_full": "What does a padding oracle attack exploit?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Encryption keys",
            "Cookie expiration",
            "Cryptographic padding",
            "Port blocking"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_46",
        "question_text_full": "Why rotate encryption keys?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Improve server performance",
            "Prevent replay attacks",
            "Reduce key compromise risk",
            "Enable SSH"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_47",
        "question_text_full": "What should a security policy define?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Log retention",
            "Encryption algorithms",
            "Acceptable use and responsibilities",
            "Antivirus license"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_48",
        "question_text_full": "Which standard focuses on credit card data protection?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "ISO 27001",
            "GDPR",
            "PCI-DSS",
            "HIPAA"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_49",
        "question_text_full": "What is one method to harden a Linux system?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Disable logging",
            "Use default passwords",
            "Disable unused services",
            "Avoid software updates"
        ],
        "correct_answers": [
            2
        ]
    },
    {
        "question_id": "cs_intermediate_q_50",
        "question_text_full": "What is a key difference between red and blue teams?",
        "question_type": "Multiple Choice",
        "difficulty": "Intermediate",
        "depth_of_knowledge": "Recall",
        "domain": "Cybersecurity",
        "points": "10",
        "time": "2-00",
        "topic": "Advanced Cybersecurity Concepts",
        "options": [
            "Blue team performs attacks",
            "Red team defends systems",
            "Red team simulates attacks",
            "Red team handles SIEM"
        ],
        "correct_answers": [
            2
        ]
    },
    {
      "question_id": "cs_experienced_q_1",
      "question_text_full": "Which framework classifies adversary tactics and techniques used for threat modeling?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Threat Intelligence & Modeling",
      "options": [
        "NIST Cyber Kill Chain",
        "MITRE ATT&CK",
        "OWASP Top 10",
        "CAPEC"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_2",
      "question_text_full": "What is a primary goal when designing secure network architectures?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Network Security",
      "options": [
        "Minimizing hardware costs",
        "Balancing logical segmentation and defense layers",
        "Maximizing open access",
        "Disabling logging"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_3",
      "question_text_full": "What is the purpose of Just-in-Time access in privileged access management?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Access Control & PAM",
      "options": [
        "Enabling permanent access to admins",
        "Providing elevated access only when needed",
        "Disabling MFA",
        "Eliminating logs for privileged accounts"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_4",
      "question_text_full": "What is a key function of SIEM systems?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Security Operations",
      "options": [
        "Provide antivirus protection",
        "Correlate and analyze log data for threat detection",
        "Replace manual remediation",
        "Backup user files"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_5",
      "question_text_full": "Which phase is part of the advanced incident response lifecycle?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Incident Response",
      "options": [
        "Data entry",
        "Eradication",
        "Only detection",
        "User creation"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_6",
      "question_text_full": "What is a core focus of digital forensics?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Digital Forensics",
      "options": [
        "Generating logs",
        "Preserving evidence for analysis",
        "Conducting live incident blocks",
        "Training users"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_7",
      "question_text_full": "In penetration testing, what follows exploitation?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Penetration Testing",
      "options": [
        "Scoping",
        "Reconnaissance",
        "Reporting",
        "Encryption"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "cs_experienced_q_8",
      "question_text_full": "What's essential in vulnerability triage using CVSS?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Vulnerability Management",
      "options": [
        "Ignoring severity scores",
        "Prioritizing based on severity and asset criticality",
        "Scanning only once",
        "Removing all patches afterwards"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_9",
      "question_text_full": "What defines a zero-day vulnerability?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Vulnerability Management",
      "options": [
        "Known and patched issue",
        "Unknown to vendor and unpatched",
        "Detected by firewall logs",
        "Obsolete software error"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_10",
      "question_text_full": "Which is a best practice in cloud security for AWS/Azure?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Cloud Security",
      "options": [
        "Disabling encryption",
        "Using IAM and GuardDuty",
        "Removing MFA",
        "Ignoring logs"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_11",
      "question_text_full": "In enterprise PKI, what does OCSP check?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Cryptography & PKI",
      "options": [
        "Performance of firewalls",
        "Certificate revocation status",
        "User access rights",
        "Backup integrity"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_12",
      "question_text_full": "Why rotate cryptographic keys?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Cryptography",
      "options": [
        "Increase latency",
        "Improve risk mitigation",
        "Require more user passwords",
        "Disable encryption temporarily"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_13",
      "question_text_full": "How is machine learning applied in threat detection?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "AI/ML in Cybersecurity",
      "options": [
        "Enforce static firewall rules",
        "Detect anomalies through patterns",
        "Replace monitoring tools",
        "Slow down log processing"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_14",
      "question_text_full": "What is the goal of a DLP system?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Data Security",
      "options": [
        "Detect malware on endpoints",
        "Prevent unauthorized data exfiltration",
        "Block all HTTP traffic",
        "Manage firewall rules"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_15",
      "question_text_full": "What principle does Zero Trust architecture enforce?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Zero Trust Architecture",
      "options": [
        "Trust internal traffic by default",
        "Always verify every access request",
        "Only trust VPN connections",
        "Disable authentication entirely"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_16",
      "question_text_full": "What does a Security Operations Center (SOC) do?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Security Operations",
      "options": [
        "Remove user permissions",
        "Monitor and respond to security incidents centrally",
        "Create encryption keys for developers",
        "Host external phishing sites"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_17",
      "question_text_full": "Which compliance regulation is specific to payment card data?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Compliance & Regulations",
      "options": [
        "GDPR",
        "ISO 27001",
        "PCI-DSS",
        "HIPAA"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "cs_experienced_q_18",
      "question_text_full": "What distinguishes VLAN from VPN?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Network Security",
      "options": [
        "VLAN is for remote secure access",
        "VPN is for logical network isolation",
        "VPN creates encrypted tunnels; VLAN isolates LAN traffic",
        "Both are identical"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "cs_experienced_q_19",
      "question_text_full": "What strategy focuses on data rather than the perimeter?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Data Security",
      "options": [
        "Perimeter-only protection",
        "Data-centric protection",
        "User-based protections only",
        "Static firewall rules"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_20",
      "question_text_full": "What does BIOS-level security typically manage?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "System & Endpoint Security",
      "options": [
        "User passwords",
        "Boot integrity and firmware access",
        "Network segmentation",
        "Application logs"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_21",
      "question_text_full": "Which hacking type involves authorized testing?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Ethical Hacking",
      "options": [
        "Grey Hat",
        "Droid Hat",
        "White Hat",
        "Black Hat"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "cs_experienced_q_22",
      "question_text_full": "What attack exploits file path traversal vulnerabilities?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Web Application Security",
      "options": [
        "XSS",
        "Directory traversal",
        "Phishing",
        "DDoS"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_23",
      "question_text_full": "Which technique counters rootkits?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Malware & Threats",
      "options": [
        "Disabling logs",
        "Using anti-rootkit tools and monitoring stealth behavior",
        "Ignoring kernel processes",
        "Only applying software updates"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_24",
      "question_text_full": "What is central to web server hardening?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "System Hardening",
      "options": [
        "Removing logs entirely",
        "Strengthening SSL/TLS settings and access restrictions",
        "Using default configurations",
        "Disabling firewalls altogether"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_25",
      "question_text_full": "What is HMAC used for?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Cryptography",
      "options": [
        "Malware scanning",
        "Message integrity using keys",
        "Encrypting disk volumes",
        "Logging user access"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_26",
      "question_text_full": "What is a legitimate use of network sniffing tools?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Network Security",
      "options": [
        "To hack passwords",
        "Ethical monitoring and packet analysis",
        "To delete network traffic",
        "Disable firewalls"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_27",
      "question_text_full": "What helps mitigate DDoS attacks effectively?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Network Security",
      "options": [
        "Logging only",
        "Multi-layered defense including filtering and CDNs",
        "Opening more ports",
        "Removing rate limits"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_28",
      "question_text_full": "What can help prevent identity theft?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Identity & Access Management",
      "options": [
        "Removing MFA",
        "Using strong authentication and monitoring",
        "Leaving default credentials",
        "Disabling logs"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_29",
      "question_text_full": "What correctly describes SSL vs HTTPS?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Web Security",
      "options": [
        "SSL is a protocol; HTTPS is HTTP over TLS/SSL",
        "HTTPS is obsolete",
        "SSL is unencrypted HTTP",
        "They are identical"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "cs_experienced_q_30",
      "question_text_full": "What is vital to secure coding against crypto attacks?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Secure Software Development",
      "options": [
        "Ignoring input validation",
        "Validating inputs and sanitizing outputs",
        "Disabling encryption",
        "Removing authentication"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_31",
      "question_text_full": "What is essential in secure API development?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "API Security",
      "options": [
        "No input validation",
        "Authentication and validation of requests",
        "Only using GET requests",
        "Ignoring error handling"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_32",
      "question_text_full": "What is STRIDE used for in threat modeling?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Threat Modeling",
      "options": [
        "Scanning logs",
        "Identifying security threats",
        "Password encryption",
        "Website navigation"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_33",
      "question_text_full": "What is Secure SDLC?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Secure Software Development",
      "options": [
        "Coding without testing",
        "Integrating security throughout development",
        "Ignoring security until deployment",
        "Manual patching only"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_34",
      "question_text_full": "What is true about enterprise IDS/IPS/WAF deployment?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Network Security",
      "options": [
        "They are obsolete",
        "They monitor and protect at different network layers",
        "Only needed for personal networks",
        "They replace each other"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_35",
      "question_text_full": "What is a key aspect to insider threat detection?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Insider Threats",
      "options": [
        "Disabling logs",
        "Monitoring anomalies in trusted behavior",
        "Blocking all internal traffic",
        "Only using perimeter firewalls"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_36",
      "question_text_full": "What is a key consideration in mobile security for enterprises?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Mobile Security",
      "options": [
        "Ignoring app updates",
        "Securing iOS/Android with patching and controls",
        "Only protecting desktops",
        "Disabling VPN"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_37",
      "question_text_full": "What should a security policy enforce?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Security Policy & Governance",
      "options": [
        "Ad-hoc rules",
        "Clear governance and compliance",
        "No documentation",
        "Only physical security"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_38",
      "question_text_full": "What is part of disaster recovery planning?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Disaster Recovery & Business Continuity",
      "options": [
        "Ignoring backups",
        "Ensuring business continuity during incidents",
        "Deleting backups after deployment",
        "Never testing the plan"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_39",
      "question_text_full": "How do you harden Windows or Linux OS?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "System Hardening",
      "options": [
        "Enable default services",
        "Disable unused services and patch regularly",
        "Leave SSH ports open always",
        "Disable logging"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_40",
      "question_text_full": "What is the first step in malware analysis?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Malware Analysis",
      "options": [
        "Ignore samples",
        "Reverse engineer the behavior",
        "Delete the file",
        "Disable antivirus permanently"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_41",
      "question_text_full": "What is crucial when reviewing real-world breach case studies?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Breach Analysis & Lessons Learned",
      "options": [
        "Only focus on attack success",
        "Learn lessons and prevention strategies",
        "Ignore root causes",
        "Only study phishing"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_42",
      "question_text_full": "What’s essential in Kubernetes security?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Cloud Native & Container Security",
      "options": [
        "Disable RBAC",
        "Enable container isolation and RBAC",
        "Ignore cluster updates",
        "Use default credentials"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_43",
      "question_text_full": "What’s a best practice in Terraform IaC security?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Infrastructure as Code Security",
      "options": [
        "Hardcode secrets",
        "Use secure storage for credentials",
        "Disable code reviews",
        "Ignore version control"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_44",
      "question_text_full": "What must be enforced in microservices API security?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Microservices Security",
      "options": [
        "No auth at all",
        "Secure service-to-service authentication",
        "Only use unencrypted REST",
        "Ignore rate limiting"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_45",
      "question_text_full": "What can automation provide in security triage?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Security Automation",
      "options": [
        "Manual only response",
        "Scripted vulnerability review",
        "Remove logging",
        "Increase false positives"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_46",
      "question_text_full": "What is threat hunting?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Threat Hunting",
      "options": [
        "Passive log storage",
        "Proactive search for threats hidden in environment",
        "Disabling SIEM",
        "Remove alerting"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_47",
      "question_text_full": "What makes logging and monitoring effective?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Logging & Monitoring",
      "options": [
        "Ignore log reviews",
        "Structured, persistent, and alerting-enabled logs",
        "Delete logs after 24 hours",
        "No alerting thresholds"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_48",
      "question_text_full": "What is essential for microservices service mesh security?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Microservices Security",
      "options": [
        "No encryption",
        "Encrypted service traffic and identity verification",
        "Ignore policy management",
        "Disable mutual TLS"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_49",
      "question_text_full": "What distinguishes red vs blue teams?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Security Team Roles",
      "options": [
        "Blue team attacks",
        "Red simulates attacks; Blue defends",
        "Both do the same",
        "Neither involve security"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_experienced_q_50",
      "question_text_full": "What do Spectre/Meltdown illustrate?",
      "question_type": "Multiple Choice",
      "difficulty": "Experienced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Hardware & OS Security",
      "options": [
        "Application layer firewalls",
        "CPU side-channel vulnerabilities",
        "Router misconfiguration",
        "Invalid encryption"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_1",
      "question_text_full": "What is the primary goal of Quantum-Safe Cryptography?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Post-Quantum Cryptography",
      "options": [
        "Use classical encryption only",
        "Secure data against quantum computer attacks",
        "Improve wireless network speed",
        "Replace all encryption with hashing"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_2",
      "question_text_full": "Homomorphic Encryption allows which of the following?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Advanced Cryptography",
      "options": [
        "Encryption of only text data",
        "Computation on encrypted data without decrypting it",
        "Faster encryption algorithms",
        "Only one-way encryption"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_3",
      "question_text_full": "Differential Privacy primarily helps to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Privacy Enhancing Technologies",
      "options": [
        "Hide network traffic patterns",
        "Protect individual data privacy in datasets",
        "Encrypt files on disk",
        "Increase password complexity"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_4",
      "question_text_full": "AI-Driven Threat Hunting automates:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "AI/ML in Cybersecurity",
      "options": [
        "Physical security checks",
        "Manual log review",
        "Identification of anomalies in network traffic",
        "Printer configurations"
      ],
      "correct_answers": [
        2
      ]
    },
    {
      "question_id": "cs_advanced_q_5",
      "question_text_full": "Explainable AI (XAI) in cybersecurity helps to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "AI/ML in Cybersecurity",
      "options": [
        "Encrypt data using AI",
        "Make AI decision-making transparent and understandable",
        "Replace human analysts completely",
        "Speed up data transfer"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_6",
      "question_text_full": "Federated learning is a type of:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Privacy Enhancing Technologies",
      "options": [
        "Centralized machine learning",
        "Privacy-preserving AI technique",
        "Password hashing method",
        "Network segmentation strategy"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_7",
      "question_text_full": "What is an example of an adversarial machine learning attack?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "AI/ML in Cybersecurity",
      "options": [
        "SQL Injection",
        "Poisoning training data to mislead AI models",
        "Phishing emails",
        "Man-in-the-middle attack"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_8",
      "question_text_full": "AI-assisted malware analysis helps to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "AI/ML in Cybersecurity",
      "options": [
        "Automate detection of known malware signatures",
        "Disable antivirus software",
        "Slow down network speeds",
        "Replace firewalls"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "cs_advanced_q_9",
      "question_text_full": "Software-Defined Networking (SDN) improves security by:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Network Security",
      "options": [
        "Hardcoding IP addresses",
        "Centralizing network control and policy enforcement",
        "Disabling all traffic monitoring",
        "Increasing physical cabling"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_10",
      "question_text_full": "Zero-Trust Security Architecture requires:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Zero Trust",
      "options": [
        "Trusting all internal network traffic",
        "Verifying every user and device before granting access",
        "No authentication for internal users",
        "Open Wi-Fi networks"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_11",
      "question_text_full": "Multi-tenancy in cloud environments refers to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Cloud Security",
      "options": [
        "Single user per cloud instance",
        "Multiple users sharing the same physical infrastructure securely",
        "Unlimited data storage",
        "Using only public cloud providers"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_12",
      "question_text_full": "Infrastructure as Code (IaC) security focuses on:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "DevSecOps",
      "options": [
        "Manual server configuration",
        "Automating security controls through code templates",
        "Disabling code repositories",
        "Using only hardware firewalls"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_13",
      "question_text_full": "Blockchain security primarily ensures:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Blockchain Security",
      "options": [
        "Fast transaction speeds",
        "Integrity and immutability of transactions",
        "Unlimited user access",
        "Open Wi-Fi"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_14",
      "question_text_full": "Supply chain security mainly addresses risks related to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Supply Chain Security",
      "options": [
        "Internal employee behavior",
        "Third-party vendors and software components",
        "Printer settings",
        "Physical locks"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_15",
      "question_text_full": "What is a major challenge in IoT security?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "IoT Security",
      "options": [
        "High battery life",
        "Limited processing power and updates",
        "Unlimited bandwidth",
        "Physical size of devices"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_16",
      "question_text_full": "Critical infrastructure security focuses on protecting:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Critical Infrastructure Security",
      "options": [
        "Personal computers only",
        "Systems vital to public safety like energy and transportation",
        "Mobile phones exclusively",
        "Social media accounts"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_17",
      "question_text_full": "Ransomware defense best practice includes:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Ransomware Defense",
      "options": [
        "Regular backups and patch management",
        "Ignoring suspicious emails",
        "Disabling firewalls",
        "Using default passwords"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "cs_advanced_q_18",
      "question_text_full": "Dark Web intelligence helps organizations by:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Threat Intelligence",
      "options": [
        "Increasing advertising reach",
        "Identifying threat actors and attack plans",
        "Slowing down networks",
        "Increasing social media followers"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_19",
      "question_text_full": "OSINT in cyber threat intelligence is:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Threat Intelligence",
      "options": [
        "Secret government data",
        "Open source intelligence publicly available information",
        "Encrypted malware",
        "Proprietary antivirus software"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_20",
      "question_text_full": "Biometric authentication risk includes:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Biometric Security",
      "options": [
        "Easily changed passwords",
        "Potential biometric data theft and spoofing",
        "Losing physical tokens",
        "Network latency"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_21",
      "question_text_full": "Which sector has unique cybersecurity challenges due to sensitive data?",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Sector-Specific Security",
      "options": [
        "Agriculture",
        "Healthcare",
        "Retail only",
        "Fast food chains"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_22",
      "question_text_full": "Cyber insurance helps organizations by:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Risk Management",
      "options": [
        "Preventing all attacks",
        "Mitigating financial losses due to cyber incidents",
        "Encrypting data automatically",
        "Storing backups in the cloud"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_23",
      "question_text_full": "Ethical cyber operations require:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Ethical Cybersecurity",
      "options": [
        "Ignoring legal boundaries",
        "Compliance with laws and respect for privacy",
        "Unlimited data access",
        "Bypassing authentication"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_24",
      "question_text_full": "National cybersecurity policy typically governs:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Cyber Policy & Governance",
      "options": [
        "Company dress codes",
        "Cybersecurity standards and incident response at country level",
        "Social media usage",
        "Marketing campaigns"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_25",
      "question_text_full": "Post-Quantum Cryptography aims to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Advanced Cryptography",
      "options": [
        "Speed up classical encryption",
        "Develop algorithms resistant to quantum attacks",
        "Replace symmetric encryption only",
        "Increase network latency"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_26",
      "question_text_full": "Capture-the-Flag (CTF) challenges are designed to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Security Practice & Skills",
      "options": [
        "Teach web development",
        "Test offensive and defensive hacking skills",
        "Increase password length",
        "Manage firewalls"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_27",
      "question_text_full": "Spectre and Meltdown attacks exploit:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Hardware Vulnerabilities",
      "options": [
        "Network protocols",
        "Hardware speculative execution vulnerabilities",
        "User passwords",
        "Web application flaws"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_28",
      "question_text_full": "Kubernetes security requires focus on:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Cloud Native & Container Security",
      "options": [
        "Container image integrity and access controls",
        "Disabling container orchestration",
        "Using only virtual machines",
        "Static IP allocation"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "cs_advanced_q_29",
      "question_text_full": "Microservices security challenges include:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Microservices Security",
      "options": [
        "Lack of APIs",
        "Secure communication and service-to-service authentication",
        "No network traffic",
        "Only one service per server"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_30",
      "question_text_full": "Advanced Persistent Threat (APT) tactics are characterized by:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Threat Actors",
      "options": [
        "Random attacks with no goal",
        "Stealthy, long-term targeted intrusions",
        "Immediate data deletion",
        "Using default passwords"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_31",
      "question_text_full": "SOAR in security refers to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Security Automation",
      "options": [
        "Manual incident analysis",
        "Security automation and orchestration of responses",
        "Password management",
        "Network hardware"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_32",
      "question_text_full": "OSINT tools are primarily used to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Threat Intelligence",
      "options": [
        "Encrypt data",
        "Collect publicly available cyber threat data",
        "Disable malware",
        "Manage firewalls"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_33",
      "question_text_full": "Shift-left security in DevSecOps means:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "DevSecOps",
      "options": [
        "Adding security early in development cycles",
        "Ignoring security until after deployment",
        "Removing automated tests",
        "Disabling firewalls"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "cs_advanced_q_34",
      "question_text_full": "Behavioral analytics can help prevent:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Threat Detection",
      "options": [
        "Network congestion",
        "Identity theft by detecting unusual user behavior",
        "Hardware failures",
        "Slow downloads"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_35",
      "question_text_full": "Cybersecurity ethics includes:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Cybersecurity Ethics",
      "options": [
        "Protecting privacy and avoiding harm",
        "Ignoring data breaches",
        "Sharing all personal data",
        "Hacking competitors"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "cs_advanced_q_36",
      "question_text_full": "Smart city cybersecurity focuses on:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "IoT Security",
      "options": [
        "Protecting urban digital infrastructure and IoT devices",
        "Advertising campaigns",
        "Personal social media security",
        "Gaming networks"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "cs_advanced_q_37",
      "question_text_full": "SCADA security is critical because it:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Critical Infrastructure Security",
      "options": [
        "Controls critical infrastructure systems",
        "Manages web applications",
        "Is unrelated to cybersecurity",
        "Only affects mobile phones"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "cs_advanced_q_38",
      "question_text_full": "Biometric privacy concerns involve:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Biometric Security",
      "options": [
        "Easy password resets",
        "Unauthorized collection and misuse of biometric data",
        "Internet speed",
        "Wi-Fi connectivity"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_39",
      "question_text_full": "GDPR primarily regulates:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Compliance & Regulations",
      "options": [
        "Website layout",
        "Personal data privacy and protection in the EU",
        "Password lengths",
        "Network hardware"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_40",
      "question_text_full": "Forensic readiness in cloud environments ensures:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Cloud Forensics",
      "options": [
        "Fast file downloads",
        "Ability to collect and preserve evidence for investigations",
        "Unlimited storage",
        "Open access to all users"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_41",
      "question_text_full": "AI ethics in cybersecurity promotes:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "AI/ML in Cybersecurity",
      "options": [
        "Transparency, fairness, and accountability in AI systems",
        "Hiding AI decision processes",
        "Ignoring user data",
        "Speeding up encryption"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "cs_advanced_q_42",
      "question_text_full": "Machine learning models help detect insider threats by:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Insider Threat",
      "options": [
        "Monitoring unusual user activity patterns",
        "Blocking all emails",
        "Replacing passwords",
        "Limiting network speed"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "cs_advanced_q_43",
      "question_text_full": "Adaptive Multi-Factor Authentication adjusts access based on:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Authentication",
      "options": [
        "User location and risk factors",
        "Password length only",
        "Firewall settings",
        "Hardware models"
      ],
      "correct_answers": [
        0
      ]
    },
    {
      "question_id": "cs_advanced_q_44",
      "question_text_full": "Red Teaming with AI enhances:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Security Testing",
      "options": [
        "Social media presence",
        "Simulated attack scenarios using AI techniques",
        "Password complexity",
        "VPN speed"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_45",
      "question_text_full": "Tactical AI analytics in SIEM improves:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Security Operations",
      "options": [
        "Manual log review only",
        "Real-time threat detection and response prioritization",
        "Wi-Fi coverage",
        "Software updates"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_46",
      "question_text_full": "Air-gapped networks are used to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Network Security",
      "options": [
        "Provide high-speed internet",
        "Physically isolate critical systems for security",
        "Allow remote access easily",
        "Share files over Wi-Fi"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_47",
      "question_text_full": "Quantum-enabled attack vectors threaten:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Post-Quantum Cryptography",
      "options": [
        "Only physical security",
        "Classical cryptographic algorithms via quantum computation",
        "Network speeds",
        "Password managers"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_48",
      "question_text_full": "Mobile OS exploit research focuses on:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Mobile Security",
      "options": [
        "Increasing battery life",
        "Finding and fixing vulnerabilities in iOS and Android",
        "Replacing hardware",
        "Network cables"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_49",
      "question_text_full": "Biometric authentication security in mobile ecosystems requires:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Biometric Security",
      "options": [
        "Regular password changes",
        "Protection against spoofing and data theft",
        "No encryption",
        "Open Wi-Fi"
      ],
      "correct_answers": [
        1
      ]
    },
    {
      "question_id": "cs_advanced_q_50",
      "question_text_full": "Organizational cybersecurity culture helps to:",
      "question_type": "Multiple Choice",
      "difficulty": "Advanced",
      "depth_of_knowledge": "Recall",
      "domain": "Cybersecurity",
      "points": "10",
      "time": "2-00",
      "topic": "Security Culture",
      "options": [
        "Reduce human-related risks through training and awareness",
        "Replace firewalls",
        "Ignore social engineering",
        "Only focus on hardware"
      ],
      "correct_answers": [
        0
      ]
    }
  ]

class Command(BaseCommand):
    help = 'Import CybersecurityQuestion_Adv'

    def handle(self, *args, **kwargs):
        for q in questions:
            CybersecurityQuestion_Adv.objects.update_or_create(
                question_id=q["question_id"],
                defaults={
                    "question_text_full": q["question_text_full"],
                    "question_type": q["question_type"],
                    "difficulty": q["difficulty"],
                    "depth_of_knowledge": q["depth_of_knowledge"],
                    "domain": q["domain"],
                    "points": q["points"],
                    "time": q["time"],
                    "topic": q["topic"],
                    "options": q["options"],
                    "correct_answers": q["correct_answers"],
                }
            )
        self.stdout.write(self.style.SUCCESS('All advanced cybersecurity questions imported!'))