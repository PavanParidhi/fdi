from django.core.management.base import BaseCommand
from employer_app.models import CybersecurityQuestion

QUESTIONS = [
    {
        "question_text": "What is data compression in cybersecurity?",
        "option_a": "A technique for compressing information for storage",
        "option_b": "A method to encrypt passwords",
        "option_c": "A way to hide malware",
        "option_d": "A technique to speed up internet",
        "answer": "a"
    },
    {
        "question_text": "What is the difference between symmetric and asymmetric encryption?",
        "option_a": "Symmetric uses different keys; Asymmetric uses same key",
        "option_b": "Symmetric uses same key; Asymmetric uses different keys",
        "option_c": "Symmetric is faster; Asymmetric is slower",
        "option_d": "Symmetric is for text; Asymmetric is for images",
        "answer": "b"
    },
    {
        "question_text": "What is the difference between IDS and IPS?",
        "option_a": "IDS detects intrusions and prevents them; IPS only detects",
        "option_b": "IDS only detects; IPS detects and prevents intrusions",
        "option_c": "IDS is for networks; IPS is for hosts",
        "option_d": "IDS is free; IPS is paid",
        "answer": "b"
    },
    {
        "question_text": "What does CIA stand for in cybersecurity?",
        "option_a": "Control, Identity, Access",
        "option_b": "Confidentiality, Integrity, Availability",
        "option_c": "Computer, Internet, Application",
        "option_d": "Code, Input, Algorithm",
        "answer": "b"
    },
    {
        "question_text": "What is the difference between hashing and encryption?",
        "option_a": "Both can be reversed",
        "option_b": "Hashing can be reversed; encryption cannot",
        "option_c": "Encryption can be reversed; hashing cannot",
        "option_d": "Neither can be reversed",
        "answer": "c"
    },
    {
        "question_text": "What is the purpose of HTTPS?",
        "option_a": "Enhancing web page speed",
        "option_b": "Securing data transmission over the web",
        "option_c": "Compressing website files",
        "option_d": "Caching web content",
        "answer": "b"
    },
    {
        "question_text": "What is the difference between Penetration Testing and Vulnerability Assessment?",
        "option_a": "PT finds and reports issues; VA fixes them",
        "option_b": "PT actively exploits vulnerabilities; VA only identifies them",
        "option_c": "PT is automated; VA is manual",
        "option_d": "PT is for networks; VA is for applications",
        "answer": "b"
    },
    {
        "question_text": "What is the correct order of TCP three-way handshake?",
        "option_a": "ACK → SYN → SYN-ACK",
        "option_b": "SYN → SYN-ACK → ACK",
        "option_c": "SYN-ACK → SYN → ACK",
        "option_d": "ACK → SYN-ACK → SYN",
        "answer": "b"
    },
    {
        "question_text": "Which HTTP status code indicates informational responses?",
        "option_a": "1xx",
        "option_b": "2xx",
        "option_c": "3xx",
        "option_d": "4xx",
        "answer": "a"
    },
    {
        "question_text": "What is the purpose of SPF records in email security?",
        "option_a": "To trace viruses in email",
        "option_b": "To prevent email spoofing and phishing",
        "option_c": "To encrypt email content",
        "option_d": "To compress email attachments",
        "answer": "b"
    },
    {
        "question_text": "What is the difference between HIDS and NIDS?",
        "option_a": "HIDS works on networks; NIDS on hosts",
        "option_b": "HIDS works on hosts; NIDS on networks",
        "option_c": "HIDS is hardware; NIDS is software",
        "option_d": "HIDS is free; NIDS is paid",
        "answer": "b"
    },
    {
        "question_text": "What is the purpose of SSH in cybersecurity?",
        "option_a": "Enabling remote administration",
        "option_b": "Securing remote access to systems",
        "option_c": "Speeding up file transfers",
        "option_d": "Compressing data",
        "answer": "b"
    },
    {
        "question_text": "What is the purpose of packet sniffing?",
        "option_a": "Analyze network traffic",
        "option_b": "Block malicious traffic",
        "option_c": "Encrypt data packets",
        "option_d": "Compress network data",
        "answer": "a"
    },
    {
        "question_text": "What is the best practice for securing SSH access?",
        "option_a": "Disabling root remote access",
        "option_b": "Using key-based authentication",
        "option_c": "Using default passwords",
        "option_d": "Allowing all users to access",
        "answer": "b"
    },
    {
        "question_text": "What is data encryption in transit?",
        "option_a": "Data shared through encrypted channels",
        "option_b": "Data stored in encrypted format",
        "option_c": "Data compressed for storage",
        "option_d": "Data backed up to cloud",
        "answer": "a"
    },
    {
        "question_text": "What is the most common type of cyber attack?",
        "option_a": "Malware",
        "option_b": "Phishing",
        "option_c": "DDoS",
        "option_d": "SQL Injection",
        "answer": "b"
    },
    {
        "question_text": "How can you prevent automated bot attacks?",
        "option_a": "Using CAPTCHA",
        "option_b": "Using strong passwords",
        "option_c": "Using antivirus software",
        "option_d": "Using firewalls",
        "answer": "a"
    },
    {
        "question_text": "What is the purpose of a firewall?",
        "option_a": "Closing all ports on a server",
        "option_b": "Controlling network traffic based on security rules",
        "option_c": "Encrypting all data",
        "option_d": "Compressing network traffic",
        "answer": "b"
    },
    {
        "question_text": "How many layers are in the OSI model?",
        "option_a": "5",
        "option_b": "6",
        "option_c": "7",
        "option_d": "8",
        "answer": "c"
    },
    {
        "question_text": "What is the purpose of a VPN?",
        "option_a": "Speeding up internet",
        "option_b": "Creating secure, encrypted connections over public networks",
        "option_c": "Compressing data",
        "option_d": "Blocking ads",
        "answer": "b"
    },
    {
        "question_text": "What is the difference between threat and vulnerability?",
        "option_a": "Threat is a risk of vulnerability; vulnerability is harmless",
        "option_b": "Threat is potential harm; vulnerability is a weakness",
        "option_c": "Threat is software; vulnerability is hardware",
        "option_d": "Threat is external; vulnerability is internal",
        "answer": "b"
    },
    {
        "question_text": "What is a common cause of security vulnerabilities?",
        "option_a": "Using old browsers",
        "option_b": "Not updating software regularly",
        "option_c": "Using strong passwords",
        "option_d": "Using antivirus software",
        "answer": "b"
    },
    {
        "question_text": "What is the purpose of ethical hacking?",
        "option_a": "Exploit systems for malicious purposes",
        "option_b": "Identify and fix security vulnerabilities",
        "option_c": "Steal sensitive data",
        "option_d": "Disrupt services",
        "answer": "b"
    },
    {
        "question_text": "When should security testing be performed?",
        "option_a": "Only after attacks",
        "option_b": "Regularly throughout development and deployment",
        "option_c": "Only before deployment",
        "option_d": "Only when requested",
        "answer": "b"
    },
    {
        "question_text": "What is the first step in incident response?",
        "option_a": "Update antivirus software",
        "option_b": "Identify and contain the incident",
        "option_c": "Delete all files",
        "option_d": "Restart the system",
        "answer": "b"
    },
    {
        "question_text": "What is a man-in-the-middle attack?",
        "option_a": "Hacker disrupts communication between client and server",
        "option_b": "Hacker intercepts and potentially alters communication",
        "option_c": "Hacker steals passwords",
        "option_d": "Hacker deletes files",
        "answer": "b"
    },
    {
        "question_text": "What is the purpose of load balancing in security?",
        "option_a": "Load balancing",
        "option_b": "Distribute traffic and prevent DDoS attacks",
        "option_c": "Encrypt data",
        "option_d": "Compress files",
        "answer": "b"
    },
    {
        "question_text": "What is the purpose of SSL certificates?",
        "option_a": "Boosting website SEO",
        "option_b": "Establishing secure, encrypted connections",
        "option_c": "Compressing website data",
        "option_d": "Caching website content",
        "answer": "b"
    },
    {
        "question_text": "What is the purpose of ARP in networking?",
        "option_a": "Mapping MAC address to IP address",
        "option_b": "Resolving IP addresses to MAC addresses",
        "option_c": "Encrypting network traffic",
        "option_d": "Compressing data packets",
        "answer": "b"
    },
    {
        "question_text": "What is the purpose of a DMZ?",
        "option_a": "Allows all access to internal ports",
        "option_b": "Provides a buffer zone between internal and external networks",
        "option_c": "Encrypts all traffic",
        "option_d": "Compresses network data",
        "answer": "b"
    },
    {
        "question_text": "Which protocol operates at the Internet layer in the TCP/IP model?",
        "option_a": "FTP",
        "option_b": "TCP",
        "option_c": "IP",
        "option_d": "PPP",
        "answer": "c"
    },
    {
        "question_text": "What does the term 'botnet' refer to?",
        "option_a": "Malware that erases data",
        "option_b": "Group of bots used to automate cyberattacks",
        "option_c": "Antivirus software update tool",
        "option_d": "A Linux process monitor",
        "answer": "b"
    },
    {
        "question_text": "What purpose do salted hashes serve in cybersecurity?",
        "option_a": "To speed up encryption",
        "option_b": "To enable reversible encryption",
        "option_c": "To protect against dictionary and hash attacks",
        "option_d": "To log user activity",
        "answer": "c"
    },
    {
        "question_text": "How does TLS differ from SSL?",
        "option_a": "SSL is newer than TLS",
        "option_b": "TLS offers better security features than SSL",
        "option_c": "TLS is only used for FTP",
        "option_d": "SSL encrypts video only",
        "answer": "b"
    },
    {
        "question_text": "What does the term 'data in transit' mean?",
        "option_a": "Stored data on local drive",
        "option_b": "Data being deleted",
        "option_c": "Data moving from one point to another",
        "option_d": "Archived files",
        "answer": "c"
    },
    {
        "question_text": "Which of the following best describes 2FA?",
        "option_a": "A backup server",
        "option_b": "Anti-virus software",
        "option_c": "Multi-layer authentication requiring extra verification step",
        "option_d": "Cloud storage method",
        "answer": "c"
    },
    {
        "question_text": "What does Cognitive Cybersecurity involve?",
        "option_a": "Manual security updates",
        "option_b": "Data mining and AI to simulate human threat detection",
        "option_c": "Keyboard encryption",
        "option_d": "File compression and backups",
        "answer": "b"
    },
    {
        "question_text": "Which of the following distinguishes VPN from VLAN?",
        "option_a": "Encrypting data in transit",
        "option_b": "Grouping workstations physically",
        "option_c": "Using MAC filtering",
        "option_d": "Allowing only wireless communication",
        "answer": "a"
    },
    {
        "question_text": "How would you define phishing in cybersecurity?",
        "option_a": "Encrypting passwords using hashes",
        "option_b": "Masking URLs for speed",
        "option_c": "Tricking users to disclose sensitive information",
        "option_d": "Optimizing server connections",
        "answer": "c"
    },
    {
        "question_text": "Which of the following helps prevent SQL Injection attacks?",
        "option_a": "Allowing direct SQL access",
        "option_b": "Using prepared statements and input validation",
        "option_c": "Sending raw queries from UI",
        "option_d": "Storing passwords in plain text",
        "answer": "b"
    }
]

class Command(BaseCommand):
    help = 'Import cybersecurity questions'

    def handle(self, *args, **kwargs):
        for i, q in enumerate(QUESTIONS, 1):
            # Convert the old format to the new JSON format
            options = [
                q["option_a"],
                q["option_b"], 
                q["option_c"],
                q["option_d"]
            ]
            
            # Convert answer letter to index (a=0, b=1, c=2, d=3)
            answer_map = {"a": 0, "b": 1, "c": 2, "d": 3}
            correct_answer_index = answer_map.get(q["answer"], 0)
            
            CybersecurityQuestion.objects.create(
                question_id=f"CS_{i:03d}",
                question_text_full=q["question_text"],
                question_type="MCQ",
                difficulty="Intermediate",
                depth_of_knowledge="Skill",
                domain="TECH",
                points="2",
                time="5",
                topic="Cybersecurity",
                options=options,
                correct_answers=[correct_answer_index]
            )
        self.stdout.write(self.style.SUCCESS('All 40 cybersecurity questions imported!'))