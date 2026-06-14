from .BaseController import BaseController
from .ProjectController import ProjectController
from fastapi import UploadFile
from models import ResponseSignal
import re
import os
class DataController(BaseController):
    
    def __init__(self):
        super().__init__()
    
    def validate_updated_file(self, file : UploadFile):
        
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False, ResponseSignal.FILE_TYPE_NOT_ALLOWED.value
        if file.size > self.app_settings.FILE_MAX_SIZE:
            return False, ResponseSignal.FILE_SIZE_EXCEEDED.value
        return True, ResponseSignal.FILE_UPLOAD_SUCCESS.value
        
    def generate_unique_filepath(self, filename: str, project_id: str):
        
        randome_key = self.generate_random_string()
        project_path = ProjectController().get_project_path(project_id = project_id)
        cleaned_file_name = self.get_clean_filename(origin_file_name = filename)
        
        new_file_path = os.path.join(
            project_path,
            randome_key + "_" + cleaned_file_name
            )
        
        while os.path.exists(new_file_path):
            randome_key = self.generate_random_string()
            new_file_path = os.path.join(
                project_path,
                randome_key + "_" + cleaned_file_name
            )
        
        return new_file_path, randome_key + "_" + cleaned_file_name
    
    def get_clean_filename(self, origin_file_name: str):
        # Remove special characters and spaces, keep only alphanumeric and underscores
        clean_name = re.sub(r'[^\w.]', '', origin_file_name.strip())
        clean_name = clean_name.replace(" ", "_")
        
        return clean_name