import uvicorn
import threading
from .Public import RequestQue,ResponseQue
from .BackendService.BackendService import LocalService
from .Crawler.DeepseekCrawlerManager import *
from .Crawler.DouBaoCrawlerManager import *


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
# 这一步暂时这样，后面并入GetAPIResponse逻辑
DouBao.page.goto(DouBao.BaseUrl)