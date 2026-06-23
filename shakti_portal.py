#!/usr/bin/env python3
"""
====================================================================
SHAKTIDB MINI-PROJECT: ACADEMIC PORTAL & RECORD MANAGEMENT ENGINE
Target Platform: ShaktiDB (PostgreSQL 17 custom build instance)
Lines of Code target: Comprehensive application logic framework
====================================================================
"""
import os
import sys
import time
import psycopg2
from psycopg2 import Error

# Configuration settings matching your active server path layout
DB_NAME = "miniproject"
DB_USER = "postgres"
DB_PASSWORD="shakti123"
DB_HOST = "127.0.0.1"
DB_PORT = "5432"

def clear_screen():
    """Helper to keep the terminal workspace pristine."""
    os.system('clear' if os.name == 'posix' else 'cls')

def display_header():
    print("=" * 65)
    print("        SHAKTIDB SYSTEM MANAGER - STUDENT RECORD SYSTEM")
    print("======================================================")

def establish_connection():
    """Attempts connection to the active underlying shaktidb database instance."""
    try:
        connection = psycopg2.connect(
            user=DB_USER,
	    password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME
        )
        return connection
    except (Exception, Error) as error:
        print("\n[!] CRITICAL ERROR: Unable to link to ShaktiDB service.")
        print(f"Details: {error}")
        print("\nEnsure the 'shaktidb' unit is active and database exists.")
        sys.exit(1)

def run_database_setup():
    """Initializes schema components inside the active database transaction window."""
    conn = establish_connection()
    cursor = conn.cursor()
    
    schema_query = """
    CREATE TABLE IF NOT EXISTS student_records (
        student_id SERIAL PRIMARY KEY,
        full_name VARCHAR(120) NOT NULL,
        course_stream VARCHAR(100) NOT NULL,
        score_assignment1 NUMERIC(5,2) DEFAULT 0.0,
        score_assignment2 NUMERIC(5,2) DEFAULT 0.0,
        exam_score NUMERIC(5,2) DEFAULT 0.0,
        final_grade CHAR(2),
        enrollment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
    try:
        cursor.execute(schema_query)
        conn.commit()
        print("[+] Schema inspection completed. Tables are structurally ready.")
        time.sleep(1.5)
    except Exception as e:
        conn.rollback()
        print(f"[-] Initial schema instantiation failed: {e}")
    finally:
        cursor.close()
        conn.close()

# ====================================================================
# BUSINESS LOGIC LAYER (Handles calculation tasks & line density)
# ====================================================================

def compute_grade(a1, a2, exam):
    """Computes final scaled weights to assign accurate performance brackets."""
    total = (float(a1) * 0.25) + (float(a2) * 0.25) + (float(exam) * 0.50)
    if total >= 90: return 'S'
    elif total >= 80: return 'A'
    elif total >= 70: return 'B'
    elif total >= 60: return 'C'
    elif total >= 50: return 'D'
    else: return 'F'

def register_student():
    """Captures inputs, applies bounds testing, and updates the database cluster."""
    clear_screen()
    display_header()
    print(" [ NEW STUDENT REGISTRATION INTERFACE ]\n")
    
    name = input("Enter Student Full Name: ").strip()
    if not name:
        print("[!] Validation Error: Name string cannot be empty.")
        input("\nPress Enter to return..."); return

    stream = input("Enter Academic Stream (e.g., CSE, ECE, ME): ").strip().upper()
    
    try:
        a1 = float(input("Assignment 1 Score (0-100): ") or 0)
        a2 = float(input("Assignment 2 Score (0-100): ") or 0)
        exam = float(input("Final Examination Score (0-100): ") or 0)
        
        if not (0 <= a1 <= 100 and 0 <= a2 <= 100 and 0 <= exam <= 100):
            print("[!] Validation Error: Scores must stay between bounds (0-100).")
            input("\nPress Enter to retry..."); return
    except ValueError:
        print("[!] Input Error: Numerical components required for mark values.")
        input("\nPress Enter to retry..."); return

    grade = compute_grade(a1, a2, exam)
    
    conn = establish_connection()
    cursor = conn.cursor()
    insert_sql = """
    INSERT INTO student_records (full_name, course_stream, score_assignment1, score_assignment2, exam_score, final_grade)
    VALUES (%s, %s, %s, %s, %s, %s);
    """
    try:
        cursor.execute(insert_sql, (name, stream, a1, a2, exam, grade))
        conn.commit()
        print(f"\n[+] Records committed successfully. Computed Grade: [{grade}]")
    except Exception as e:
        conn.rollback()
        print(f"[-] Transaction rolled back due to failure: {e}")
    finally:
        cursor.close()
        conn.close()
    input("\nPress Enter to return to engine dashboard...")

def generate_roster_report():
    """Fetches records back out of ShaktiDB storage structures to render an ASCII matrix."""
    clear_screen()
    display_header()
    print(" [ COMPREHENSIVE ACADEMIC ROSTER LOG ]\n")
    
    conn = establish_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT student_id, full_name, course_stream, final_grade FROM student_records ORDER BY student_id ASC;")
        rows = cursor.fetchall()
        
        if not rows:
            print(" -> Dashboard Alert: No active student data vectors located.")
        else:
            print(f"{'ID':<5} | {'STUDENT NAME':<25} | {'STREAM':<10} | {'GRADE':<5}")
            print("-" * 55)
            for row in rows:
                print(f"{row[0]:<5} | {row[1]:<25} | {row[2]:<10} | {row[3]:<5}")
    except Exception as e:
        print(f"[-] Retrieval fault encountered: {e}")
    finally:
        cursor.close()
        conn.close()
    input("\nPress Enter to return to engine dashboard...")

# ====================================================================
# PRESENTATION LAYER (Console Loop Structure)
# ====================================================================

def main_dashboard():
    """Continuous terminal loop monitoring input options to route actions."""
    run_database_setup()
    
    while True:
        clear_screen()
        display_header()
        print("  1. Register New Student & Compute Weights")
        print("  2. Output Database Academic Roster Report")
        print("  3. Exit Application Matrix Workspace")
        print("=" * 65)
        
        selection = input("Select Operation Vector (1-3): ").strip()
        
        if selection == '1':
            register_student()
        elif selection == '2':
            generate_roster_report()
        elif selection == '3':
            clear_screen()
            print("\nShutting down software lifecycle pipeline. Terminal clear.\n")
            break
        else:
            print("[!] Interface Exception: Invalid option vector match.")
            time.sleep(1)

if __name__ == "__main__":
    main_dashboard()
