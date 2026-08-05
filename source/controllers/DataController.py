from .BaseController import BaseController
from fastapi import UploadFile


class DataController(BaseController):
    def __init__(self):
        super().__init__()
        self.size_scale=1024*1024

    def validate_upload_file(self,file : UploadFile):
        if file.content_type not in self.app_Set.file_allowed_extention:
            return False
        if file.size>self.app_Set.file_max_size*self.size_scale:
            return False
        return True
    