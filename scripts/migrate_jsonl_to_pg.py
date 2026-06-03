import json
import os
import sys

# Add the root directory to the system path so we can import 'app'
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import engine, SessionLocal, Base
from app.models.lead import ApplicationRecord

def run_migration():
    db = SessionLocal()
    jsonl_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "applications_db.jsonl")

    if not os.path.exists(jsonl_path):
        print(f"❌ Error: Could not find {jsonl_path}")
        return

    print("📖 Reading JSONL file and migrating data...")
    count = 0
    
    with open(jsonl_path, 'r', encoding='utf-8') as f:
        for line in f:
            if not line.strip():
                continue
                
            data = json.loads(line)
            
            new_record = ApplicationRecord(
                date=data.get("date"),
                company_name=data.get("company_name"),
                lead_source=data.get("lead_source"),
                target_info=data.get("target_info"),
                status=data.get("status"),
                prep_file_path=data.get("prep_file_path")
            )
            db.add(new_record)
            count += 1
            
    db.commit()
    db.close()
    print(f"✅ Migration complete! {count} leads successfully pushed to PostgreSQL.")

if __name__ == "__main__":
    run_migration()