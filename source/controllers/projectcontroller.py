from .BaseController import BaseController
from fastapi import UploadFile
from source.models import responsesignal
import os
class projectcontroller(BaseController):
    def __init__(self):
        super().__init__()
    def get_projectpath(self,projectid:str):
        projectdir=os.path.join(
            self.filedir,
            projectid
        )
        if not os.path.exists(projectdir):
           os.makedirs(projectdir) 
        return projectdir