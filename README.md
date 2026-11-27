# fanyi：接入大模型的翻译器

人与人之间翻译，人与计算机之间也翻译。有图形界面，也能在命令行里用。

## 安装

```bash
pip install dist/fanyi-0.2.0-py3-none-any.whl
```

## 接入大模型

```bash
fanyi setup
```

可选 DeepSeek、通义千问、智谱 GLM、Kimi、豆包、OpenAI、本机 Ollama，或任何 OpenAI 兼容接口。预设的模型名可能已过时，以各家官网为准，在设置里可以改。密钥保存在本机配置文件里。

## 自检

```bash
fanyi check
```

用配置好的真实大模型把翻译的 18 项能力跑一遍：占位符、术语表、格式保留、分段、方言、小语种、代码互转等能自动判对错，文学和口语类列出译文由你判断。换模型对比：`fanyi check --model 模型名`。会产生少量调用费用。

## 图形界面

```bash
fanyi ui
```

在浏览器里打开，菜单有：文本、文件、识图、扫描、语音、实时、代码、设置。只在本机可访问。

## 语音转文字

```bash
fanyi audio 会议.mp3 -t en
```

```bash
fanyi audio 电影.mp4 -t zh --srt --bilingual
```

- 云端识别：在设置里填云端语音模型（如 OpenAI 的 `whisper-1`），或设环境变量 `FANYI_SPEECH_MODEL`。
- 本机识别：不填云端语音模型时使用，需要 `pip install faster-whisper`，首次使用会联网下载识别模型。

## 识图

```bash
fanyi image 菜单.jpg -t zh
```

```bash
fanyi image 截图.png -q "这个报错是什么意思"
```

## 一个大脑，多个帮手

主模型是“大脑”，负责思考和回答；其他模型只是帮手。

| 角色 | 做什么 | 在哪设置 |
|---|---|---|
| 大脑（主模型） | 翻译、写代码、回答问题 | 设置顶部 |
| 眼睛（视觉模型） | 把图片里的文字和内容报告给大脑；不填则大脑自己看 | 设置 → 识图 |
| 耳朵（语音模型） | 把语音转成文字交给大脑；不填则本机识别 | 设置 → 语音识别 |
| 嘴（朗读） | 逐句模式下由浏览器自带的语音朗读译文 | 无需设置 |

例外：通话模式用的是实时语音模型，它自己听、自己说，不经过主模型，这样才能做到像打电话一样没有停顿。

## 手机上使用

```bash
fanyi ui --lan
```

手机和电脑连同一个 Wi-Fi，扫终端里的二维码打开。证书是本机生成的，手机首次会提示“不是私密连接”，选择继续即可。摄像头和麦克风只有这样（HTTPS）才能在手机上用。

## 扫描

打开摄像头，圈出画面里的物品、文字、钱币、植物、地标并标注说明，可读出来。“眼镜模式”把画面变成黑底、只显示标注，适合投到透明显示的 AR 眼镜上。每次识别需要一两秒到几秒，框的位置是近似的。需要一个能输出位置的视觉模型（如通义 qwen-vl 系列）。

## 实时语音

界面的“实时”菜单里有两种方式：

- **通话模式**：像打电话一样连续对话，可选“同声翻译员”或“和 AI 聊天”，还可以打开摄像头让 AI 看着画面回答。可选通义千问 Qwen-Omni-Realtime 或 OpenAI Realtime（设置 → 实时通话）。两家都是按公开的接口说明写的，尚未连真实服务验证。
- **逐句模式**：说一句翻一句，可朗读译文，任何已配置的大模型都能用，需要配置语音识别。

## 更新

```bash
fanyi update
```

需要先在 `fanyi/__init__.py` 里把 `RELEASE_REPO` 设为发布用的 GitHub 仓库（`owner/name`），之后会按仓库的 Release 版本号检查并升级。

## 人类语言互译

```bash
fanyi text "今天天气不错" -t en
```

```bash
fanyi text "Break a leg!" --alt 3 --notes
```

```bash
fanyi file 合同.docx -t en --style professional --domain 法律 --glossary 术语.csv --review
```

```bash
fanyi chat -t en
```

- `-t` 目标语言，任何语言都行（`en`、`日语`、`French`）。不写时：中文译成英文，其他语言译成中文。
- `--style`：`chat` 日常聊天、`professional` 专业文档、`literary` 文学、`marketing` 营销文案，默认自动判断。
- `--glossary`：术语表，两列 CSV/TSV（原文,译文）或 JSON，保证术语统一。
- `--review`：翻完再由模型审校一遍，更准，耗时和费用约翻倍。
- `--alt N` 给出 N 种译法，`--notes` 附译注。

## 文件翻译

| 格式 | 结果 |
|---|---|
| txt、md、html 等文本 | 保留原有标记和排版 |
| srt、vtt 字幕 | 保留序号和时间轴 |
| docx | 保留段落样式、表格、页眉页脚；同一段内混排的加粗/斜体会统一成段首格式 |
| pdf | 提取文字后输出 `.txt`，不保留版式；扫描件需先 OCR |
| 任意语言的源代码、配置文件 | 只翻译注释，代码不动 |

长文件会先通读生成一份“翻译简报”（文体、语气、术语表），再分块并发翻译，保证全文一致。

## 人话 ↔ 代码

```bash
fanyi code "读取一个CSV文件，按第二列求和" --to python
```

```bash
fanyi code main.c --explain
```

```bash
make 2>&1 | fanyi code - --explain
```

```bash
fanyi code main.c --to rust -o main.rs
```

- 用自然语言描述需求，生成可运行的代码（不写 `--to` 默认 Python）。
- `--explain` 把代码、报错、日志、命令讲成不懂编程也能看懂的话，报错会说明原因和修法。
- 文件 + `--to`：在编程语言之间互转，目标语言不限。

## 其他

- `--model` 临时换模型，`-i "额外要求"`。
- 环境变量 `FANYI_BASE_URL`、`FANYI_API_KEY`、`FANYI_MODEL` 优先于保存的设置。
- 测试：`python -m pytest tests`（不需要密钥）。
