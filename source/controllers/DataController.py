from .BaseController import BaseController
from fastapi import UploadFile
from .projectcontroller import projectcontroller
from source.models import responsesignal
import re
import os
class DataController(BaseController):
    def __init__(self):
        super().__init__()
        self.size_scale=1024*1024

    def validate_upload_file(self,file : UploadFile):
        if file.content_type not in self.app_Set.file_allowed_extention:
            return False,responsesignal.filenotsupported.value
        if file.size>self.app_Set.file_max_size*self.size_scale:
            return False,responsesignal.filesizelarge.value
        return True,responsesignal.rightfile.value

    def gen_filename(self,orgfilename:str,projectid:str):
        randomfilename=self.genraterandomstr()
        projectpath=projectcontroller().get_projectpath(projectid=projectid)
        cleanfile=self.get_clearname(
            orgfilename=orgfilename
        )
        newfilepath=os.path.join(
            projectpath,
            randomfilename+"_"+cleanfile
        )
        while os.path.exists(newfilepath):
            randomfilename=self.genraterandomstr()
            newfilepath=os.path.join(
                projectpath,
                randomfilename+"_"+cleanfile
            )
        return newfilepath,randomfilename+"_"+cleanfile




    def get_clearname(self,orgfilename:str):
        clearname=re.sub(r'[^\w.]','',orgfilename.strip())
        clearname=clearname.replace(" ","_")
        return clearname

    