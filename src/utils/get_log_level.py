from src.models import LogLevelEnumModel, EnvEnumModel
from .do_get_env_or_default import get_env_or_default

def do_get_log_level() -> 'LogLevelEnumModel':
    """
    获取设置的日志级别

    :returns: LogLevelEnumModel 表示日志级别的枚举类型
    """

    log_level = LogLevelEnumModel.get_log_level(
        get_env_or_default(EnvEnumModel.LOG_LEVEL.value)
        )
    if log_level is None:
        log_level = LogLevelEnumModel.DEBUG

    return log_level