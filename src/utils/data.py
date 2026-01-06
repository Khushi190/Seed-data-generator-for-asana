"""
Real-world data for generating realistic Asana content
"""

# B2B SaaS Company Names
COMPANY_NAMES = [
    "Acme Corp", "TechFlow", "DataSync", "CloudNest", "AppForge",
    "ByteWorks", "DevHub", "CodeCraft", "SystemX", "LogicLabs"
]

# Common first names (US Census data)
FIRST_NAMES = [
    "James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
    "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
    "Thomas", "Sarah", "Christopher", "Karen", "Charles", "Nancy", "Daniel", "Lisa",
    "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra", "Donald", "Ashley",
    "Steven", "Kimberly", "Paul", "Emily", "Andrew", "Donna", "Joshua", "Michelle",
    "Kenneth", "Carol", "Kevin", "Amanda", "Brian", "Dorothy", "George", "Melissa",
    "Timothy", "Deborah", "Ronald", "Stephanie", "Edward", "Rebecca", "Jason", "Sharon",
    "Jeffrey", "Laura", "Ryan", "Cynthia", "Jacob", "Kathleen", "Gary", "Amy",
    "Nicholas", "Angela", "Eric", "Shirley", "Jonathan", "Anna", "Stephen", "Brenda",
    "Larry", "Pamela", "Justin", "Emma", "Scott", "Nicole", "Brandon", "Helen",
    "Benjamin", "Samantha", "Samuel", "Katherine", "Raymond", "Christine", "Patrick", "Debra",
    "Alexander", "Rachel", "Jack", "Carolyn", "Dennis", "Janet", "Jerry", "Catherine"
]

# Common last names (US Census data)
LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas",
    "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White",
    "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young",
    "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
    "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell",
    "Carter", "Roberts", "Gomez", "Phillips", "Evans", "Turner", "Diaz", "Parker",
    "Cruz", "Edwards", "Collins", "Reyes", "Stewart", "Morris", "Morales", "Murphy",
    "Cook", "Rogers", "Gutierrez", "Ortiz", "Morgan", "Cooper", "Peterson", "Bailey",
    "Reed", "Kelly", "Howard", "Ramos", "Kim", "Cox", "Ward", "Richardson",
    "Watson", "Brooks", "Chavez", "Wood", "James", "Bennett", "Gray", "Mendoza"
]

# Team definitions for B2B SaaS
TEAMS = {
    "Engineering": {
        "teams": ["Frontend Engineering", "Backend Engineering", "Mobile Engineering", 
                 "DevOps", "QA Engineering", "Platform Engineering"],
        "roles": {
            "Software Engineer": 0.50,
            "Senior Software Engineer": 0.30,
            "Staff Engineer": 0.15,
            "Engineering Manager": 0.05
        }
    },
    "Product": {
        "teams": ["Product Management", "Design", "User Research"],
        "roles": {
            "Product Manager": 0.50,
            "Senior Product Manager": 0.30,
            "Director of Product": 0.10,
            "Product Designer": 0.05,
            "UX Researcher": 0.05
        }
    },
    "Sales & Marketing": {
        "teams": ["Growth Marketing", "Content Marketing", "Sales", "Customer Success"],
        "roles": {
            "Marketing Manager": 0.30,
            "Content Writer": 0.20,
            "Growth Analyst": 0.15,
            "Sales Representative": 0.20,
            "Customer Success Manager": 0.15
        }
    },
    "Operations": {
        "teams": ["Finance", "HR", "Legal", "IT Support", "Data Analytics"],
        "roles": {
            "Operations Manager": 0.30,
            "Analyst": 0.30,
            "Coordinator": 0.25,
            "Specialist": 0.15
        }
    }
}

# Project name patterns by type
PROJECT_PATTERNS = {
    "sprint": [
        "Q{q} {year} - Sprint {n}",
        "Sprint {n} - {component}",
        "{team} Sprint {n}"
    ],
    "feature": [
        "Authentication System Rebuild",
        "Payment Integration",
        "Search Optimization",
        "Dashboard Redesign",
        "API v2 Migration",
        "Mobile App Rewrite",
        "Performance Improvements",
        "Security Audit Implementation"
    ],
    "campaign": [
        "Q{q} Lead Gen Campaign",
        "Product Launch - {month}",
        "Content Marketing - Q{q}",
        "Email Campaign Series",
        "Social Media Strategy",
        "SEO Optimization Initiative"
    ],
    "ongoing": [
        "Bug Triage & Fixes",
        "Tech Debt Backlog",
        "Customer Support Issues",
        "Documentation Updates",
        "Code Review Queue"
    ]
}

# Task name components
TASK_COMPONENTS_ENG = [
    "API", "Frontend", "Backend", "Database", "Auth", "UI", "Mobile",
    "Search", "Payment", "Notification", "Dashboard", "Admin Panel"
]

TASK_ACTIONS_ENG = [
    "Fix", "Implement", "Refactor", "Optimize", "Debug", "Test",
    "Deploy", "Review", "Update", "Migrate"
]

TASK_DETAILS_ENG = [
    "timeout issue", "validation logic", "error handling", "caching layer",
    "API endpoints", "user flow", "data model", "integration tests",
    "performance bottleneck", "security vulnerability", "edge cases"
]

TASK_MARKETING = [
    "Design email template",
    "Write blog post",
    "Create social media content",
    "Analyze campaign metrics",
    "Update landing page",
    "Conduct A/B test",
    "Research competitors",
    "Plan content calendar"
]

# Comment templates
COMMENT_TEMPLATES = [
    "Working on this now",
    "This is blocked by {dependency}",
    "LGTM - approved",
    "Can you review when you get a chance?",
    "Should we also consider {aspect}?",
    "Updated with latest feedback",
    "Ready for QA",
    "Deployed to staging",
    "Found an issue with {component}",
    "Meeting scheduled to discuss this",
    "Reassigning to {person}",
    "Almost done, just need to {action}",
    "This is taking longer than expected",
    "Completed and verified",
    "Added documentation"
]

# Section names by project type
SECTION_PATTERNS = {
    "sprint": ["Backlog", "In Progress", "In Review", "Done"],
    "campaign": ["Planning", "In Progress", "Review", "Launched"],
    "ongoing": ["New", "Triaged", "In Progress", "Resolved"],
    "feature": ["To Do", "In Development", "In Review", "Complete"],
    "default": ["To Do", "In Progress", "Done"]
}

# Custom field definitions
CUSTOM_FIELDS = {
    "sprint": [
        {"name": "Priority", "type": "enum", "options": ["Low", "Medium", "High", "Critical"]},
        {"name": "Story Points", "type": "number"},
        {"name": "Sprint", "type": "text"}
    ],
    "campaign": [
        {"name": "Status", "type": "enum", "options": ["Not Started", "In Progress", "Complete"]},
        {"name": "Budget", "type": "number"},
        {"name": "Channel", "type": "enum", "options": ["Email", "Social", "Blog", "Paid"]}
    ],
    "ongoing": [
        {"name": "Severity", "type": "enum", "options": ["Low", "Medium", "High", "Critical"]},
        {"name": "Priority", "type": "enum", "options": ["P0", "P1", "P2", "P3"]}
    ],
    "default": [
        {"name": "Priority", "type": "enum", "options": ["Low", "Medium", "High"]},
        {"name": "Status", "type": "enum", "options": ["Not Started", "In Progress", "Complete"]}
    ]
}

# Tag names
TAG_NAMES = [
    "urgent", "important", "bug", "feature", "documentation", "security",
    "performance", "ui", "backend", "frontend", "mobile", "api",
    "needs-review", "blocked", "technical-debt", "q1-okr", "q2-okr"
]

# Asana colors
ASANA_COLORS = ["red", "orange", "yellow", "green", "blue", "purple", "pink", "gray"]