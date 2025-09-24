from datetime import datetime

def get_time() -> str:
    """
    获取时间

    Returns: 返回时分秒 年月日
    """
    now = datetime.now()
    formatted_time = now.strftime("%Y年%m月%d日 %H时%M分%S秒")

    return formatted_time