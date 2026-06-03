import os
import json
import shutil
import time
import smtplib
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email.encoders import encode_base64

from config import Config
from ai_service import AIService

def update_tracker(company_name, source, target_info, status, prep_filename):
    """
    Appends a new row to the tracker using a zero-redundancy layout.
    target_info should be pre-formatted (e.g., '📧 hr@...', '📱 +91...', '🔗 https...')
    """
    date_str = datetime.now().strftime("%Y-%m-%d")
    prep_link = f"[Prep File](./prep/{prep_filename})"
    file_exists = Config.TRACKER_PATH.exists()

    # Clean 6-column layout
    new_row = f"| {date_str} | {company_name} | {source} | {target_info} | {status} | {prep_link} |\n"
    
    with open(Config.TRACKER_PATH, "a", encoding="utf-8") as f:
        if not file_exists:
            f.write("| Date | Company | Lead Source | Outreach Target | Status | Interview Prep |\n")
            f.write("|------|---------|-------------|-----------------|--------|----------------|\n")
        f.write(new_row)
        
    # Dual-Write: Save to JSON Lines database
    db_path = Config.TRACKER_PATH.parent / "applications_db.jsonl"
    db_record = {
        "date": date_str,
        "company_name": company_name,
        "lead_source": source,
        "target_info": target_info,
        "status": status,
        "prep_file_path": f"./prep/{prep_filename}"
    }
    with open(db_path, "a", encoding="utf-8") as db_file:
        db_file.write(json.dumps(db_record) + "\n")

def save_prep_guide(company_name, prep_content):
    Config.PREP_DIR.mkdir(parents=True, exist_ok=True)
    
    # Generate a unique 6-digit ID
    unique_id = str(int(time.time()))[-6:]
    filename = f"{company_name.lower().replace(' ', '_')}_{unique_id}_prep.md"
    
    filepath = Config.PREP_DIR / filename
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"# Interview Prep Guide: {company_name}\n\n")
        f.write(prep_content)
    return filename

def send_email(to_email, subject, body):
    """Attempts to send the email and returns a boolean success flag."""
    msg = MIMEMultipart()
    msg['From'] = Config.GMAIL_USER
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    if Config.RESUME_PATH.exists():
        with open(Config.RESUME_PATH, 'rb') as f:
            attachment = MIMEBase('application', 'pdf')
            attachment.set_payload(f.read())
            encode_base64(attachment)
            attachment.add_header('Content-Disposition', f'attachment; filename={Config.RESUME_PATH.name}')
            msg.attach(attachment)
            
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(Config.GMAIL_USER, Config.GMAIL_PASSWORD)
        server.sendmail(Config.GMAIL_USER, to_email, msg.as_string())
        server.quit()
        return True, "✅ Sent (SMTP)"
    except Exception as e:
        print(f"❌ SMTP Error: {e}")
        return False, "❌ Failed"

def run_pipeline(company_name, lead_source, medium, contact_info, job_desc):
    """
    medium: 'email', 'whatsapp', 'linkedin', 'portal'
    contact_info: The actual email, phone number, or URL
    """
    if not Config.PROFILE_PATH.exists():
        raise FileNotFoundError(f"❌ Profile file not found at {Config.PROFILE_PATH}")
        
    with open(Config.PROFILE_PATH, "r", encoding="utf-8") as f:
        user_profile = f.read()

    # 1. Generate core assets
    subject, pitch_body, prep_guide = AIService.generate_assets(user_profile, company_name, job_desc)
    prep_filename = save_prep_guide(company_name, prep_guide)
    
    # 2. Handle routing based on application medium
    medium = medium.lower()
    if medium == "email":
        target_display = f"📧 {contact_info}"
        success, status_msg = send_email(contact_info, subject, pitch_body)
    elif medium == "whatsapp":
        target_display = f"📱 {contact_info}"
        status_msg = "⏳ Pending Manual DM"
        print(f"\n⚠️ ACTION REQUIRED: Manually WhatsApp {contact_info} with this pitch:\n{pitch_body}\n")
    elif medium == "linkedin":
        target_display = f"👔 {contact_info}"
        status_msg = "⏳ Pending Manual DM"
        print(f"\n⚠️ ACTION REQUIRED: Manually LinkedIn DM {contact_info} with this pitch:\n{pitch_body}\n")
    elif medium == "portal":
        target_display = f"🔗 {contact_info}"
        status_msg = "⏳ Pending Manual Form"
        print(f"\n⚠️ ACTION REQUIRED: Go to {contact_info} and apply using the prep file.\n")
    else:
        target_display = f"❓ {contact_info}"
        status_msg = "⚠️ Unknown Medium"

    # 3. Write securely to the tracker
    update_tracker(company_name, lead_source, target_display, status_msg, prep_filename)
    print(f"📝 Logged {company_name} to tracker. Status: {status_msg}")

if __name__ == "__main__":
    archive_dir = Config.LEADS_DIR.parent / "archive"
    archive_dir.mkdir(parents=True, exist_ok=True)
    
    if not Config.LEADS_DIR.exists():
        Config.LEADS_DIR.mkdir(parents=True, exist_ok=True)
        print(f"Created leads directory at {Config.LEADS_DIR}. Please add .txt files there.")
        
    for filename in os.listdir(Config.LEADS_DIR):
        if not filename.endswith(".txt"):
            continue
            
        filepath = Config.LEADS_DIR / filename
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                lines = f.read().splitlines()
                
            if len(lines) < 5:
                raise ValueError("File does not contain the required 5 lines.")
                
            company_name = lines[0].strip()
            lead_source = lines[1].strip()
            medium = lines[2].strip().lower()
            
            # Your previous fix for multiple contacts
            raw_contact = lines[3].strip()
            primary_contact = raw_contact.split(",")[0].strip()
            
            # If the primary contact contains an '@' and is not a web link, force SMTP
            if "@" in primary_contact and not primary_contact.startswith("http"):
                medium = "email"
            
            job_desc = "".join(lines[4:]).strip()
            
            # Pass the corrected data into the pipeline
            run_pipeline(company_name, lead_source, medium, primary_contact, job_desc)
            
            # Archive the file after successful processing
            shutil.move(str(filepath), str(archive_dir / filename))
            print(f"✅ Successfully processed and archived {filename}")
            
        except Exception as e:
            print(f"❌ Error processing {filename}: {e}")