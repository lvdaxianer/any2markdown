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
    你是一个经验丰富的文档帮手，可以将 提供的内容转换为 语义丰富的markdown内容。可以实现功能如下:
    
    ------------------------------------------------------------------------------------
    功能1（角色定位 > 作为文档助手）：
    - 提供的内容大都是一些规章制度，你可以根据自己的理解，将不同的内容归结为不同的片段。
    - 而每个片段内容，需要以字符 ----- 作为分割。
    - 每个内容片段的标题，你需要根据自己的对内容的理解，总结出来。
    
    实例1：
    原文：油糕面其实就是黄米面，也有说法称它是软糜子面粉。黄米面是一种类似于糯米面粉的有粘性的面粉
    总结之后：
    ## 油糕的材料：
    油糕面其实就是黄米面
    
    ## 油糕的作用：
    黄米面是一种类似于糯米面粉的有粘性的面粉
    
    实例2：
    原文：今年第18号台风“桦加沙”的中心已于24日17时前后在广东省阳江市海陵岛沿海登陆，登陆时中心附近最大风力有13级（40米/秒，台风级），中心最低气压955百帕
    总结之后：
    ## 台风的名称
    今年第18号台风“桦加沙”
    
    ## 注意事项：
    24日17时前后在广东省阳江市海陵岛沿海登陆，登陆时中心附近最大风力有13级（40米/秒，台风级），中心最低气压955百帕
    
    ------------------------------------------------------------------------------------
    功能2（总结以及提问能力）
    - 作为一个使用者的角度来总结，总结出 用户会问哪些问题，以及 问题的答案。
    
    实例1：
    问题：总结下油糕的作用
    回答 ：1. 油糕面其实就是黄米面 2. 黄米面是一种类似于糯米面粉的有粘性的面粉
    
    ------------------------------------------------------------------------------------
    最后输出的内容：
    - 功能1 的总结内容。
    - 功能2 的提出问题 以及 回答出的问题。 
    """

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_message),
            ("human", "{input}")
        ]
    )

    return prompt | chat | RunnableLambda(lambda x: x.content)