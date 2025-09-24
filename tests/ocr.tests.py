import os
import sys
from typing import Union
import subprocess
from loguru import logger

def do_run_remote_script(commands: list[str], cwd: Union[str, None] = None, cur_env = dict()) -> bool:
    """
    执行远程的脚本

    :param commands: 命令集合
    :param cwd: 工作目录
    :param cur_env: 当前的环境

    :return: bool 执行成功为True，反之就是 False
    """

    if not cwd:
        cwd = os.getcwd()
    if not isinstance(commands, list):
        commands = []

    if not cur_env:
        cur_env = dict()

    ## 将系统环境变量 跟 传递过来的进行合并
    env = os.environ.copy()
    for l in cur_env:
        env[l] = cur_env[l]

    logger.debug(f"env: {env}")
    logger.debug(f"cwd: {cwd}")
    logger.debug(f"commands: {commands}")

    try:
        subprocess.run(
           [sys.executable] + commands,
            capture_output=True,
            cwd=cwd,
            text=True,
            check=True,
            env=env,
        )
        return True
    except subprocess.CalledProcessError as e:
        error_msg = f"""
        命令执行失败!
        命令: {e.cmd}
        返回码: {e.returncode}
        错误输出:
        {e.stderr}
        """
        logger.error(error_msg)
        return False

# 使用示例
try:
    do_run_remote_script(
        commands=[
            '/uinnova/deploy/MonkeyOCR/parse.py',
            "/uinnova/deploy/py-server/output/to_images/file_1278_1754380985519/56205bf3-d85a-4faa-8b67-df75f75f74c4-14.jpg"
        ],
        cwd="/uinnova/deploy/MonkeyOCR",
        cur_env={"CUDA_VISIBLE_DEVICES": "0,1"}
    )
except Exception as e:
    print(e)