from functools import wraps

def proxy_parser(func):
    """
    代理解析器

    :param func: 将要代理的方法
    """

    @wraps(func)    
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result

    return wrapper