"""
Presentation-only template filters for the SHAKE UI.

Alerts render a flash message as a bold title (its first sentence) plus a lighter detail line
(the rest), as in the reference screens. The message text itself is never changed, so views and
tests keep working with the full string.
"""

import re

from django import template

register = template.Library()

# A sentence ends at ".", "!" or "?" followed by whitespace and a capital letter, so abbreviations
# such as "e.g." and decimals such as "0.01" inside a sentence do not split it.
_SENTENCE_SPLIT = re.compile(r"^(.+?[.!?])\s+(?=[A-Z])(.+)$", re.DOTALL)

# Generic "fix the form" endings that an on-page error count can replace.
_GENERIC_FORM_DETAIL = re.compile(r"\b(review|fix)\b.*\bbelow\b", re.IGNORECASE)


def _split(message):
    text = str(message).strip()
    match = _SENTENCE_SPLIT.match(text)
    if not match:
        return text, ""
    return match.group(1), match.group(2).strip()


@register.filter
def alert_title(message):
    """First sentence of a flash message (the whole message when it is one sentence)."""
    return _split(message)[0]


@register.filter
def alert_detail(message):
    """Everything after the first sentence of a flash message ("" when there is none)."""
    return _split(message)[1]


@register.filter
def is_generic_form_detail(detail):
    """True when a detail line only says "review / fix the errors below" (an error count says it better)."""
    return bool(detail) and bool(_GENERIC_FORM_DETAIL.search(str(detail)))


@register.filter
def field_error_count(form):
    """Number of fields (plus non-field errors) with at least one error on a bound form."""
    errors = getattr(form, "errors", None)
    return len(errors) if errors else 0
