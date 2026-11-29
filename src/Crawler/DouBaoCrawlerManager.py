import json
import time
from openai.types.chat import ChatCompletion
from ..Public import logging
from .CrawlerManager import *
from .utils import MakePrompt

class DouBaoCrawlerConfig(CrawlerConfig):
    pass
class DouBaoCrawlerBuilder(CrawlerBuilder):
    pass

class DouBaoCrawlerManager(CrawlerManager):
    def __init__(self,config:CrawlerConfig):
        super().__init__(config)
        self.ManagerName = "DouBao"
    
    def _DealOver(self):
        def __create_new_chat_session():
            self.page.keyboard.press("Control+j")
            logging.info(f"{self.ManagerName}CrawlerManager : Create New Chat Session")

        __create_new_chat_session()
        if self.CurContinuousChat>self.MaxContinuousChat:
            time.sleep(self.RestTime)

    def _Send(self,Request)->int:
        # 用于给模型发送消息，Prompt会直接原样写入输入框并按'Enter'键发给模型
        # 因此Prompt应为加工后的请求，请确保其被 MakePrompt 加工过
        def __predictate(self,request)->bool:
            # page.wait_for_event()的predictate参数
            # 如果该请求是completion请求，返回True
            if "/monitor_browser/collect/batch/?biz_id=flow_web" in request.url:
                print("请求检测true")
                return True
            else :
                print("请求检测false")
                return False


        Prompt:str = MakePrompt(Request)
        try:
            loc = self.page.locator("textarea")
            loc.fill(Prompt)                    
            loc.press("Enter")
            # 等待completion请求响应体
            self.page.wait_for_event("requestfinished", predicate=self.__predictate)
            logging.info(f"{self.ManagerName}CrawlerManager : Have Sent to Model")
            return len(Prompt)                    
        except Exception as e:
            print(e)
            logging.warning(f"{self.ManagerName}CrawlerManager : Sending Prompt to Model Failed!")
            return 0

    def _GetResponse(self)->str|None:
        def __IsModelReturnJson()->bool:
            # 模型返回的是气泡还是Json代码块？
            # 判断标准就是DS回复里有没有<pre>
            # 文字是<span>,代码块是<pre>
            # 当然代码块里的代码不一定是json,这个在_CheckResponse会校验
            # 因此本函数仅校验是否返回代码块，当且仅当代码块数量为1 return True
            TagResponse = self.page.locator("div.flex.max-w-full.flex-grow.flex-col").last
            TagJsonBlock = TagResponse.locator("code.language-json")
            if TagJsonBlock.count() == 1 :
                return True
            else : 
                return False

        if not __IsModelReturnJson():
            logging.warning(f"{self.ManagerName}CrawlerManager : Model Output Invalid Num of Json Block")
            return None
        logging.info(f"{self.ManagerName}CrawlerManager : Model Output Json Block")
        TagResponse = self.page.locator("div.flex.max-w-full.flex-grow.flex-col").last
        TagJsonBlock = TagResponse.locator("code.language-json").last

        print("已抓取到回复")
        # 抓取外层span标签   外层span标签是json代码的一行
        TagSpan = TagJsonBlock.locator("span")
        TagSpanList = TagSpan.all()
        JsonCode:str = ""
        for SingleTagSpan in TagSpanList :
            # 拼出son
            JsonCode += SingleTagSpan.text_content() 
        print("拼出json:")
        print(JsonCode)
        return JsonCode

    def _CheckResponse(self,APIResponse:str)->bool:
        # 如果APIResponse合法——非None,通过openai格式校验 return None
        # 否则 return 字符串,该字符串将拼接进Prompt，用来修正模型输出
            # 1.Json是否合法？不合法无法转成PyJson
            # 2.用openai官方的pydantic模型校验该Json
            # 不合法二者都会抛错，进入except
        try:
            # TODO:为提高成功率，可以加一个先清理json的逻辑
            # 可以让模型输出，再人为拼接成openai格式，而不是一次性让模型输出全部
            PyJson = json.loads(APIResponse)
            ChatCompletion.model_validate(PyJson)
        except json.JSONDecodeError:
            logging.warning(f"{self.ManagerName}CrawlerManager: The output of model is not valid Json")
            return False
        except Exception:
                logging.warning(f"{self.ManagerName}CrawlerManager : The output of model is not valid OpenAI response")
                return False
        logging.info(f"{self.ManagerName}CrawlerManager : Pass Reply Check")
        return True