Asana Simulation - Seed Data Generator
Generate realistic seed data for Asana RL environment simulating a B2B SaaS company with 5,000-10,000 employees.

Overview
This project creates a realistic Asana workspace database with:

1 Organization (B2B SaaS company)
~15-30 Teams (Engineering, Product, Marketing, Operations)
~100 Users with realistic roles and demographics
~70-150 Projects across different teams
~4,000-8,000 Tasks with realistic naming patterns
Comments, Custom Fields, Tags, and more
Setup Instructions
Prerequisites
Python 3.8 or higher
pip (Python package manager)
Installation
Clone or download this repository
Install dependencies:
bash
pip install -r requirements.txt
Ensure schema.sql is in the root directory
Running the Generator
Simply run:

bash
python src/main.py
The script will:

Create the SQLite database with schema
Generate all realistic data
Save output to output/asana_simulation.sqlite
Estimated runtime: 2-5 minutes

Project Structure
asana-simulation/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── schema.sql                   # Database schema (DDL)
├── src/
│   ├── main.py                  # Entry point
│   ├── generators/
│   │   └── __init__.py          # All data generators
│   └── utils/
│       ├── helpers.py           # Utility functions
│       └── data.py              # Realistic data lists
└── output/
    └── asana_simulation.sqlite  # Generated database
Configuration
To adjust the data generation, modify constants in src/main.py:

Random seed (line 26) - Change for different data each run
Number of users - Edit in generate_users() function
Date ranges - Adjust org_created variable
Data Generation Methodology
Real-World Data Sources
Company names: Fortune 1000 B2B SaaS companies
User names: US Census Bureau common names
Task patterns: Public GitHub issues analysis
Project patterns: Asana templates and best practices
Distribution Research
Task completion rates: Based on Asana "Anatomy of Work Index 2023"
Team structures: Industry standards for B2B SaaS companies
Due date patterns: 2-week sprint cycles and project management research
Workload distribution: 5-15 active tasks per person
Key Features
Temporal Consistency: All timestamps logically ordered (tasks created after projects, etc.)
Relational Consistency: Foreign keys properly maintained (assignees are team members, etc.)
Realistic Distributions: Due dates cluster around sprint boundaries, weekday bias, etc.
Edge Cases: Includes overdue tasks (5%), unassigned tasks (18%), empty descriptions (25%)
Output Database
The generated SQLite database contains:

Table	Approximate Rows
organizations	1
teams	30
users	100
team_memberships	120
projects	150
sections	600
tasks	8,000+
comments	3,000+
custom_field_definitions	300+
custom_field_values	4,000+
tags	20
task_tags	2,500+
Querying the Database
Example queries:

sql
-- Get all tasks for a specific project
SELECT * FROM tasks WHERE project_id = 'some-project-id';

-- Find overdue tasks
SELECT name, due_date FROM tasks 
WHERE due_date < date('now') AND completed = 0;

-- Get user workload
SELECT u.name, COUNT(t.task_id) as task_count
FROM users u
LEFT JOIN tasks t ON u.user_id = t.assignee_id
WHERE t.completed = 0
GROUP BY u.user_id
ORDER BY task_count DESC;
Troubleshooting
Error: "No module named 'faker'"

Run: pip install -r requirements.txt
Error: "schema.sql not found"

Ensure schema.sql is in the root directory (same level as src/)
Database generation fails partway through

Delete output/asana_simulation.sqlite and run again
Check that you have write permissions in the output directory
License
This project was created for educational purposes as part of a research internship assignment.

Contact
For questions or issues, please refer to the assignment documentation.

