import re

# Global variable: Set the time (seconds) to finish reading the entire script
TOTAL_TIME = 60

# Sentence length limits
MAX_SENTENCE_LENGTH = 120  # Maximum characters
MIN_SENTENCE_LENGTH = 30   # Minimum characters

# List of abbreviations to ignore splitting
ABBREVIATIONS = ['e.g.', 'i.e.', 'etc.', 'vs.',
                 'cf.', 'al.', 'Dr.', 'Mr.', 'Mrs.', 'Ms.']

# List of conjunctions for splitting long sentences
CONJUNCTIONS = ['and', 'or', 'but', 'with', 'for', 'so', 'because', 'although',
                'while', 'since', 'if', 'then', 'as', 'by', 'in', 'on', 'at',
                'to', 'from', 'of']


def is_abbreviation_end(text):
    """Check if the text ends with an abbreviation"""
    return any(text.endswith(abbr) for abbr in ABBREVIATIONS)


def split_by_period(text):
    """Split by period, but ignore abbreviations"""
    sentences = []
    parts = re.split(r'([.!?])', text)

    i = 0
    while i < len(parts):
        if i + 1 < len(parts):
            sentence = parts[i] + parts[i + 1]
            # Check if it's an abbreviation
            if is_abbreviation_end(sentence.strip()) and i + 2 < len(parts):
                # Merge with the next sentence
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
    """Split by comma"""
    parts = re.split(r'([,])', text)
    phrases = []
    for i in range(0, len(parts) - 1, 2):
        phrase = parts[i] + parts[i + 1]
        phrases.append(phrase.strip())
    if len(parts) % 2 == 1:
        phrases.append(parts[-1].strip())
    return [p for p in phrases if p]


def split_by_conjunction(text):
    """Split by conjunction, finding the one closest to the middle"""
    words = text.split()
    if len(words) < 3:
        return None

    mid = len(words) // 2
    best_index = -1
    min_distance = float('inf')

    # Search from middle outwards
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
    """Split from the middle by spaces"""
    words = text.split()
    mid = len(words) // 2
    part1 = ' '.join(words[:mid])
    part2 = ' '.join(words[mid:])
    return [part1.strip(), part2.strip()]


def process_long_text(text):
    """Process long text, return list of (phrase, is_comma_split)"""
    if len(text) <= MAX_SENTENCE_LENGTH:
        return [(text, False)]

    # Try splitting by comma
    comma_parts = split_by_comma(text)
    if len(comma_parts) > 1:
        result = []
        for part in comma_parts:
            if len(part) > MAX_SENTENCE_LENGTH:
                # Recursively process long parts
                sub_result = process_long_part(part)
                # Sub-parts are not comma-split
                result.extend([(p, False) for p in sub_result])
            else:
                result.append((part, True))  # Mark as comma-split
        return result

    # No commas, try splitting by conjunction
    parts = process_long_part(text)
    return [(p, False) for p in parts]


def process_long_part(text):
    """Process long text without commas"""
    if len(text) <= MAX_SENTENCE_LENGTH:
        return [text]

    # Try splitting by conjunction
    conj_parts = split_by_conjunction(text)
    if conj_parts:
        result = []
        for part in conj_parts:
            if len(part) > MAX_SENTENCE_LENGTH:
                # Split by middle
                result.extend(split_by_middle(part))
            else:
                result.append(part)
        return result

    # No conjunction, split by middle
    return split_by_middle(text)


def format_time(seconds):
    """Format time to SRT format"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:06.3f}".replace('.', ',')


def main():
    # Read script content
    with open('text.txt', 'r', encoding='utf-8') as f:
        text = f.read()

    # 1. Split by line breaks
    lines = text.split('\n')

    all_phrases_with_flag = []

    # 2. Split each line by period
    for line in lines:
        line = line.strip()
        if not line:
            continue

        sentences = split_by_period(line)

        # 3. Check length and split each sentence
        for sentence in sentences:
            phrases_with_flag = process_long_text(sentence)
            all_phrases_with_flag.extend(phrases_with_flag)

    # 4. Merge adjacent comma-split phrases if combined length <= MAX
    merged_phrases_with_flag = []
    i = 0
    while i < len(all_phrases_with_flag):
        phrase, is_comma = all_phrases_with_flag[i]
        if is_comma and i + 1 < len(all_phrases_with_flag) and not phrase.endswith('.'):
            next_phrase, next_is_comma = all_phrases_with_flag[i + 1]
            if next_is_comma and len(phrase + ', ' + next_phrase) <= MAX_SENTENCE_LENGTH:
                # Merge
                if phrase.endswith(('.', '!', '?', ',')):
                    merged_phrase = phrase + ' ' + next_phrase
                else:
                    merged_phrase = phrase + ', ' + next_phrase
                merged_phrases_with_flag.append(
                    (merged_phrase, True))  # Merged is still comma
                i += 2  # Skip next
                continue
        merged_phrases_with_flag.append((phrase, is_comma))
        i += 1

    # Clean up extra commas and spaces
    all_phrases_with_flag = [(re.sub(r',+', ',', p.strip()), f)
                             for p, f in merged_phrases_with_flag if p.strip()]

    # Extract phrase list
    all_phrases = [p for p, f in all_phrases_with_flag]

    # Calculate total characters
    total_chars = sum(len(p) for p in all_phrases)
    num_phrases = len(all_phrases)

    # Calculate interval list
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
    intervals.append(0.0)  # Last one

    # Calculate total interval time
    total_intervals = sum(intervals)

    # Calculate reading time
    reading_time = TOTAL_TIME - total_intervals

    if reading_time <= 0:
        print("Warning: Total time is too short to allocate to all sentences.")
        reading_time = total_chars * 0.1  # Use default speed

    # Time per character
    char_time = reading_time / total_chars if total_chars > 0 else 0

    # Generate SRT content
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

        current_time = end + intervals[i-1]    # Write to SRT file
    with open('output.srt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(srt_content))

    print(f"SRT file generated: output.srt")
    print(f"Total subtitles: {num_phrases}")
    print(f"Total characters: {total_chars}")
    print(f"Time per character: {char_time:.4f} seconds")


if __name__ == "__main__":
    main()
