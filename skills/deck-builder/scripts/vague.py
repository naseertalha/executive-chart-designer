"""Is a field really filled? A polite sentence that admits a gap must not pass as an answer."""
import re

VAGUE = re.compile(
    r"^<|\b(tbd|tbc|n/?a|to be (confirmed|decided|defined|determined|added|done|checked)|see (above|below)|as above|same as (above|before)|"
    r"will be (added|checked|done|confirmed)|not (yet )?(done|checked|known|available|filled|written|looked|answered|compared|tested)|"
    r"(no|none) (was |were |is |are )?(available|found|done|made)|could not (be )?(find|found|check|checked)|skipped|placeholder|lorem|various|etc)\b", re.I)


def weak(v, least=1):
    """True when v is empty, shorter than `least` characters, or only says that the answer is missing."""
    s = str('' if v is None else v).strip()
    return len(s) < least or bool(VAGUE.search(s) and len(s) < 160)
