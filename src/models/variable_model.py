from typing import Dict
import threading

class TokenVariableModel(object):
    """
    变量模型
    """

    tokenMapping: Dict = dict()

    def get(self) -> str:
        """
        根据 线程id 拿到token
        """

        return self.tokenMapping.get(threading.get_ident())

    def set(self, token: str):
        """
        设置 token

        Args:
            token: 用户请求的token
        """

        self.tokenMapping.setdefault(threading.get_ident(), token)