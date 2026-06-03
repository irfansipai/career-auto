from sqlalchemy import Column, Integer, String
from app.core.database import Base

class ApplicationRecord(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(String, index=True)
    company_name = Column(String, index=True)
    lead_source = Column(String)
    target_info = Column(String)
    status = Column(String)
    prep_file_path = Column(String)