# 操作日志

按时间顺序追加记录每次录入与变更。

## 2026-12-21 初始化知识库

- 在授权文件夹创建目录：`raw/`、`concepts/`、`entities/`、`projects/`。
- 创建文件：`index.md`、`log.md`、`schema.md`。
- 将目录结构、写作规则与操作流程写入 `schema.md`。
- 按要求未录入任何资料。

## 2026-12-21 录入 raw 新增材料

- 处理文件（原件只读，未改动）：`py 抖音视频抓取脚本.md`（md）、`义务教育家庭经济信息.xlsx`（xlsx）、20 个 MP4。未发现 docx、pdf。
- 原始转换 md：按确认跳过（xlsx 含敏感身份信息、视频转 md 属提炼而非纯格式转换、md 本身已是 md）。
- 新建概念页 4 个：`concepts/抖音视频抓取.md`、`concepts/音视频流分离与合并.md`、`concepts/家庭经济困难学生信息台账.md`、`concepts/生活感悟短视频.md`。
- 新建实体页 4 个：`entities/DrissionPage.md`、`entities/ffmpeg.md`、`entities/出租房信息-15947782342.md`、`entities/建党100周年群众歌咏比赛.md`。
- 新建项目页 1 个：`projects/抖音视频素材采集.md`（含 20 个视频素材清单）。
- 修改 `index.md`：补入 9 个页面入口与本次 22 份原始资料清单。
- 隐私处理：xlsx 页面仅记结构与统计，未写入姓名、学籍号、身份证号等个人身份明细。
- 获取日期口径：按 `raw/` 文件时间戳；无法确认内容的视频如实标注，未臆测。

## 2026-12-21 复制 pydemo 代码工程并提炼

- 复制：将 `C:\Users\Administrator\.vscode\pyfile\pydemo` 整套目录复制到 `raw/pydemo/`，共 78 个文件（含 `__pycache__` 与 `video1/` 视频），保留原目录结构，未覆盖 `raw/` 已有文件；原件只读未改动。
- 提炼范围：三个 Scrapy 工程（demo/douyin2/douyin_demo）、两个 DrissionPage 成品脚本、`222.py`、`templates/` 三个 HTML、数据样例与 `run.log`。
- 新建概念页 2 个：`concepts/动态页面渲染抓取.md`、`concepts/Web前后端交互.md`。
- 新建实体页 3 个：`entities/Scrapy.md`、`entities/Playwright.md`、`entities/WebSocket.md`。
- 新建项目页 1 个：`projects/抖音抓取脚本工程.md`（目录结构、三条方案演进、隐私说明）。
- 更新已有页 5 个：
  - `concepts/抖音视频抓取.md`：补入"监听 aweme 投稿接口直接下载"成品方案。
  - `concepts/音视频流分离与合并.md`：补入 `222.py` 与 `抓取抖音视频2（成品）.py` 两处实现。
  - `entities/DrissionPage.md`：补入监听投稿接口的用途。
  - `entities/ffmpeg.md`：补入 `222.py` 合并出 `fina2.mp4`。
  - `projects/抖音视频素材采集.md`：按"矛盾并存"原则补充 `fina2.mp4` 来源（旧"来源不明"说法保留），关联工程页。
- 隐私处理：成品脚本内嵌完整抖音登录 Cookie/token，所有新页与更新页均未写入任何凭据，仅归纳技术方法。
- 修改 `index.md`：新增 6 个页面入口（2 概念/3 实体/1 项目）与 `raw/pydemo/` 目录说明。
- 获取日期口径：原始脚本约 2026-12-14 编写，统一按复制入 `raw/` 的 2026-12-21 记录。

## 2026-12-21 录入 raw/数据类型.py（Python 基础笔记）

- 处理文件（原件只读，未改动）：`raw/数据类型.py`（66 行，文件时间戳 2026-12-18 15:18）。
- 新建概念页 3 个：`concepts/Python变量与对象.md`（变量标识、id、小整数常驻、字面量、链式赋值）、`concepts/Python容器与字面量.md`（逗号与元组、空容器、原地修改返回 None）、`concepts/Python类与动态属性.md`（class student、方法覆盖、动态属性）。
- 新建实体页 1 个：`entities/Python.md`（汇总 Python 在库内资料中的出现位置，非实体细节杜撰）。
- 新建项目页 1 个：`projects/Python基础学习.md`（笔记主题表；与 pydemo 工程无直接关联，如实标注）。
- 矛盾并存：笔记旁注把 `(1,2)+(4,)` 的结果称为"新列表"，概念页中并存保留原说法并注明按 Python 语义为元组，未覆盖原文。
- 修改 `index.md`：新增 5 个页面入口与 `raw/数据类型.py` 说明；获取日期按文件时间戳 2026-12-18 记录。
- 无依据处：其他 Python 基础主题（字符串、流程控制、模块等）未在资料中找到，项目页如实写明待补充。
