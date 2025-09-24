from langchain_core.runnables import RunnableLambda
from langchain_core.tools import  tool

@tool
def test_a(input_data: str) -> str:
    """
    test a
    Args:
        input_data:

    Returns:

    """
    print(f"test_a : {input_data}")
    return input_data

@tool
def test_b(input_datas: str) -> str:
    """
    test b
    Args:
        input_datas:

    Returns:

    """
    print(f"test_b : {input_datas}")
    return input_datas

process = ((RunnableLambda(lambda x: {"input_data": x["input"]}) |
           test_a |
           RunnableLambda(lambda x: {"input_datas": x})) |
           test_b
           )

result = process.invoke({"input": "111"})
print(f"result={result}")