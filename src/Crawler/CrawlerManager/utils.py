import json
from openai.types.chat import ChatCompletion
from ..Public import logging
import time


def MakePrompt(request:str)->str:
    # request是claudecode发出的请求，其经过的链路如下：
    # 1. claudecode发出 
    # 2. cc switch转换openai格式并转发到本项目后端
    # 3. 后端接收后交由本函数做进一步提示词处理
    # 本函数从提示词层面约束模型输出，确保模型正确返回预期格式
    SystemPrompt:str = "请你模拟LLM API服务。我将发给你一段OpenAI格式的API请求，请以Json代码块的形式回复我API响应，要求如下：\
1.仅包含json代码块。\
2.符合OpenAI规范API应答。\
3.请启用严格的格式化输出模式.\
4.我将把你的回复一字不漏地交给OpenAI pydantic模型(ChatCompletion.model_validate)做校验，请确保能通过。\
5.我会把你的响应转给agent,请确保agent能正常工作。\
6.你可以使用工具函数，我会把你的请求转交给agent\
模型API请求如下:" 
    return  SystemPrompt+request


def CheckJson(MockAPIResp:str)->bool:
    # 如果MockAPIResp合法——非None,通过openai格式校验 return True
    # 否则 return 字符串,该字符串将拼接进Prompt，用来修正模型输出
        # 1.Json是否合法？
        # 2.是否符合openai的api响应？用openai官方的pydantic模型校验该Json
        # 不合法二者都会抛错，进入except
    try:
        # TODO:为提高成功率，可以加一个先清理json的逻辑
        # 可以让模型输出，再人为拼接成openai格式，而不是一次性让模型输出全部
        PyJson = json.loads(MockAPIResp)
        ChatCompletion.model_validate(PyJson)
    except json.JSONDecodeError:
        logging.warning("CrawlerManager: The output of model is not valid Json")
        return False
    except Exception:
            logging.warning("CrawlerManager : The output of model is not valid OpenAI response")
            logging.warning(MockAPIResp)
            return False
    logging.info("CrawlerManager : Pass Reply Check")
    return True

def CountTime(num):
    for i in range(0,num):
        time.sleep(1)
        print(i+1)