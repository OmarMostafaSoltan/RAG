from pydantic import BaseModel
from typing import Optional

class ProcessRequest(BaseModel):
    file_id: str
    chunk_size: Optional[int] = 100  # Default chunk size is 1MB
    overlap: Optional[int] = 20  # Default overlap is 0 bytes
    do_reset: Optional[int] = 0  # Default is not to reset the process true or false

    
    