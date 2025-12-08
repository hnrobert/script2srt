# Text2SRT

一个简单的 Python 脚本，用于将文本脚本转换为 SRT 字幕文件。

## 功能描述

Text2SRT 读取 `text.txt` 文件中的文本内容，根据句子长度和标点符号智能分割成合适的字幕短语，并根据总时间（默认 270 秒）分配时间戳，生成标准的 SRT 字幕文件 `output.srt`。

## 要求

- Python 3.x

## 安装

无需特殊安装，只需确保系统已安装 Python 3.x。

## 用法

1. 将要转换的脚本文本放入 `text.txt` 文件中。
2. 运行脚本：

   ```bash
   python text2srt.py
   ```

3. 生成的 SRT 文件将保存在 `output.srt` 中。

## 配置

脚本中包含一些全局变量，可以根据需要修改：

- `TOTAL_TIME`: 总阅读时间（秒），默认 60 秒。
- `MAX_SENTENCE_LENGTH`: 最大句子长度（字符数），默认 120。
- `MIN_SENTENCE_LENGTH`: 最小句子长度（字符数），默认 30。
- `ABBREVIATIONS`: 缩写列表，用于避免错误分割。
- `CONJUNCTIONS`: 连词列表，用于分割长句子。

## 示例

假设 `text.txt` 包含以下内容：

```text
Hello world. This is a tool written in a couple of minutes for generating SRT subtitles.

The python script, text2srt, will read the text and split it into manageable subtitle chunks. Each chunk will be timed evenly across the total duration of the video.

Assume you want to generate subtitles for a video that has a fixed total duration like 60s for this file, meanwhile there are some complex sentences without comma similar to the one you are currently reading in your text that seems too long to display at the same time so you have to split them using AI but worrying that they may modify some of your contents before you find this tool, this tool may suits you, ensuring every piece of text is arranged properly & naturally in general.

If you find any bug, please report it with an Issue.
```

运行脚本后，`output.srt` 将包含类似以下内容的字幕：

```text
1
00:00:00,000 --> 00:00:00,828
Hello world.

2
00:00:01,828 --> 00:00:07,000
This is a tool written in a couple of minutes for generating SRT subtitles.

3
00:00:08,000 --> 00:00:14,414
The python script, text2srt, will read the text and split it into manageable subtitle chunks.

4
00:00:15,414 --> 00:00:20,310
Each chunk will be timed evenly across the total duration of the video.

5
00:00:21,310 --> 00:00:28,552
Assume you want to generate subtitles for a video that has a fixed total duration like 60s for this file,

6
00:00:29,052 --> 00:00:34,224
meanwhile there are some complex sentences without comma similar to the one

7
00:00:34,224 --> 00:00:38,983
you are currently reading in your text that seems too long to display

8
00:00:38,983 --> 00:00:42,776
at the same time so you have to split them using AI but

9
00:00:42,776 --> 00:00:48,155
worrying that they may modify some of your contents before you find this tool,

10
00:00:48,655 --> 00:00:55,414
this tool may suits you, ensuring every piece of text is arranged properly & naturally in general.

11
00:00:56,414 --> 00:01:00,000
If you find any bug, please report it with an Issue.
```

## 注意事项

- 确保 `text.txt` 文件存在于脚本同一目录下。
- 脚本会覆盖现有的 `output.srt` 文件。
- 时间分配基于字符数和总时间，可能需要根据实际朗读速度调整 `TOTAL_TIME`。

## 许可证

此项目为开源项目，使用 MIT 许可证。
