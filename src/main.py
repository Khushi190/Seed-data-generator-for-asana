"""
Asana Simulation - Main Entry Point
Generates realistic seed data for Asana RL environment
"""

import sqlite3
import os
from pathlib import Path
from datetime import datetime, timedelta
import random

# Import all generators from combined module
from generators import (
    generate_organization, generate_teams, generate_users,
    generate_team_memberships, generate_projects, generate_sections,
    generate_tasks, generate_comments, generate_custom_fields, generate_tags
)

def initialize_database():
    """Creates SQLite database and initializes schema"""
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    
    db_path = output_dir / "asana_simulation.sqlite"
    schema_path = Path("schema.sql")
    
    # Remove existing database
    if db_path.exists():
        os.remove(db_path)
        print(f"✓ Removed existing database")
    
    # Create new database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Read and execute schema
    print("✓ Reading schema.sql...")
    with open(schema_path, 'r') as f:
        schema_sql = f.read()
    
    print("✓ Creating tables...")
    cursor.executescript(schema_sql)
    conn.commit()
    
    print(f"✓ Database initialized at {db_path}\n")
    return conn

def main():
    """Main execution flow"""
    print("=" * 70)
    print("ASANA SIMULATION - SEED DATA GENERATOR")
    print("=" * 70)
    print()
    
    # Set random seed for reproducibility
    random.seed(42)
    
    # Initialize database
    conn = initialize_database()
    
    # Define time parameters
    org_created = datetime.now() - timedelta(days=random.randint(540, 730))  # 18-24 months ago
    current_time = datetime.now()
    
    print("GENERATING DATA...")
    print("-" * 70)
    
    # Step 1: Generate Organization
    print("\n[1/9] Generating organization...")
    org_id = generate_organization(conn, org_created)
    print(f"✓ Created organization: {org_id}")
    
    # Step 2: Generate Teams
    print("\n[2/9] Generating teams...")
    teams = generate_teams(conn, org_id, org_created)
    print(f"✓ Created {len(teams)} teams")
    
    # Step 3: Generate Users
    print("\n[3/9] Generating users...")
    users = generate_users(conn, org_id, org_created, current_time)
    print(f"✓ Created {len(users)} users")
    
    # Step 4: Generate Team Memberships
    print("\n[4/9] Generating team memberships...")
    memberships = generate_team_memberships(conn, users, teams)
    print(f"✓ Created {len(memberships)} team memberships")
    
    # Step 5: Generate Projects
    print("\n[5/9] Generating projects...")
    projects = generate_projects(conn, teams, users, org_created, current_time)
    print(f"✓ Created {len(projects)} projects")
    
    # Step 6: Generate Sections
    print("\n[6/9] Generating sections...")
    sections = generate_sections(conn, projects)
    print(f"✓ Created {len(sections)} sections")
    
    # Step 7: Generate Tasks
    print("\n[7/9] Generating tasks...")
    tasks = generate_tasks(conn, projects, sections, users, org_created, current_time)
    print(f"✓ Created {len(tasks)} tasks")
    
    # Step 8: Generate Comments
    print("\n[8/9] Generating comments...")
    comments = generate_comments(conn, tasks, users, current_time)
    print(f"✓ Created {len(comments)} comments")
    
    # Step 9: Generate Custom Fields & Tags
    print("\n[9/9] Generating custom fields and tags...")
    generate_custom_fields(conn, projects, tasks)
    generate_tags(conn, org_id, tasks, org_created)
    print(f"✓ Created custom fields and tags")
    
    # Commit and close
    conn.commit()
    conn.close()
    
    print("\n" + "=" * 70)
    print("✓ DATABASE GENERATION COMPLETE!")
    print("=" * 70)
    print(f"\nOutput: output/asana_simulation.sqlite")
    print("\nData Summary:")
    print(f"  - Users: {len(users)}")
    print(f"  - Teams: {len(teams)}")
    print(f"  - Projects: {len(projects)}")
    print(f"  - Tasks: {len(tasks)}")
    print(f"  - Comments: {len(comments)}")

if __name__ == "__main__":
    main()