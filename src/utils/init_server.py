import os
from pathlib import Path
from loguru import logger
from src.models import ConstantsEnumModel

def do_init_server():
    """
    以递增的方式 创建文件夹
    """

    dir_name = [ConstantsEnumModel.TO_PDF_PARSER_DIR.value, ConstantsEnumModel.TO_IMAGE_PARSER_DIR.value]
    cwd = os.getcwd()

    for tmp_dir in dir_name:
        dirs = tmp_dir.split("/")
        base_url = Path(cwd)

        for l in dirs:
            if not l:
                continue

            base_url = base_url.joinpath(l)
            if not base_url.exists():
                base_url.mkdir(parents=True)

        ## output
        logger.info(f"File Parser: {base_url}")
