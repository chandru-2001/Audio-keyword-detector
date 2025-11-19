def find_keyword_in_transcript(keyword, transcript):
    """
    Returns (found: bool, count: int)
    """
    keyword_lower = keyword.lower()
    text_lower = transcript.lower()
    count = text_lower.count(keyword_lower)
    return (count > 0), count


def find_keyword_with_timestamps(keyword, segments):
    """
    Searches each Whisper segment for the keyword.
    Returns list of matches: [{start, end, text, count}]
    """
    keyword_lower = keyword.lower()
    hits = []

    for seg in segments:
        text = seg["text"].lower()
        count = text.count(keyword_lower)
        if count > 0:
            hits.append({
                "start": seg["start"],
                "end": seg["end"],
                "text": seg["text"],
                "count": count
            })

    return hits
