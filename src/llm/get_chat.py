from langchain_deepseek import ChatDeepSeek
from langchain_core.language_models.chat_models import BaseChatModel
from typing import Union
from src.utils import is_config_llm, do_get_llm_config
from src.models import SupportLLMModel
from typing import Dict, Callable
from langchain_openai import ChatOpenAI

def get_deepseek_chat(**kwargs) -> BaseChatModel:
    """
    拿到 deepseek 的chat

    :param kwargs: 字典集的参数
    :returns: 返回 deepseek chat
    """

    return ChatDeepSeek(
        model=kwargs["model_name"],
        api_key=kwargs["api_key"],
        base_url=kwargs["base_url"],
    )

def get_qwen_chat(**kwargs) -> BaseChatModel:
    """
    拿到 qwen 的chat

    :param kwargs: 字典集的参数
    :returns: 返回 deepseek chat
    """

    model = kwargs["model_name"]
    api_key = kwargs["api_key"]
    base_url = kwargs["base_url"]

    return ChatOpenAI(model=model, base_url=base_url, api_key=(api_key or "123"))

## 定义 chat mapping 映射
chat_mapping: Dict[str, Callable] = {
    SupportLLMModel.QWEN.value: get_qwen_chat,
    SupportLLMModel.DEEPSEEK.value: get_deepseek_chat
}

def get_chat() -> Union[BaseChatModel, None]:
    """
    通过环境变量中内容 拿到聊天的Chat

    :return: 返回 BaseChatModel || None
    """
    if not is_config_llm():
        return None

    llm_config = do_get_llm_config()

    choose_llm = llm_config.choose_llm.value
    model_name = llm_config.model_name
    api_key = llm_config.api_key
    base_url = llm_config.base_url

    ## 模型名称不能为空
    if not model_name:
        return None

    ## 判断模型是否支持
    if not (choose_llm in chat_mapping):
        return None

    return chat_mapping[choose_llm](model_name=model_name, api_key=api_key, base_url=base_url)