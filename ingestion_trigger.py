from ingestion.document_loading_stage import DocumentLoadingStage
from ingestion.pipeline import Pipeline

import logging
logging.basicConfig(filename='logs/ingestion.log', filemode='w', level=logging.INFO)

import os

def run():
    path = os.environ['ARTICLE_ROOT_DIR']
    loading_stage = DocumentLoadingStage()
    stages = [loading_stage]
    pipeline = Pipeline(stages=stages)
    pipeline.start(request=path)


if __name__ == "__main__":
    run()