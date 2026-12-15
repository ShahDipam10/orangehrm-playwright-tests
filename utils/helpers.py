import re
from re import Pattern


def url_contains(fragment: str) -> Pattern[str]:
    """Regex for expect(page).to_have_url(...).

    Playwright resolves glob patterns against base_url, so `**/x` never matches;
    a regex avoids that and is independent of the `/web/index.php` prefix.
    """
    return re.compile(re.escape(fragment))
