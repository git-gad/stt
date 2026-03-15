from decoder import more_dang_list, less_dang_list
import re


_more_lower = [t.lower() for t in more_dang_list]
_less_lower = [t.lower() for t in less_dang_list]


def analyze_text(text):
    if not text:
        return {
            'total_words': 0,
            'more_dang_occurrences': 0,
            'less_dang_occurrences': 0,
            'normal_words': 0,
            'more_dang_pct': 0.0,
            'less_dang_pct': 0.0,
            'normal_pct': 0.0,
            'has_more_dang': False,
            'has_less_dang': False,
            'more_dang_hits': [],
            'less_dang_hits': [],
            'more_dang_count': 0,
            'less_dang_count': 0,
        }

    text_lower = text.lower()

    total_words = len(re.findall(r"\b\w+\b", text_lower))

    def count_phrase_occurrences(phrase_lower):
        # Escape and allow flexible whitespace in multi-word phrases
        pattern = r"\b" + re.escape(phrase_lower).replace(r"\ ", r"\s+") + r"\b"
        return len(re.findall(pattern, text_lower))

    more_hits = []
    less_hits = []
    more_occurrences = 0
    less_occurrences = 0

    for term, term_lower in zip(more_dang_list, _more_lower):
        count = count_phrase_occurrences(term_lower)
        if count > 0:
            more_hits.append(term)
            more_occurrences += count

    for term, term_lower in zip(less_dang_list, _less_lower):
        count = count_phrase_occurrences(term_lower)
        if count > 0:
            less_hits.append(term)
            less_occurrences += count

    normal_words = max(total_words - more_occurrences - less_occurrences, 0)
    denom = max(total_words, 1)

    return {
        'total_words': total_words,
        'more_dang_occurrences': more_occurrences,
        'less_dang_occurrences': less_occurrences,
        'normal_words': normal_words,
        'more_dang_pct': round((more_occurrences / denom) * 100, 2),
        'less_dang_pct': round((less_occurrences / denom) * 100, 2),
        'normal_pct': round((normal_words / denom) * 100, 2),
        'has_more_dang': len(more_hits) > 0,
        'has_less_dang': len(less_hits) > 0,
        'more_dang_hits': more_hits,
        'less_dang_hits': less_hits,
        'more_dang_count': len(more_hits),
        'less_dang_count': len(less_hits),
    }
