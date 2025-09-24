import os.path
import time
from langchain.tools import tool
from src.decorator import OCRDecorator
from src.models import EnvEnumModel, SupportOCRModel
from src.utils import get_env_or_default , do_is_exist_path , read_dir_list , do_multi_thread_run_task, dir_sorted, get_time, do_get_file_real_name, distribute_images
from typing import Union, Dict
from loguru import logger
import threading
import sys

def building_monkeyocr_kwargs(resource: str, gpu_idx: str, token: str) -> Dict[str, str]:
    """
    构建 monkey ocr 的参数

    :param resource: 待解析的资源地址
    :param gpu_idx: gpu 索引
    :param token: 请求识别的token
    :returns: 返回 MonkeyOCR 的字典集
    """

    cwd = get_env_or_default(EnvEnumModel.DEPLOY_PATH.value)
    exec_script = get_env_or_default(EnvEnumModel.EXEC_SCRIPT.value)
    return {
        "cwd": cwd,
        "resource": resource,
        "command": [sys.executable] + [os.path.join(cwd, exec_script), resource],
        "cur_env": dict(CUDA_VISIBLE_DEVICES=gpu_idx),
        "token": token,
    }


## ocr配置
ocr = get_env_or_default ( EnvEnumModel.CHOOSE_OCR.value )
## ocr 装饰器
ocr_decorator = OCRDecorator ( k = ocr )

def exec_ocr(resource: str, gpu_idx = "0", token = "") -> Union[str, None]:
    """
    执行 ocr 方法

    :param resource: ocr 识别的资源
    :param gpu_idx: gpu_idx
    :param token: 请求识别的token
    :return: 返回ocr 结果
    """

    params = { }
    if ocr == SupportOCRModel.MonkeyOCR.value :
        params = building_monkeyocr_kwargs ( resource = resource, gpu_idx=gpu_idx, token=token )

    result = ocr_decorator.parse ( **params )
    return result


def multi_task_convert(file_path: str, token: str) -> Union[str, None]:
    """
    多任务转换逻辑

    :param file_path: 文件路径
    :param token: 请求识别的 token
    :return: 整合出所有的图片内容集合
    """

    # 读取目录列表
    lists = dir_sorted(read_dir_list ( file_path ))
    for file_dir in lists :
        logger.debug(file_dir)

    folder_values = get_env_or_default(EnvEnumModel.CUDA_VISIBLE_DEVICES.value).split(",")
    # 最终的文件夹，如果放到一个文件夹之后，可以单卡推理
    final_folder_values = folder_values if len(lists) >= len(folder_values) else [folder_values[0]]

    ## 图片中的内容
    image_inner_content = [None] * len(final_folder_values)
    ## 将不同的文件 分散到文件夹中
    created_folders_all = list(distribute_images(
        folder_values=final_folder_values,
        category_images=lists,
        base_path=file_path,
    ))

    def single_task_convert(task_squeue: int):
        """
        单任务转换

        :param task_squeue: 任务序列号
        """

        # 实际的下标
        idx = task_squeue - 1
        # 基于 文件夹 推理
        image_inner_content[ idx ]: list[str] = exec_ocr(created_folders_all[idx], gpu_idx=str(idx), token=token)

    ## 执行多线程任务
    do_multi_thread_run_task(
        total_tasks = len(created_folders_all),
        ## 多线程 最大批次
        max_workers=len(created_folders_all),
        loop_callback = single_task_convert,
        title = "task title: image to txt task"
    )


    real_image_inner_content: list[str] = [x for x in image_inner_content if x]
    return "\r\n".join(real_image_inner_content)

@tool
def do_image_to_txt_tool(file_path: str, token = "") -> Union[str, None]:
    """
    将 image 转换 txt内容

    :param file_path: 文件路径
    :param token: 请求识别的token
    :return: 返回文本内容
    """

    logger.debug(f">> call tool, name is {do_image_to_txt_tool.name}, params is file_path[{file_path}]")
    return multi_task_convert(file_path, token=token)
