from .base_ocr_parser import BaseOCRParser
from src.utils import do_run_remote_script, get_text, read_dir_list, dir_sorted, do_multi_thread_run_task, do_get_file_real_name
from typing import Union
from pathlib import Path
from loguru import logger


class MonkeyOCRParser(BaseOCRParser):
    """
    MonkeyOCR模型 来扫描图片
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def parse(self) -> Union[str, None]:
        """
        monkey ocr 解析的方法
        """

        ## 执行是否成功
        exec_state = do_run_remote_script(self.command, cwd=self.cwd, cur_env=self.cur_env, token=self.token)
        if not exec_state:
            return None

        ## 拿到原文件 -- 按照文件夹推理的
        target_file_lists = dir_sorted(read_dir_list(file_path=self.resource))
        for file_dir in target_file_lists:
            logger.debug(file_dir)

        ## 存放数据的容器
        data_container = [None] * len(target_file_lists)

        def thread_task_exec_callback(task_squeue: int):
            """
            线程任务执行的回调

            Args:
                task_squeue: 索引
            """
            idx = task_squeue - 1
            file_path = target_file_lists[idx]

            real_name: str = do_get_file_real_name(file_path)

            ## 最终的输出文件
            parser_file_dir = Path(self.cwd).joinpath("output", real_name, f"{real_name}.md")
            data_container[idx] = get_text(file_path=str(parser_file_dir))
            return data_container[idx]

        ## 多任务读取文件
        do_multi_thread_run_task(
            total_tasks=len(target_file_lists),
            max_workers=5,
            loop_callback=thread_task_exec_callback,
            title="read file content"
        )

        ## 过滤掉不真实的
        real_data_container: list[str] = [x for x in data_container if x]
        return "\n".join(real_data_container)