from typing import List,Any
from ingestion.stage import Stage
from logging import getLogger

logger = getLogger(__name__)


class Pipeline:
    def __init__(self,stages:List[Stage]):
        self.stages = stages


    def start(self,request:Any) -> Any:
        stage_args = request
        for stage in self.stages:
            logger.info(f"Starting {stage.name}")
            stage_args = stage.start(request=stage_args)
