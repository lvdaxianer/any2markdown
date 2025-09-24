from enum import Enum
from typing import Union

def do_get_enum_value(item: Enum) -> Union[str, None]:
    """
    快捷方法，获取枚举值的value

    :param item: 具体的Item值
    returns: 返回枚举具体的值 or None

    """

    if not isinstance(item, Enum):
        return None

    return item.value