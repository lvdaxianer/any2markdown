from enum import Enum

class SupportLLMModel(Enum):
    """
    llm名称 模块(表示已经对接的模型)
    """

    DEEPSEEK="DEEPSEEK"
    QWEN="QWEN"

    def __contains__(self, item):
        """
        判断 class 中是否包含 item

        :param item: 要判断的元素
        :return: True 表示包含，反之 不包含
        """

        for l in self:
            if l.value == item or l.value == item.value:
                return True
        return False

    def __getitem__(self, item):
        """
        根据 指定的str 拿到枚举类型

        :param item: 要判断的字段
        :return: 拿到枚举类型
        """

        for l in self:
            if l.value == item:
                return l
        return None

if __name__ == '__main__':
    print("111" in SupportLLMModel) ## False
    print( SupportLLMModel.DEEPSEEK.value in SupportLLMModel) ## True
    print( SupportLLMModel.DEEPSEEK in SupportLLMModel) ## True

    print(SupportLLMModel[SupportLLMModel.DEEPSEEK.value])
