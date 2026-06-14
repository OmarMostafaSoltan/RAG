from enum import Enum

class ResponseSignal(Enum):
    
    
    FILE_UPLOAD_SUCCESS = "File uploaded successfully"
    FILE_TYPE_NOT_ALLOWED = "Unsupported file type"
    FILE_SIZE_EXCEEDED = "File size exceeds the maximum limit"
    FILE_UPLOADED_FAILED = "File upload failed"