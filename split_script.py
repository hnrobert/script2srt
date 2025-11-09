import re

# 全局变量：设置整段脚本完全读完的时间（秒）
TOTAL_TIME = 270  # 例如，10分钟，可以根据需要调整

# 句子长度限制
MIN_SENTENCE_LENGTH = 30  # 最小字符数
MAX_SENTENCE_LENGTH = 150  # 最大字符数

# 读取脚本内容
with open('script.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# 首先按句号分割成句子
sentences = re.split(r'([.!?])', text)
sentences = [sentences[i] + sentences[i+1]
             for i in range(0, len(sentences)-1, 2)] + ([sentences[-1]] if len(sentences) % 2 else [])
sentences = [s.strip() for s in sentences if s.strip()]

# 然后在每个句子内按逗号分割成短语
phrases = []
for sentence in sentences:
    parts = re.split(r'([,])', sentence)
    parts = [parts[i] + parts[i+1]
             for i in range(0, len(parts)-1, 2)] + ([parts[-1]] if len(parts) % 2 else [])
    phrases.extend([p.strip() for p in parts if p.strip()])

# 处理换行符：如果短语包含换行符，按换行符分割成多个字幕
new_phrases = []
for phrase in phrases:
    if '\n' in phrase:
        sub_phrases = phrase.split('\n')
        new_phrases.extend([sub.strip() for sub in sub_phrases if sub.strip()])
    else:
        new_phrases.append(phrase)
phrases = new_phrases

# 合并缩写，如 e.g.
merged_phrases = []
for phrase in phrases:
    if phrase == 'g.' and merged_phrases:
        merged_phrases[-1] += phrase
    else:
        merged_phrases.append(phrase)
phrases = merged_phrases

# 现在处理长度：合并短的，分割长的
final_sentences = []
i = 0
while i < len(phrases):
    current = phrases[i]
    # 如果当前太短，尝试合并下一个
    while len(current) < MIN_SENTENCE_LENGTH and i + 1 < len(phrases):
        current += ", " + phrases[i+1]
        i += 1
    # 如果合并后太长，分割
    if len(current) > MAX_SENTENCE_LENGTH:
        # 简单分割：按空格分割，但尽量保持完整
        words = current.split()
        temp = ""
        for word in words:
            if len(temp + " " + word) > MAX_SENTENCE_LENGTH:
                if temp:
                    final_sentences.append(temp.strip())
                temp = word
            else:
                temp += " " + word if temp else word
        if temp:
            final_sentences.append(temp.strip())
    else:
        final_sentences.append(current)
    i += 1

# 清理多余的逗号
final_sentences = [re.sub(r',+', ',', s) for s in final_sentences]

# 计算总字符数
total_chars = sum(len(s) for s in final_sentences)

# 总阅读时间 = TOTAL_TIME - (句子数 - 1) * 1  # 每个换行符空1s，即句子间间隔1s
num_sentences = len(final_sentences)
if num_sentences > 1:
    reading_time = TOTAL_TIME - (num_sentences - 1) * 1
else:
    reading_time = TOTAL_TIME

if reading_time <= 0:
    raise ValueError("总时间太短，无法分配给所有句子。")

# 每个字符的时间
char_time = reading_time / total_chars

# 生成SRT内容
srt_content = []
current_time = 0.0


def format_time(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:06.3f}"


for i, sentence in enumerate(final_sentences, 1):
    duration = len(sentence) * char_time
    start = current_time
    end = start + duration
    srt_content.append(
        f"{i}\n{format_time(start)} --> {format_time(end)}\n{sentence}\n")
    current_time = end + 1.0  # 每个换行符空1s

# 写入SRT文件
with open('output.srt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(srt_content))

print("SRT文件已生成：output.srt")
