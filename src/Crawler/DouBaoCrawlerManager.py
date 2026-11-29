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

    def __HumanCheck(self)->bool:
        # 豆包会弹人机验证，用这个函数判断是否弹出人机验证页面

        human_check_frame = self.page.frame_locator("iframe").locator("div.vc-captcha-verify-pc-button").all()
        if human_check_frame == [] :
            return False
        else :
            logging.info("Find Human Check")
            return True
        
    def _Send(self,Request)->int:
        # 用于给模型发送消息，Prompt会直接原样写入输入框并按'Enter'键发给模型
        # 因此Prompt应为加工后的请求，请确保其被 MakePrompt 加工过
        def __predictate(request)->bool:
            # page.wait_for_event()的predictate参数
            # 如果该请求是completion请求，返回True
            if "completion" in request.url:
                return True
            else :
                return False
        
        if self.__HumanCheck() == True:
            input("请完成人机验证，完成后输入任意键继续")
    
        Prompt:str = MakePrompt(Request)
        try:
            loc = self.page.locator('div.ProseMirror[contenteditable="true"]')
            loc.fill(Prompt)
            time.sleep(1)                    
            loc.press("Enter")
            self.page.wait_for_event("requestfinished", predicate=__predictate,timeout=0)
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
        # 抓取外层span标签   外层span标签是json代码的一行
        TagSpan = TagJsonBlock.locator("span")
        TagSpanList = TagSpan.all()
        JsonCode:str = ""
        for SingleTagSpan in TagSpanList :
            # 拼出son
            JsonCode += SingleTagSpan.text_content() 
        return JsonCode
