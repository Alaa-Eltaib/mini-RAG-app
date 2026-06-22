from .BaseController import BaseController
from fastapi import UploadFile
from src.moedels import ResponseSignal
from .ProjectController import projectController
import re
import os

class DataController (BaseController):
   def __init__(self):
       super().__init__()
       self.size_scale=1024*1024 #convert to MB

   def validate_file(self,file:UploadFile):
        
        if file.content_type not in self.settings.FILE_AllOWED_TYPES:
            return False, ResponseSignal.File_TYPE_NOT_SUPPORTED.value
        
        if file.size is None:
            return False, ResponseSignal.FILE_SIZE_EXCEEDED.value

        max_size = self.settings.FILE_MAX_SIZE or 0
        if file.size > self.settings.FILE_MAX_SIZE * self.size_scale:
            return False, ResponseSignal.FILE_SIZE_EXCEEDED.value
        
        return True, ResponseSignal.FILE_VALIDTED_SUCCESS.value
   
   def generate_unique_filepath(self,original_filename:str,project_id:str):
       
       random_key = self.generate_random_string(12)
       project_path=projectController().get_project_path(project_id=project_id)
       clean_file_name = self.get_clean_filename(original_filename=original_filename)

       new_file_path=os.path.join(
        project_path,
        random_key+"_"+clean_file_name     
       )

       while os.path.exists(new_file_path):
           random_key=self.generate_random_string()
           new_file_path=os.path.join(
            project_path,
            random_key+"_"+clean_file_name     
            )
       return new_file_path ,random_key+"_"+clean_file_name 



    
   def get_clean_filename(self,original_filename:str):
        # Remove any path components and keep only the base filename
        clean_file_name = re.sub(r'[^a-zA-Z0-9_.-]', '_', original_filename.strip())
        return clean_file_name
       