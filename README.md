## 项目简介绍

网页版AI模拟API调用😁👍

技术栈：<br>
Playwright爬虫 + FastAPI后端

<br><br><br>

## 启动项目

>[!IMPORTANT]请确保设备上有 Edge浏览器 和 CC Switch
>👉<a href="https://github.com/farion1231/cc-switch">CC Switch</a><br>



**step1 : 安装python环境**

```bash
uv sync
```

**step2 : CC Switch开启本地路由**


**step3 : CC Switch ClaudeCode配置**

|配置项|配置方法
|---|---
|请求地址|http://localhost:xxxx<br>请把"请求地址"指向本项目后端服务，端口号与后端服务端口一致（1000）<br>
|高级选项->上游格式|Open Chat Completions(需开启路由)
|高级选项->完整URL|开启

<img src="./static/cc_switch.png">


<br>


**step4 激活环境后运行：**
```
mockapi start
```


<br><br><br>

>[!CAUTION]注意事项
***请勿随意滚动浏览器窗口:***  <br>&emsp;
DeepSeek Web端采用惰性加载机制：页面在滚动时可能不加载可视区域外内容，或重排DOM。<br>
***豆包***<br>&emsp;
    可能会弹人机验证，需要手动完成，并在终端输入任意键后，程序继续运行



<br><br><br>

## 原理解析

```
ClaudeCode --- Anthropic格式API请求 --> CC Switch 
    CC Switch将 ClaudeCode 请求转为 OpenAI 格式

CC Switch --- OpenAI格式API请求 --> 本项目后端  
    启动爬虫,将请求包装为Prompt发送给网页版DeepSeek
    要求DeepSeek模拟API响应，返回OpenAI格式API响应

本项目后端 --- OpenAI格式API响应 --> CC Switch
    CC Switch 转换为 Anthropic格式API响应

CC Switch --- Anthropic格式API响应 --> ClaudeCode
```

<br><br><br>




## 更新日志

---
### 2026/11/29 增加 cli 功能,增加前端部分(未完成)

cli使用 python 的 click库 编写<br>
前端使用 React+Typescript , Tailwind CSS+shadcn<br>
目录结构有所调整<br>

---

### 2026/11/29 增加爬取豆包功能
/src/Crawler/DouBaoCrawlerManager.py

---

### 2026/11/9 架构升级，增强可扩展性

 <br>

分为爬虫`./src/Crawler/` 和 后端`./src/BackendService/` 两部分<br>
重点更改爬虫部分：<br>
采用建造者设计模式构建爬虫实例，增加基类 `./src/Crawler/CrawlerManager.py`:

- `CrawlerConfig` 
- `CrawlerBuilder`
- `CrawlerManager`

并实现Deepseek特化版本`DeepseekCrawlerManager`


<br><br>
一些边角改动，增强程序稳定性<br>
计划未来适配更多模型Web端

---

### 2026/11/8

项目第一版demo上线


