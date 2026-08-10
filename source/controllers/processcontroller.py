from.BaseController import BaseController
from.projectcontroller import projectcontroller
import os
from langchain_community.document_loaders import TextLoader
from langchain_community.document_loaders import PyMuPDFLoader
from source.models import processingenum
from langchain_text_splitters import RecursiveCharacterTextSplitter
class processcontroller(BaseController):
    def __init__(self,project_id:str):
        super().__init__()
        self.project_id=project_id
        self.projectpath=projectcontroller().get_projectpath(projectid=project_id)

    def get_fileextention(self,file_id:str):
        return os.path.splitext(file_id)[-1]

    def get_fileloder(self,file_id:str):
        file_path=os.path.join(
            self.projectpath,
            file_id
        )
        file_ext=self.get_fileextention(file_id=file_id)
        if file_ext==processingenum.txt.value:
            return TextLoader(file_path,encoding="utf-8")
        if file_ext==processingenum.pdf.value:
            return PyMuPDFLoader(file_path)
        return None

    def get_filecontent(self,file_id:str):
        loder=self.get_fileloder(file_id=file_id)
        return loder.load()


    def process_filecontent(self,file_content:list,file_id:str,chun_size:int=100,chunk_overlap:int=100):
        text_spliter=RecursiveCharacterTextSplitter(
            chunk_size=chun_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
        )

        file_contenttext = [rec.page_content for rec in file_content]
        file_contentmetadata=[
            rec.metadata
            for rec in file_content
        ]
        chunks=text_spliter.create_documents(
            file_contenttext,
            metadatas=file_contentmetadata
        )
        return chunks


