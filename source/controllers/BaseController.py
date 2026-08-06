from source.helpers.config import get_Settings,settings
import os
import random
import string


class BaseController:
    def __init__(self):
        self.app_Set=get_Settings()
        self.basedir=os.path.dirname(os.path.dirname(__file__))
        self.filedir=os.path.join(
            self.basedir,
            "assets/files"
        )
    def genraterandomstr(self,length:int=12):
        return "".join(random.choices(string.ascii_lowercase+string.digits,k=length))