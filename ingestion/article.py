from typing import AnyStr
from langchain_community.document_loaders import PyPDFLoader

class Article:
    def __init__(self,path:AnyStr):
        self.path = path

    def get_pages(self):
        loader = PyPDFLoader(self.path)
        for doc in loader.lazy_load():
            yield doc