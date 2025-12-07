import re

# 全局变量：设置整段脚本完全读完的时间（秒）
TOTAL_TIME = 270

# 句子长度限制
MAX_SENTENCE_LENGTH = 120  # 最大字符数
MIN_SENTENCE_LENGTH = 30   # 最小字符数

# 缩写列表，用于忽略分割
ABBREVIATIONS = ['e.g.', 'i.e.', 'etc.', 'vs.',
                 'cf.', 'al.', 'Dr.', 'Mr.', 'Mrs.', 'Ms.']

# 连词列表，用于分割长句子
CONJUNCTIONS = ['and', 'or', 'but', 'with', 'for', 'so', 'because', 'although',
                'while', 'since', 'if', 'then', 'as', 'by', 'in', 'on', 'at',
                'to', 'from', 'of']


def is_abbreviation_end(text):
    """检查文本是否以缩写结尾"""
    return any(text.endswith(abbr) for abbr in ABBREVIATIONS)


def split_by_period(text):
    """按句号分割，但忽略缩写"""
    sentences = []
    parts = re.split(r'([.!?])', text)

    i = 0
    while i < len(parts):
        if i + 1 < len(parts):
            sentence = parts[i] + parts[i + 1]
            # 检查是否是缩写
            if is_abbreviation_end(sentence.strip()) and i + 2 < len(parts):
                # 合并下一个句子
                sentence += ' ' + parts[i + 2]
                if i + 3 < len(parts):
                    sentence += parts[i + 3]
                    i += 4
                else:
                    i += 3
            else:
                i += 2
            sentences.append(sentence.strip())
        else:
            if parts[i].strip():
                sentences.append(parts[i].strip())
            i += 1

    return [s for s in sentences if s]


def split_by_comma(text):
    """按逗号分割"""
    parts = re.split(r'([,])', text)
    phrases = []
    for i in range(0, len(parts) - 1, 2):
        phrase = parts[i] + parts[i + 1]
        phrases.append(phrase.strip())
    if len(parts) % 2 == 1:
        phrases.append(parts[-1].strip())
    return [p for p in phrases if p]


def split_by_conjunction(text):
    """按连词分割，从中间往两侧找最接近中间的连词"""
    words = text.split()
    if len(words) < 3:
        return None

    mid = len(words) // 2
    best_index = -1
    min_distance = float('inf')

    # 从中间往两侧找
    for i in range(len(words)):
        if words[i].lower() in CONJUNCTIONS:
            distance = abs(i - mid)
            if distance < min_distance:
                min_distance = distance
                best_index = i

    if best_index != -1:
        part1 = ' '.join(words[:best_index])
        part2 = ' '.join(words[best_index:])
        return [part1.strip(), part2.strip()]

    return None


def split_by_middle(text):
    """从中间按空格分割"""
    words = text.split()
    mid = len(words) // 2
    part1 = ' '.join(words[:mid])
    part2 = ' '.join(words[mid:])
    return [part1.strip(), part2.strip()]


def process_long_text(text):
    """处理超长文本，返回 (phrase, is_comma_split) 列表"""
    if len(text) <= MAX_SENTENCE_LENGTH:
        return [(text, False)]

    # 尝试按逗号分割
    comma_parts = split_by_comma(text)
    if len(comma_parts) > 1:
        result = []
        for part in comma_parts:
            if len(part) > MAX_SENTENCE_LENGTH:
                # 递归处理超长部分
                sub_result = process_long_part(part)
                result.extend([(p, False) for p in sub_result])  # 子部分不是逗号分割的
            else:
                result.append((part, True))  # 标记为逗号分割
        return result

    # 没有逗号，尝试按连词分割
    parts = process_long_part(text)
    return [(p, False) for p in parts]


def process_long_part(text):
    """处理没有逗号的超长文本"""
    if len(text) <= MAX_SENTENCE_LENGTH:
        return [text]

    # 尝试按连词分割
    conj_parts = split_by_conjunction(text)
    if conj_parts:
        result = []
        for part in conj_parts:
            if len(part) > MAX_SENTENCE_LENGTH:
                # 按中间分割
                result.extend(split_by_middle(part))
            else:
                result.append(part)
        return result

    # 没有连词，按中间分割
    return split_by_middle(text)


def format_time(seconds):
    """格式化时间为SRT格式"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:06.3f}".replace('.', ',')


# 主程序
if __name__ == "__main__":
    # 读取脚本内容
    with open('script.txt', 'r', encoding='utf-8') as f:
        text = f.read()

    # 1. 按换行符分割
    lines = text.split('\n')

    all_phrases_with_flag = []

    # 2. 对每一行按句号分割
    for line in lines:
        line = line.strip()
        if not line:
            continue

        sentences = split_by_period(line)

        # 3. 对每个句子检查长度并分割
        for sentence in sentences:
            phrases_with_flag = process_long_text(sentence)
            all_phrases_with_flag.extend(phrases_with_flag)

    # 4. 合并相邻的由逗号分隔且合并后不超过MAX的短语
    merged_phrases_with_flag = []
    i = 0
    while i < len(all_phrases_with_flag):
        phrase, is_comma = all_phrases_with_flag[i]
        if is_comma and i + 1 < len(all_phrases_with_flag) and not phrase.endswith('.'):
            next_phrase, next_is_comma = all_phrases_with_flag[i + 1]
            if next_is_comma and len(phrase + ', ' + next_phrase) <= MAX_SENTENCE_LENGTH:
                # 合并
                if phrase.endswith(('.', '!', '?', ',')):
                    merged_phrase = phrase + ' ' + next_phrase
                else:
                    merged_phrase = phrase + ', ' + next_phrase
                merged_phrases_with_flag.append(
                    (merged_phrase, True))  # 合并后的仍为comma
                i += 2  # 跳过下一个
                continue
        merged_phrases_with_flag.append((phrase, is_comma))
        i += 1

    # 清理多余的逗号和空格
    all_phrases_with_flag = [(re.sub(r',+', ',', p.strip()), f)
                             for p, f in merged_phrases_with_flag if p.strip()]

    # 提取短语列表
    all_phrases = [p for p, f in all_phrases_with_flag]

    # 计算总字符数
    total_chars = sum(len(p) for p in all_phrases)
    num_phrases = len(all_phrases)

    # 计算间隔列表
    intervals = []
    for i in range(len(all_phrases) - 1):
        phrase = all_phrases[i]
        next_phrase = all_phrases[i+1]
        if phrase.endswith(('.', '!', '?')) or next_phrase.startswith(('.', '!', '?')):
            intervals.append(1.0)
        else:
            current_is_comma = all_phrases_with_flag[i][1]
            next_is_comma = all_phrases_with_flag[i+1][1]
            if current_is_comma or next_is_comma:
                intervals.append(0.5)
            else:
                intervals.append(0.0)
    intervals.append(0.0)  # 最后一条

    # 计算总间隔时间
    total_intervals = sum(intervals)

    # 计算阅读时间
    reading_time = TOTAL_TIME - total_intervals

    if reading_time <= 0:
        print("警告：总时间太短，无法分配给所有句子。")
        reading_time = total_chars * 0.1  # 使用默认速度

    # 每个字符的时间
    char_time = reading_time / total_chars if total_chars > 0 else 0

    # 生成SRT内容
    srt_content = []
    current_time = 0.0

    for i, phrase in enumerate(all_phrases, 1):
        duration = len(phrase) * char_time
        start = current_time
        end = start + duration

        srt_content.append(f"{i}")
        srt_content.append(f"{format_time(start)} --> {format_time(end)}")
        srt_content.append(phrase)
        srt_content.append("")

        current_time = end + intervals[i-1]    # 写入SRT文件
    with open('output.srt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(srt_content))

    print(f"SRT文件已生成：output.srt")
    print(f"共生成 {num_phrases} 条字幕")
    print(f"总字符数：{total_chars}")
    print(f"每字符时间：{char_time:.4f}秒")
