from src.error import EmptyStrError
from src.models import SupportOCRModel
from typing import Dict, Type
from src.ocr import BaseOCRParser, MonkeyOCRParser
from loguru import logger

class OCRDecorator:
    """
    OCR 装饰器
    """

    def __init__(self, k: str):
        self.k = k
        self.ocr_mapping: Dict[str, Type[BaseOCRParser]] = {
            SupportOCRModel.MonkeyOCR.value: MonkeyOCRParser,
        }
        logger.debug(f"default ocr: {self.k}")
        logger.debug(f"ocr mapping: {self.ocr_mapping}")

    def parse(self, **kwargs):
        """
        OCR 解析器

        :param kwargs: 字典集参数
        """
        if not self.k in self.ocr_mapping:
            raise EmptyStrError(f"not support {self.k} ocr")

        current_ocr = self.ocr_mapping.get(self.k)(**kwargs)
        return current_ocr.parse()