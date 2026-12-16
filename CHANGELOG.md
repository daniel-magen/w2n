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
- Commas, full stops and other punctuation no longer break a number:
  "Twenty three." gave 20 and "five thousand, six hundred" gave 130. (#41, #76;
  same idea as PR #36)
- A numeral before "hundred" or a scale word now counts: "20 million" and
  "9.7 million" gave 1000000, now 20000000 and 9700000. (#3, #22)
- A string that is only a number may have a sign or thousands commas:
  "-20" gives -20 and "2,345" gives 2345. (#79)
- A string that is only a number may also have a decimal part or a trailing
  full stop or comma: "2.3", "-4.34" and "19." now work. (test cases from
  PRs #51 and #52)
- "four point nine million" gave 4 and "two point five billion" gave 2. They now
  give 4900000 and 2500000000.
- "quadrillion", and the Indian "lakh" (also "lac") and "crore", are supported.
  (#21, #32)
- `import word2number; word2number.word_to_num(...)` now works as well as
  `from word2number import w2n`. (#49, #64)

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
