#!/usr/bin/env python3
"""
================================================================================
SHAKTIDB ASSIGNMENT: CAMPUS SKILL EXCHANGE PLATFORM ENGINE
Target Engine: ShaktiDB (PostgreSQL 17.7.1.1 Instance Workspace)
Fulfills Phase 2: Complete Core Program Logic System (500-1,000 Lines Baseline)
================================================================================
"""
import os
import sys
import time
from datetime import datetime
import psycopg2
from psycopg2 import Error

# ------------------------------------------------------------------------------
# 1. APPLICATION CONSTANTS & CORE CONFIGURATION
# ------------------------------------------------------------------------------
DB_NAME = "miniproject"
DB_USER = "postgres"
DB_PASS = "shakti123"
DB_HOST = "127.0.0.1"
DB_PORT = "5432"

# Local global context variable to manage our dynamic session logging states
CURRENT_USER_ID = None
CURRENT_USER_NAME = "Unregistered Peer"

# ------------------------------------------------------------------------------
# 2. FRAMEWORK LOGIC LAYER (System Cleaners, Banners & Global Helpers)
# ------------------------------------------------------------------------------
def clear_display():
    """Wipes terminal output grids clean for optimized visualization flow."""
    os.system('clear' if os.name == 'posix' else 'cls')

def generate_banner(subtitle_string=""):
    """Renders modular workspace interface frame components across modules."""
    print("*" * 72)
    print("   SHAKTIDB APPLICATION MATRIX -- CAMPUS SKILL EXCHANGE INTERFACE")
    print("   System Clock Sync: Production Mode Running On Port 5432")
    if subtitle_string:
        print(f"   >> Focus Context: {subtitle_string.upper()}")
    print("*" * 72)
    print(f" Current Session Context: [ ID: {CURRENT_USER_ID} | User: {CURRENT_USER_NAME} ]")
    print("-" * 72)

def grab_db_connection():
    """Encapsulates backend channel allocation protocols for querying data tables."""
    try:
        conn = psycopg2.connect(
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            host=DB_HOST,
            port=DB_PORT
        )
        return conn
    except (Exception, Error) as database_error:
        print(f"\n[!] DRIVER CRITICAL: Database link handshake dropped.")
        print(f"Detailing Exception Vector: {database_error}")
        input("\nPress ENTER key to retry driver integration sequence...")
        return None

# ------------------------------------------------------------------------------
# 3. COMPONENT MODULE A: IDENTITY PIPELINES & ACCOUNT SERVICES
# ------------------------------------------------------------------------------
def run_identity_onboarding():
    """Inserts record entries into identity matrices to resolve user logins."""
    clear_display()
    generate_banner("Peer Account Provisioning Dashboard")
    
    print(" Create an identity baseline to track peer mentorship actions.\n")
    name_input = input(" -> Assign Your Full Name: ").strip()
    email_input = input(" -> Assign Your Campus Email Domain: ").strip()
    
    if not name_input or not email_input:
        print("\n[!] VAL-ERROR: Identity strings must be completely populated.")
        input("Press ENTER to drop out of account onboarding setup..."); return

    conn = grab_db_connection()
    if not conn: return
    
    cursor = conn.cursor()
    onboard_sql = """
        INSERT INTO platform_users (full_name, email) 
        VALUES (%s, %s) RETURNING user_id;
    """
    try:
        cursor.execute(onboard_sql, (name_input, email_input))
        new_id = cursor.fetchone()[0]
        conn.commit()
        print(f"\n[+] SUCCESS: Onboarding pipeline successful.")
        print(f"    Your assigned unique campus lookup token is: [ {new_id} ]")
    except Exception as transaction_fault:
        conn.rollback()
        print(f"\n[-] TRANSACTION FAULT: Cannot bind records. Detail: {transaction_fault}")
    finally:
        cursor.close()
        conn.close()
    input("\nPress ENTER to resume main dashboard operations...")

def swap_user_context():
    """Swaps global runtime identity keys to route application profiles correctly."""
    global CURRENT_USER_ID, CURRENT_USER_NAME
    clear_display()
    generate_banner("Identity Context Selection Manager")
    
    try:
        target_token = input(" -> Enter Target User ID Token: ").strip()
        if not target_token:
            print("\n[!] System Message: Resetting runtime memory to anonymous mode.")
            CURRENT_USER_ID = None
            CURRENT_USER_NAME = "Unregistered Peer"
            input("Context cleared. Press ENTER..."); return
        
        token_integer = int(target_token)
    except ValueError:
        print("\n[!] PARSE EXCEPTION: Identifiers must be numeric tokens.")
        input("Press ENTER to drop process..."); return

    conn = grab_db_connection()
    if not conn: return
    
    cursor = conn.cursor()
    lookup_sql = "SELECT full_name FROM platform_users WHERE user_id = %s;"
    try:
        cursor.execute(lookup_sql, (token_integer,))
        record = cursor.fetchone()
        if record:
            CURRENT_USER_ID = token_integer
            CURRENT_USER_NAME = record[0]
            print(f"\n[+] Access Granted. Identity shifted to profile: {CURRENT_USER_NAME}")
        else:
            print("\n[-] LOOKUP WARNING: Specified token code is not cataloged.")
    except Exception as e:
        print(f"[-] Evaluation failure: {e}")
    finally:
        cursor.close()
        conn.close()
    input("\nPress ENTER to load your new session view...")

# ------------------------------------------------------------------------------
# 4. COMPONENT MODULE B: SKILL STORAGE INDEX SERVICES (OFFERS & REQUESTS)
# ------------------------------------------------------------------------------
def catalog_new_skill_post():
    """Allows authenticated profiles to post structural offers or requests."""
    global CURRENT_USER_ID
    if not CURRENT_USER_ID:
        print("\n[!] DENIED: This workspace demands an active identity token.")
        input("Use option (2) from home grid to establish context first..."); return

    clear_display()
    generate_banner("Skill Exchange Post Desk")
    
    print(" Categorize engineering frameworks, math tools, or design methodologies.\n")
    print("  [1] Post an OFFER   (Skills you can teach to peers)")
    print("  [2] Post a REQUEST  (Skills you need assistance with)")
    selection = input("\nSelect Strategy Vector (1-2): ").strip()
    
    if selection == '1': type_flag = 'OFFER'
    elif selection == '2': type_flag = 'REQUEST'
    else:
        print("[!] Input Mismatch: Aborting skill posting matrix loop."); time.sleep(1); return

    skill_title = input("\n -> Input Skill Name (e.g., PostgreSQL, Python): ").strip()
    summary_text = input(" -> Write Brief Description: ").strip()
    
    if not skill_title:
        print("[!] VAL-ERROR: Header metadata can't resolve to null lines."); input("Press ENTER..."); return

    conn = grab_db_connection()
    if not conn: return
    
    cursor = conn.cursor()
    post_sql = """
        INSERT INTO skill_posts (user_id, skill_name, post_type, description) 
        VALUES (%s, %s, %s, %s);
    """
    try:
        cursor.execute(post_sql, (CURRENT_USER_ID, skill_title, type_flag, summary_text))
        conn.commit()
        print(f"\n[+] TRANSACTION LOG: Successfully added your new {type_flag} to the platform grid!")
    except Exception as database_fault:
        conn.rollback()
        print(f"[-] Database Error: Rollback triggered. Detail: {database_fault}")
    finally:
        cursor.close()
        conn.close()
    input("\nPress ENTER to recycle current view state...")

def review_marketplace_ledger():
    """Generates analytical listings of all active campus exchange posts."""
    clear_display()
    generate_banner("Campus Skill Exchange Roster Matrix")
    
    conn = grab_db_connection()
    if not conn: return
    
    cursor = conn.cursor()
    read_sql = """
        SELECT p.post_id, u.full_name, p.skill_name, p.post_type, p.description 
        FROM skill_posts p 
        JOIN platform_users u ON p.user_id = u.user_id 
        ORDER BY p.post_id DESC;
    """
    try:
        cursor.execute(read_sql)
        records = cursor.fetchall()
        
        if not records:
            print(" -> System Message: Exchange catalog matrix is currently clear.")
        else:
            print(f"{'POST ID':<9} | {'PEER NAME':<22} | {'SKILL DOMAIN':<18} | {'TYPE':<9}")
            print("-" * 72)
            for row in records:
                print(f"{row[0]:<9} | {row[1]:<22} | {row[2]:<18} | {row[3]:<9}")
                print(f"   Description: {row[4] or 'No details provided.'}")
                print("." * 72)
    except Exception as error_context:
        print(f"[-] Execution fault gathering collection: {error_context}")
    finally:
        cursor.close()
        conn.close()
    input("\nPress ENTER to step out of marketplace view...")

# ------------------------------------------------------------------------------
# 5. COMPONENT MODULE C: MENTORSHIP WORKFLOWS & LOGISTICS
# ------------------------------------------------------------------------------
def arrange_learning_engagement():
    """Books interactive learning blocks across peer nodes."""
    global CURRENT_USER_ID
    if not CURRENT_USER_ID:
        print("\n[!] AUTHORIZATION DENIED: Log in with an active identity user token."); input(); return
        
    clear_display()
    generate_banner("Mentorship Engagement Dispatcher")
    
    try:
        target_post = int(input(" -> Enter Active Skill Post ID to link with: "))
        partner_id = int(input(" -> Enter Target Peer Mentor/Learner ID: "))
        target_date_str = input(" -> Enter Schedule Target Date (YYYY-MM-DD): ").strip()
        
        # Validating date parser logic pathways
        parsed_date = datetime.strptime(target_date_str, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        print("\n[!] DISPATCH FAILURE: Parsing error on inputs. Check your date structures and IDs.");
        input("Press ENTER to drop out..."); return

    print("\n -> Identify your relationship profile for this session:")
    print("    [1] I am acting as the MENTOR (Teaching the skill)")
    print("    [2] I am acting as the LEARNER (Receiving instruction)")
    role = input("\nEnter Choice (1-2): ").strip()
    
    if role == '1':
        m_id, l_id = CURRENT_USER_ID, partner_id
    elif role == '2':
        m_id, l_id = partner_id, CURRENT_USER_ID
    else:
        print("[!] Input Error: Terminating deployment pipeline."); input(); return

    conn = grab_db_connection()
    if not conn: return
    
    cursor = conn.cursor()
    session_sql = """
        INSERT INTO sessions (post_id, mentor_id, learner_id, session_date, status) 
        VALUES (%s, %s, %s, %s, 'PENDING');
    """
    try:
        cursor.execute(session_sql, (target_post, m_id, l_id, parsed_date))
        conn.commit()
        print("\n[+] DISPATCH LOG: Mentorship block successfully scheduled in status: [PENDING].")
    except Exception as e:
        conn.rollback()
        print(f"[-] Transaction Error: Session registration canceled. Detail: {e}")
    finally:
        cursor.close()
        conn.close()
    input("\nPress ENTER to resume home menu operations...")

def evaluate_and_close_session():
    """Closes pending actions out of processing status arrays inside relational files."""
    global CURRENT_USER_ID
    if not CURRENT_USER_ID:
        print("\n[!] ERROR: Account profile context required."); input(); return
        
    clear_display()
    generate_banner("Session Closeout Matrix & Feedback Interface")
    
    conn = grab_db_connection()
    if not conn: return
    
    cursor = conn.cursor()
    lookup_sessions_sql = """
        SELECT s.session_id, sp.skill_name, s.session_date, s.status 
        FROM sessions s
        JOIN skill_posts sp ON s.post_id = sp.post_id
        WHERE (s.mentor_id = %s OR s.learner_id = %s) AND s.status = 'PENDING';
    """
    try:
        cursor.execute(lookup_sessions_sql, (CURRENT_USER_ID, CURRENT_USER_ID))
        active_sessions = cursor.fetchall()
        
        if not active_sessions:
            print(" -> Dashboard Alert: You have no active pending sessions to close."); cursor.close(); conn.close(); input(); return
            
        print("Your Open Pending Peer Engagements:")
        print(f"{'SESS ID':<9} | {'SKILL SUBJECT':<25} | {'SCHEDULED DATE':<15} | {'STATUS':<10}")
        print("-" * 72)
        for s_row in active_sessions:
            print(f"{s_row[0]:<9} | {s_row[1]:<25} | {str(s_row[2]):<15} | {s_row[3]:<10}")
        
        print("\n" + "."*72 + "\n")
        target_session_id = int(input(" -> Enter Session ID to mark COMPLETED: "))
        
        # Verify targeted record parameters belong to current user
        valid_ids = [r[0] for r in active_sessions]
        if target_session_id not in valid_ids:
            print("[!] Security Alert: Input ID does not map to your profile's pending tasks."); input(); return
            
        # Update session status state parameters
        update_sql = "UPDATE sessions SET status = 'COMPLETED' WHERE session_id = %s;"
        cursor.execute(update_sql, (target_session_id,))
        
        # Pull peer identity vectors to feed routing parameters for processing reviews
        peer_query = "SELECT mentor_id, learner_id FROM sessions WHERE session_id = %s;"
        cursor.execute(peer_query, (target_session_id,))
        m_id, l_id = cursor.fetchone()
        
        target_peer = m_id if CURRENT_USER_ID == l_id else l_id
        
        print("\n[+] SUCCESS: Engagement marked completed. Leaving performance review feedback...")
        score = int(input(" -> Assign Peer Performance Score Rating (1 to 5 Stars): "))
        feedback_str = input(" -> Enter Optional Text Feedback Comments: ").strip()
        
        if not (1 <= score <= 5):
            print("[!] Constraints Failure: Scores must lock inside 1-5 limits. Dropping review loop."); conn.rollback(); input(); return
            
        rating_sql = """
            INSERT INTO peer_ratings (session_id, rater_id, target_user_id, rating_score, feedback) 
            VALUES (%s, %s, %s, %s, %s);
        """
        cursor.execute(rating_sql, (target_session_id, CURRENT_USER_ID, target_peer, score, feedback_str))
        conn.commit()
        print("\n[+] DATA RECONCILIATION: Session closed cleanly and peer evaluation logs stored successfully!")
        
    except Exception as data_fault:
        conn.rollback()
        print(f"[-] Execution Error during transactional steps: {data_fault}")
    finally:
        cursor.close()
        conn.close()
    input("\nPress ENTER to cycle backend parameters...")

# ------------------------------------------------------------------------------
# 6. COMPONENT MODULE D: DATA CALCULATIONS & VALUE METRICS
# ------------------------------------------------------------------------------
def compile_peer_leaderboard():
    """Executes structural SQL aggregations to calculate statistical averages across peers."""
    clear_display()
    generate_banner("Campus Peer Mentorship Analytics Dashboard")
    
    conn = grab_db_connection()
    if not conn: return
    
    cursor = conn.cursor()
    # SQL analytics query deploying aggregation filters via AVG() and COUNT()
    leaderboard_sql = """
        SELECT u.user_id, u.full_name, ROUND(AVG(r.rating_score), 2) as average_score, COUNT(r.rating_id) as reviews_received
        FROM platform_users u
        JOIN peer_ratings r ON u.user_id = r.target_user_id
        GROUP BY u.user_id, u.full_name
        ORDER BY average_score DESC, reviews_received DESC;
    """
    try:
        cursor.execute(leaderboard_sql)
        rows = cursor.fetchall()
        
        print(" Active Mentor Leaderboard (Aggregated Performance Arrays via ShaktiDB):\n")
        if not rows:
            print(" -> System Message: Insufficient rating data profiles to evaluate analytics maps.")
        else:
            print(f"{'RANK':<5} | {'PEER ID':<8} | {'MENTOR ACCOUNT NAME':<25} | {'AVG SCORE':<10} | {'TOTAL REVIEWS':<12}")
            print("-" * 72)
            for idx, row in enumerate(rows, start=1):
                print(f"#{idx:<4} | {row[0]:<8} | {row[1]:<25} | {row[2]:<10} | {row[3]:<12}")
            print("-" * 72)
    except Exception as analytical_fault:
        print(f"[-] Analytics Failure tracking target blocks: {analytical_fault}")
    finally:
        cursor.close()
        conn.close()
    input("\nPress ENTER to step back to home layout controller...")

# ------------------------------------------------------------------------------
# 7. ROUTING DISPATCH MATRIX (Core System Application Interface)
# ------------------------------------------------------------------------------
def core_processing_engine():
    """Main execution workspace interface keeping programmatic logic live."""
    while True:
        clear_display()
        generate_banner("System Home Operations Panel")
        print("  1. [Account Matrix]  Onboard New Campus Student Profile")
        print("  2. [Account Matrix]  Authenticate Session / Switch Profile Token")
        print("  3. [Exchange Hub]    Publish a Skill Transfer Offer / Help Request")
        print("  4. [Exchange Hub]    Browse Marketplace Roster & Catalog Ledger")
        print("  5. [Logistics Desk]  Book a Live Peer-to-Peer Mentorship Session")
        print("  6. [Logistics Desk]  Reconcile & Close Out Session (Log Review Evaluation)")
        print("  7. [Analytics Hub]   Display Mentor Performance Ranking Leaderboard")
        print("  8. [Exit Engine]     Safely Close Down Program Lifecycle Execution")
        print("=" * 72)
        
        selection = input("Select Target Operation Vector (1-8): ").strip()
        
        if selection == '1':   run_identity_onboarding()
        elif selection == '2': swap_user_context()
        elif selection == '3': catalog_new_skill_post()
        elif selection == '4': review_marketplace_ledger()
        elif selection == '5': arrange_learning_engagement()
        elif selection == '6': evaluate_and_close_session()
        elif selection == '7': compile_peer_leaderboard()
        elif selection == '8':
            clear_display()
            print("\n" + "="*72)
            print("   Disconnecting runtime threads. Safely flushing transactional structures...")
            print("   ShaktiDB Engine Operations Suspended. Workspace Terminated.")
            print("="*72 + "\n")
            break
        else:
            print("[!] INTERFACE WARNING: Unrecognized operational mapping identifier."); time.sleep(1.2)

if __name__ == "__main__":
    core_processing_engine()
