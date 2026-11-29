import uvicorn
import threading
from .Public import RequestQue,ResponseQue
from .BackendService.BackendService import LocalService
from .Crawler.DeepseekCrawlerManager import *
from .Crawler.DouBaoCrawlerManager import *

def BackendServiceFunc():
    #启动后端服务
    uvicorn.run(LocalService, host="127.0.0.1", port=1000)


def main():
    # 这里需要给后端单开一个线程
    # 原本计划是后端里直接调用APIResponse
    # 但是后端有一个事件循环，playwright也会有一个事件循环(playwright的同步API底层是异步的)
    # 两层事件循环报错，因此不得不再给后端开一个线程
    StartBackendService = threading.Thread( target=BackendServiceFunc,daemon=True ) 
    StartBackendService.start()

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
    
        # 这一步暂时这样，后面并入GetAPIResponse逻辑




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
        


    model = DouBao()

    model.page.goto(model.BaseUrl)
    
    while True:
        # 等待后端发来请求，没有就阻塞等待
        RequestJson = RequestQue.get()
        # APIResponse处理结果返回给后端
        mark = 0
        try:
            Response = model.GetAPIResponse(RequestJson,3)
        except:
            print("多次错误，是否继续？")
            mark=1
        if mark==1 :
            ui = input()
            if not ui == 'y':
                break
            else :
                continue

        
        ResponseQue.put(Response)


if __name__=="__main__":    
    main()