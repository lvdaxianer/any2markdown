from src.models import ChooseModelVO, EnvEnumModel, SupportLLMModel
from typing import Union
from src.utils import get_env_or_default

## 表示当前选择的模型
current_choose_model_vo: Union[ChooseModelVO, None] = None


def do_get_llm_config() -> Union[None, ChooseModelVO]:
    """
    通过配置文件获取 llm 的配置

    :return: 如果配置文件中没有的话，直接None，反之 就是选择模型的VO
    """

    global current_choose_model_vo

    if current_choose_model_vo:
        return current_choose_model_vo

    choose_llm = get_env_or_default(EnvEnumModel.CHOOSE_LLM.value)
    ## choose_llm 如果为空 or 不是指定的模型的话
    if not choose_llm or not SupportLLMModel[choose_llm]:
        return None

    model_config_join = lambda x: "_".join([choose_llm, x])

    model_name = get_env_or_default(model_config_join(EnvEnumModel.MODEL_NAME.value))
    api_key = get_env_or_default(model_config_join(EnvEnumModel.API_KEY.value), "")
    base_url = get_env_or_default(model_config_join(EnvEnumModel.BASE_URL.value), "")

    current_choose_model_vo = ChooseModelVO(choose_llm=SupportLLMModel[choose_llm], model_name=model_name, api_key=api_key, base_url=base_url)
    return current_choose_model_vo

def is_config_llm() -> bool:
    """
    是否配置了 llm

    returns: 是否配置了 llm
    """

    if current_choose_model_vo is None:
        do_get_llm_config()

    return bool(current_choose_model_vo)