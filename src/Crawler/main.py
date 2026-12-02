import uvicorn
import threading
from .Public import RequestQue,ResponseQue
<<<<<<< HEAD:src/Crawler/main.py
from ..BackendService.BackendService import LocalService
from ..Crawler.CrawlerManager.DeepseekCrawlerManager import *
=======
from .BackendService.BackendService import LocalService
from .Crawler.DeepseekCrawlerManager import *
from .Crawler.DouBaoCrawlerManager import *
>>>>>>> 4665441f70db51d05c46699796c71090f7b1c99c:src/main.py

def BackendServiceFunc():
    #启动后端服务
    uvicorn.run(LocalService, host="127.0.0.1", port=1000)



def DS():
    # 实例化 DeepseekCrawlerManager
    DeepseekBuilder = DeepseekCrawlerBuilder()
    DeepseekBuilder.SetPage()
    DeepseekBuilder.SetBaseUrl("https://chat.deepseek.com")
    DeepseekBuilder.SetMaxSessionChat(5)
    DeepseekBuilder.SetMaxSessionToken(900000)
    DeepseekBuilder.SetMaxContinuousChat(10)
    DeepseekBuilder.SetIntervalTime(1)
    DeepseekBuilder.SetRestTime(10)
    DeepseekBluePrint = DeepseekBuilder.Build()
    Deepseek = DeepseekCrawlerManager(DeepseekBluePrint)
    return Deepseek






def DouBao():
    DouBaoBuilder = DouBaoCrawlerBuilder()
    DouBaoBuilder.SetPage()
    DouBaoBuilder.SetBaseUrl("https://www.doubao.com/chat")
    DouBaoBuilder.SetMaxSessionChat(5)
    DouBaoBuilder.SetMaxSessionToken(900000)
    DouBaoBuilder.SetMaxContinuousChat(10)
    DouBaoBuilder.SetIntervalTime(5)
    DouBaoBuilder.SetRestTime(10)
    DouBaoBluePrint = DouBaoBuilder.Build()
    DouBao = DouBaoCrawlerManager(DouBaoBluePrint)
    return DouBao
    




def main():
    # 这里需要给后端单开一个线程
    # 原本计划是后端里直接调用APIResponse
    # 但是后端有一个事件循环，playwright也会有一个事件循环(playwright的同步API底层是异步的)
    # 两层事件循环报错，因此不得不再给后端开一个线程
    StartBackendService = threading.Thread( target=BackendServiceFunc,daemon=True ) 
    StartBackendService.start()



    model = DouBao()
    model.page.goto(model.BaseUrl)

    
    while True:
        # 等待后端发来请求，没有就阻塞等待
        RequestJson = RequestQue.get()
        # APIResponse处理结果返回给后端
<<<<<<< HEAD:src/Crawler/main.py
        try:
            Response = Deepseek.GetAPIResponse(RequestJson,5)
        except:
            UsrInput:str = input("Tried Too Many Times Without Getting One Expected Answer\nDo you want to retry?(y/n):")
            if UsrInput == 'y' or UsrInput == 'Y':
                Response = Deepseek.GetAPIResponse(RequestJson,5)
            else:
                raise 
=======
        
        Response:str = ""
        while True:
            try:
                Response = model.GetAPIResponse(RequestJson,5)
            except Exception as e:
                usrInput:str = input("failed too much,Do you want to continue to try?[y/n]")
                if usrInput == 'y' or usrInput == 'Y':
                    continue
                else:
                    raise e
            break
>>>>>>> 4665441f70db51d05c46699796c71090f7b1c99c:src/main.py
        ResponseQue.put(Response)


if __name__=="__main__":    
    main()