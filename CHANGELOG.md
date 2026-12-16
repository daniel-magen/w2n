# Changelog

## 1.2.0 (not released yet)

Fixes
- Numbers that end in a scale word were counted twice: "one million two thousand"
  gave 1003002 instead of 1002000. (Mark Colley, PR #84)
- Decimals no longer pick up rounding noise: "seven point five six" gave
  7.5600000000000005, now 7.56. (Mark Colley, PR #85)
- "twenty five hundred" gave 200, "twenty one hundred" gave 120 and
  "hundred and five" gave 500. They now give 2500, 2100 and 105. (idea from PR #63)
- "thousand and five", "million and ten" and similar inputs crashed with
  IndexError. They now work. (test cases from PR #82)
- "one trillion" gave 1. Trillion is now supported.
- "minus five" gave 5. A leading "minus" or "negative" now makes the number
  negative. (same goal as PRs #51 and #52)
- A number with spaces around it, like " 112 ", is now read as 112.

Behaviour changes
- Word sequences that are not a number, like "five five", "one two three" or
  "hundred hundred", now raise ValueError instead of returning a made-up result.
- A misplaced scale word ("one billion million") raises ValueError instead of
  IndexError.

Packaging
- Python 3.9 or newer. Python 2 support is dropped.
- pyproject.toml replaces setup.py; the license is given as the SPDX id "MIT"
  (same goal as PR #86). The unused "future" requirement is gone.
- Type hints and a py.typed marker (same goal as PR #62).
- GitHub Actions tests on Linux, Windows and macOS replace Travis CI.

## 1.1 (June 2017)

Last release by the original author.
