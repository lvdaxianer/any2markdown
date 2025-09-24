import os
from typing import Dict
from src.models import EnvEnumModel, LogLevelEnumModel, SupportOCRModel

## 环境变量的默认值
env_default_values: Dict[str, str] = {
    EnvEnumModel.ROOT_PREFIX.value: "/v1/api",
    EnvEnumModel.LOG_LEVEL.value: LogLevelEnumModel.DEBUG.value,
    EnvEnumModel.CHOOSE_OCR.value: SupportOCRModel.MonkeyOCR.value,
    EnvEnumModel.EXEC_SCRIPT.value: "parse.py",
    EnvEnumModel.CUDA_VISIBLE_DEVICES.value: "0"
}

def get_env_or_default(k: str, default_v="") -> str:
    """
    根据k 获取到 env中的value

    :param k: env key环境变量
    :param default_v: 默认的值

    :returns: 返回的值
    """

    v = os.getenv(k, default_v)
    return v or env_default_values.get(k, default_v)