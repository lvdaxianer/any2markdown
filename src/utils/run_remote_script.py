import os
from typing import Union
import subprocess
from loguru import logger
import sys
from .do_response_parse_result import response_parse_result

def do_run_remote_script(commands: list[str], cwd: Union[str, None] = None, cur_env = dict(), **kwargs) -> bool:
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

    # 在函数开头添加类型转换
    if cur_env is None:
        cur_env = {}
    elif isinstance(cur_env, set):
        cur_env = {k: os.environ.get(k, "") for k in cur_env}
    elif not isinstance(cur_env, dict):
        logger.warning(f"Invalid cur_env type: {type(cur_env)}. Using empty dict.")
        cur_env = {}

    ## 将系统环境变量 跟 传递过来的进行合并
    env = os.environ.copy()
    env.update(cur_env)

    try:
        subprocess.run(
           commands,
            # capture_output=True,
            cwd=cwd,
            text=True,
            check=True,
            env=env,
            # 关键设置：不使用capture_output，并指定stdout/stderr
            stdout=sys.stdout,  # 实时输出到控制台
            stderr=sys.stderr,  # 实时输出错误到控制台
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

        if "token" in kwargs:
            response_parse_result(token=kwargs["token"], error_message=error_msg)

        logger.error(error_msg)
        return False