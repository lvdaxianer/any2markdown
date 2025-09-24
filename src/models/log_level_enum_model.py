from enum import Enum
from typing import Union

class LogLevelEnumModel(Enum):
    """
    继承于 enum类型，表示日志级别
    """

    INFO="INFO"
    WARNING="WARNING"
    ERROR="ERROR"
    DEBUG="DEBUG"

    @staticmethod
    def get_log_level(log_level_str: Union[str, "LogLevelEnumModel"]) -> Union["LogLevelEnumModel", None]:
        """
        根据 log_level str类型的值 或是 LogLevelEnumModel的值 拿到枚举类

        :param log_level_str: log_level str类型的值
        returns: 返回枚举类
        """

        if isinstance(log_level_str, LogLevelEnumModel):
            return log_level_str

        if not isinstance(log_level_str, str):
            return None

        for detail in LogLevelEnumModel:
            if detail.value == log_level_str:
                return detail

        return None

if __name__ == '__main__':
    for item in LogLevelEnumModel:
        print(item.value)