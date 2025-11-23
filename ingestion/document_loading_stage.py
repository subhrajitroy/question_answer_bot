from typing import Any

from ingestion.article import Article
from ingestion.stage import Stage

from os import listdir
from os.path import isfile, join
from typing import List

from logging import getLogger, Logger

logger = getLogger(__name__)

class DocumentLoadingStage(Stage):
    @property
    def name(self) -> str:
        "Document Loading Stage"

    def start(self, request: Any) -> Any:
        dir_path = str(request)
        all_files = self.get_all_files(dir_path)
        logger.info(f"Found {len(all_files)} files in {dir_path}")

        for file in all_files:
            self.get_all_pages_in_article(file)

    @staticmethod
    def get_all_pages_in_article(file: str):
        article = Article(file)
        pages = []
        for page in article.get_pages():
            pages.append(page)
            logger.info(msg=f"{page.metadata}")
        return pages

    @staticmethod
    def get_all_files(dir_path: str)-> List[str]:
        files = []
        for file in listdir(dir_path):
            full_file_path = join(dir_path, file)
            if isfile(full_file_path):
                files.append(full_file_path)
        return files
