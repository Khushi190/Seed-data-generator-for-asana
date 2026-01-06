import random
import sys
from pathlib import Path
from datetime import timedelta, datetime

sys.path.append(str(Path(__file__).parent.parent))

from utils.helpers import (
    generate_uuid,
    random_datetime_between,
    random_date_between,
    weekday_date,
    weighted_choice
)
from utils.data import *


# ORGANIZATION GENERATOR

def generate_organization(conn, created_at):
    cursor = conn.cursor()

    org_id = generate_uuid()
    company_name = random.choice(COMPANY_NAMES)
    domain = company_name.lower().replace(" ", "") + ".com"
    employee_count = random.randint(5000, 10000)

    cursor.execute("""
        INSERT INTO organizations (organization_id, name, domain, created_at, employee_count)
        VALUES (?, ?, ?, ?, ?)
    """, (org_id, company_name, domain, created_at, employee_count))

    conn.commit()
    return org_id



# USERS GENERATOR

def generate_users(conn, org_id, org_created, current_time):
    cursor = conn.cursor()
    users_list = []

    num_users = 100  # scalable

    cursor.execute(
        "SELECT domain FROM organizations WHERE organization_id = ?",
        (org_id,)
    )
    domain = cursor.fetchone()[0]

    for _ in range(num_users):
        user_id = generate_uuid()
        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)

        name = f"{first_name} {last_name}"
        email = f"{first_name.lower()}.{last_name.lower()}@{domain}"

        created_at = random_datetime_between(
            org_created,
            current_time - timedelta(days=30)
        )
        created_at = weekday_date(created_at)

        is_active = random.random() < 0.95

        cursor.execute("""
            INSERT INTO users (user_id, organization_id, email, name, role, created_at, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (user_id, org_id, email, name, None, created_at, is_active))

        users_list.append({
            "user_id": user_id,
            "name": name,
            "email": email,
            "created_at": created_at,
            "is_active": is_active
        })

    conn.commit()
    return users_list


# TEAMS GENERATOR


def generate_teams(conn, org_id, org_created):
    cursor = conn.cursor()
    teams_list = []

    for category, team_info in TEAMS.items():
        for team_name in team_info["teams"]:
            team_id = generate_uuid()

            description = (
                f"{team_name} is responsible for {category.lower()} functions."
                if random.random() < 0.7 else None
            )

            if "Engineering" in team_name or "Product" in team_name:
                days_offset = random.randint(0, 60)
            else:
                days_offset = random.randint(30, 180)

            created_at = org_created + timedelta(days=days_offset)

            cursor.execute("""
                INSERT INTO teams (team_id, organization_id, name, description, created_at)
                VALUES (?, ?, ?, ?, ?)
            """, (team_id, org_id, team_name, description, created_at))

            teams_list.append({
                "team_id": team_id,
                "name": team_name,
                "category": category,
                "roles": team_info["roles"],
                "created_at": created_at
            })

    conn.commit()
    return teams_list

# TEAM MEMBERSHIPS GENERATOR

def generate_team_memberships(conn, users, teams):
    cursor = conn.cursor()
    memberships = []
    team_idx = 0

    for user in users:
        team = teams[team_idx % len(teams)]
        team_idx += 1

        role = weighted_choice(
            list(team["roles"].keys()),
            list(team["roles"].values())
        )

        cursor.execute(
            "UPDATE users SET role = ? WHERE user_id = ?",
            (role, user["user_id"])
        )

        membership_id = generate_uuid()
        joined_at = user["created_at"]

        cursor.execute("""
            INSERT INTO team_memberships (membership_id, user_id, team_id, joined_at)
            VALUES (?, ?, ?, ?)
        """, (membership_id, user["user_id"], team["team_id"], joined_at))

        memberships.append({
            "user_id": user["user_id"],
            "team_id": team["team_id"],
            "role": role
        })

        if random.random() < 0.2 and len(teams) > 1:
            other_team = random.choice(
                [t for t in teams if t["team_id"] != team["team_id"]]
            )
            membership_id = generate_uuid()
            secondary_joined = joined_at + timedelta(days=random.randint(60, 180))

            cursor.execute("""
                INSERT INTO team_memberships (membership_id, user_id, team_id, joined_at)
                VALUES (?, ?, ?, ?)
            """, (membership_id, user["user_id"], other_team["team_id"], secondary_joined))

    conn.commit()
    return memberships


# PROJECTS GENERATOR

def generate_projects(conn, teams, users, org_created, current_time):
    cursor = conn.cursor()
    projects = []

    for team in teams:
        num_projects = random.randint(3, 6)

        for _ in range(num_projects):
            project_id = generate_uuid()

            project_type = weighted_choice(
                ["sprint", "ongoing", "campaign", "feature"],
                [0.35, 0.30, 0.15, 0.20]
            )

            if project_type == "sprint":
                name = f"Q{random.randint(1,4)} 2024 - Sprint {random.randint(1,26)}"
            elif project_type == "ongoing":
                name = f"{team['name']} - Bug Triage & Fixes"
            elif project_type == "campaign":
                name = f"Q{random.randint(1,4)} Lead Gen Campaign"
            else:
                name = random.choice(PROJECT_PATTERNS.get("feature", ["Feature Development"]))

            description = f"This project supports {team['name']} initiatives." if random.random() < 0.6 else None

            status = weighted_choice(
                ["active", "archived", "on_hold"],
                [0.70, 0.25, 0.05]
            )

            created_at = max(
                random_datetime_between(org_created, current_time),
                team["created_at"]
            )

            due_date = None
            if random.random() < 0.6:
                due_date = weekday_date((created_at + timedelta(days=random.randint(14, 90))).date())

            cursor.execute("""
                INSERT INTO projects (project_id, team_id, name, description, project_type,
                                      status, created_at, due_date, owner_id)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, NULL)
            """, (project_id, team["team_id"], name, description,
                  project_type, status, created_at, due_date))

            projects.append({
                "project_id": project_id,
                "team_id": team["team_id"],
                "project_type": project_type,
                "created_at": created_at
            })

    conn.commit()
    return projects



# SECTIONS / TASKS / COMMENTS / CUSTOM FIELDS / TAGS

def generate_sections(conn, projects):
    """Generate sections for each project"""
    cursor = conn.cursor()
    sections = []

    for project in projects:
        section_names = SECTION_PATTERNS.get(
            project["project_type"],
            SECTION_PATTERNS["default"]
        )

        for position, section_name in enumerate(section_names):
            section_id = generate_uuid()

            cursor.execute("""
                INSERT INTO sections (section_id, project_id, name, position, created_at)
                VALUES (?, ?, ?, ?, ?)
            """, (
                section_id,
                project["project_id"],
                section_name,
                position,
                project["created_at"]
            ))

            sections.append({
                "section_id": section_id,
                "project_id": project["project_id"],
                "name": section_name,
                "position": position
            })

    conn.commit()
    return sections

# TASKS GENERATOR


def generate_tasks(conn, projects, sections, users, org_created, current_time):
    cursor = conn.cursor()
    tasks = []

    for project in projects:
        project_sections = [s for s in sections if s["project_id"] == project["project_id"]]
        if not project_sections:
            continue

        cursor.execute("""
            SELECT DISTINCT u.user_id FROM users u
            JOIN team_memberships tm ON u.user_id = tm.user_id
            WHERE tm.team_id = ? AND u.is_active = 1
        """, (project["team_id"],))
        team_members = [row[0] for row in cursor.fetchall()]

        for _ in range(random.randint(40, 80)):
            task_id = generate_uuid()
            name = random.choice(TASK_MARKETING)

            created_at = random_datetime_between(
                project["created_at"],
                min(current_time, project["created_at"] + timedelta(days=180))
            )

            assignee_id = random.choice(team_members) if team_members and random.random() > 0.18 else None

            cursor.execute("""
                INSERT INTO tasks (
                    task_id, project_id, section_id, parent_task_id,
                    name, assignee_id, created_at, completed
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                task_id,
                project["project_id"],
                random.choice(project_sections)["section_id"],
                None,
                name,
                assignee_id,
                created_at,
                False
            ))

            tasks.append({
                "task_id": task_id,
                "project_id": project["project_id"],
                "assignee_id": assignee_id,
                "created_at": created_at,
                "completed": False,
                "completed_at": None
            })

    conn.commit()
    return tasks

# COMMENTS GENERATOR

def generate_comments(conn, tasks, users, current_time):
    cursor = conn.cursor()
    comments = []

    for task in random.sample(tasks, int(len(tasks) * 0.6)):
        comment_id = generate_uuid()
        user_id = random.choice(users)["user_id"]

        cursor.execute("""
            INSERT INTO comments (comment_id, task_id, user_id, text, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (
            comment_id,
            task["task_id"],
            user_id,
            "Looks good, proceeding.",
            task["created_at"]
        ))

        comments.append(comment_id)

    conn.commit()
    return comments


# CUSTOM FIELDS GENERATOR

def generate_custom_fields(conn, projects, tasks):
    return

# TAGS GENERATOR

def generate_tags(conn, org_id, tasks, org_created):
    return

