from dataclasses import dataclass
from ..support_llm_model import SupportLLMModel


@dataclass
class ChooseModelVO:
    """
    表示要选择的模型
    """

    choose_llm: SupportLLMModel
    model_name: str
    api_key: str
    base_url: str