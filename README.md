# Text2SRT

A simple Python script for converting text scripts to SRT subtitle files.

## Features

Text2SRT reads the text content from the `text.txt` file, intelligently splits it into suitable subtitle phrases based on sentence length and punctuation, and assigns timestamps based on the total time (default 60 seconds) to generate a standard SRT subtitle file `output.srt`.

## Requirements

- Python 3.x

## Installation

Install the package using pip:

```bash
pip install .
```

Or for development:

```bash
pip install -e .
```

## Usage

1. Place the script text to be converted into the `text.txt` file.
2. Run the script using one of the following methods:

   ```bash
   # As a command
   text2srt

   # As a module
   python -m text2srt

   # Import and run
   python -c "import text2srt; text2srt.main()"
   ```

3. The generated SRT file will be saved in `output.srt`.

## Configuration

The script contains some global variables that can be modified as needed:

- `TOTAL_TIME`: Total reading time (seconds), default 60 seconds.
- `MAX_SENTENCE_LENGTH`: Maximum sentence length (characters), default 120.
- `MIN_SENTENCE_LENGTH`: Minimum sentence length (characters), default 30.
- `ABBREVIATIONS`: List of abbreviations to avoid incorrect splitting.
- `CONJUNCTIONS`: List of conjunctions for splitting long sentences.

## Example

Assuming `text.txt` contains the following content:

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
