from .get_chat import get_chat
from langchain_core.runnables import Runnable, RunnableLambda
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

def binding_chat_runnable() -> Runnable:
    """
    构建 llm runnable

    :return: 返回执行的 Runnable
    """

    ## 拿到聊天信息
    chat = get_chat()
    if not chat:
        return RunnableLambda(lambda x : x["input"])

    ## 系统消息
    system_message = """
    你是一个经验丰富的文档总结助手，你的任务是将 提供的内容转换为 语义丰富的markdown内容。要求如下:
    1. 这些文档内容都是一些规章制度 以及 业务数据。
    2. markdown 表示内容不能有任何差别，一个字不能多，一个字不能少, 注意，是整体内容不减少就可以了，但是如果按照语义的话，可以将一段文字分为多段，尽可能按照语义分为多段，这样更加容易理解，每个分段之间都要按照符号 ----- 换行分割
    3. markdown的标题, 可以根据内容进行总结
    4. 如果发现都是类似的内容的话，就不要分段了，案例①：如果都是同样的制度的话，就不用分段了。 案例②：如果部分是制度，部分是生活的话，原则上需要将制度 以及 生活的内容使用 ----- 进行分割。
    5. 最后只需要返回 转换后的markdown内容（但是一定要保留 markdown 格式的）。
    """

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_message),
            ("human", "{input}")
        ]
    )

    return prompt | chat | RunnableLambda(lambda x: x.content)