from pydantic import BaseModel
from typing import Optional

class ApplicationBase(BaseModel):
    date: Optional[str] = None
    company_name: Optional[str] = None
    lead_source: Optional[str] = None
    target_info: Optional[str] = None
    status: Optional[str] = None
    prep_file_path: Optional[str] = None

class ApplicationResponse(ApplicationBase):
    id: int

    class Config:
        from_attributes = True