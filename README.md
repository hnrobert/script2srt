# Script2SRT

一个简单的 Python 脚本，用于将文本脚本转换为 SRT 字幕文件。

## 功能描述

Script2SRT 读取 `script.txt` 文件中的文本内容，根据句子长度和标点符号智能分割成合适的字幕短语，并根据总时间（默认 270 秒）分配时间戳，生成标准的 SRT 字幕文件 `output.srt`。

## 要求

- Python 3.x

## 安装

无需特殊安装，只需确保系统已安装 Python 3.x。

## 用法

1. 将要转换的脚本文本放入 `script.txt` 文件中。
2. 运行脚本：

   ```bash
   python script2srt.py
   ```

3. 生成的 SRT 文件将保存在 `output.srt` 中。

## 配置

脚本中包含一些全局变量，可以根据需要修改：

- `TOTAL_TIME`: 总阅读时间（秒），默认 270 秒。
- `MAX_SENTENCE_LENGTH`: 最大句子长度（字符数），默认 120。
- `MIN_SENTENCE_LENGTH`: 最小句子长度（字符数），默认 30。
- `ABBREVIATIONS`: 缩写列表，用于避免错误分割。
- `CONJUNCTIONS`: 连词列表，用于分割长句子。

## 示例

假设 `script.txt` 包含以下内容：

```text
Hello world. This is a test script for generating SRT subtitles.
```

运行脚本后，`output.srt` 将包含类似以下内容的字幕：

```text
1
00:00:00,000 --> 00:00:05,000
Hello world.

2
00:00:05,000 --> 00:00:10,000
This is a test script for generating SRT subtitles.
```

## 注意事项

- 确保 `script.txt` 文件存在于脚本同一目录下。
- 脚本会覆盖现有的 `output.srt` 文件。
- 时间分配基于字符数和总时间，可能需要根据实际朗读速度调整 `TOTAL_TIME`。

## 许可证

此项目为开源项目，使用 MIT 许可证。
