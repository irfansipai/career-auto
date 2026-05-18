import os
import smtplib
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email.encoders import encode_base64

from config import Config
from ai_service import AIService

def update_tracker(company_name, channel):
    """Appends a new row using the robust absolute path from Config."""
    date_str = datetime.now().strftime("%Y-%m-%d")
    prep_link = f"[View Prep File](./prep/{company_name.lower().replace(' ', '_')}_prep.md)"
    file_exists = Config.TRACKER_PATH.exists()
            
    new_row = f"| {date_str} | {company_name} | {channel} | Email Sent | {prep_link} |\n"
    with open(Config.TRACKER_PATH, "a") as f:
        if not file_exists:
            f.write("| Date | Company Name | Channel | Status | Interview Prep |\n")
            f.write("|------|--------------|---------|--------|----------------|\n")
        f.write(new_row)

def save_prep_guide(company_name, prep_content):
    """Saves the prep notes inside the verified absolute directory."""
    # Ensure the directory exists absolutely
    Config.PREP_DIR.mkdir(parents=True, exist_ok=True)
    filename = Config.PREP_DIR / f"{company_name.lower().replace(' ', '_')}_prep.md"
    with open(filename, "w") as f:
        f.write(f"# Interview Prep Guide: {company_name}\n\n")
        f.write(prep_content)

def send_email(to_email, subject, body):
    """Sends email using secure credentials and verified absolute resume path."""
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
        print(f"✅ Email successfully fired to {to_email}")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")

def run_pipeline(company_name, recipient_email, channel, job_desc):
    if not Config.PROFILE_PATH.exists():
        raise FileNotFoundError(f"❌ Profile file not found at {Config.PROFILE_PATH}. Create profile.txt first.")
        
    with open(Config.PROFILE_PATH, "r") as f:
        user_profile = f.read()

    # Generic execution across whatever provider is toggled in .env
    subject, email_body, prep_guide = AIService.generate_assets(user_profile, company_name, job_desc)
    
    update_tracker(company_name, channel)
    save_prep_guide(company_name, prep_guide)
    print("📝 Tracker updated and prep file saved.")
    
    # 3. Fire the email
    send_email(recipient_email, subject, email_body)

if __name__ == "__main__":
    # Test Payload
    COMPANY = "Tecblic Infotech"
    EMAIL = "hr@example.com"
    CHANNEL = "LinkedIn Post"
    JD = "Looking for an engineer to optimize our production inference pipelines. Required familiarity with FastAPI and containerized Docker environments."
    
    run_pipeline(COMPANY, EMAIL, CHANNEL, JD)