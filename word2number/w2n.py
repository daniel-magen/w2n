import re
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union


american_number_system: Dict[str, Any] = {
    'zero': 0,
    'one': 1,
    'two': 2,
    'three': 3,
    'four': 4,
    'five': 5,
    'six': 6,
    'seven': 7,
    'eight': 8,
    'nine': 9,
    'ten': 10,
    'eleven': 11,
    'twelve': 12,
    'thirteen': 13,
    'fourteen': 14,
    'fifteen': 15,
    'sixteen': 16,
    'seventeen': 17,
    'eighteen': 18,
    'nineteen': 19,
    'twenty': 20,
    'thirty': 30,
    'forty': 40,
    'fifty': 50,
    'sixty': 60,
    'seventy': 70,
    'eighty': 80,
    'ninety': 90,
    'hundred': 100,
    'thousand': 1000,
    'million': 1000000,
    'billion': 1000000000,
    'trillion': 1000000000000,
    'quadrillion': 1000000000000000,
    'lakh': 100000,  # Indian numbering: one lakh is 100,000
    'lac': 100000,
    'crore': 10000000,  # one crore is 10,000,000
    'point': '.'
}

scale_words = ['thousand', 'lakh', 'lac', 'million', 'crore', 'billion', 'trillion', 'quadrillion']

negative_words = ['minus', 'negative']

decimal_words = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']

"""
function to form numeric multipliers for million, billion, thousand etc.
Words before "hundred" are added up and multiplied by 100, so
"twenty five hundred" is 2500 and "one hundred and five" is 105.

input: list of strings
return value: integer
"""


def _check_below_hundred(numbers: List[int]) -> None:
    # allowed: nothing, one word ("seven", "fifteen", "forty"),
    # or a tens word and a unit word ("forty two")
    if len(numbers) <= 1:
        return
    if len(numbers) == 2 and numbers[0] >= 20 and numbers[0] % 10 == 0 and 1 <= numbers[1] <= 9:
        return
    raise ValueError("Malformed number! Please enter a valid number word (eg. two million twenty three thousand and forty nine)")


def number_formation(number_words: List[str]) -> int:
    numbers: List[int] = [american_number_system[word] for word in number_words]
    if numbers.count(100) > 1 or (0 in numbers and len(numbers) > 1):
        raise ValueError("Malformed number! Please enter a valid number word (eg. two million twenty three thousand and forty nine)")
    if 100 in numbers:
        _check_below_hundred(numbers[:numbers.index(100)])
        _check_below_hundred(numbers[numbers.index(100) + 1:])
    else:
        _check_below_hundred(numbers)
    if 100 in numbers:
        hundred_index = numbers.index(100)
        hundreds = sum(numbers[:hundred_index]) or 1  # "hundred" alone means one hundred
        return hundreds * 100 + sum(numbers[hundred_index + 1:])
    return sum(numbers)


def _is_numeral(word: str) -> bool:
    return word[0].isdigit()


def _group_value(group: List[str]) -> Union[int, Decimal]:
    # a group may start with a numeral, as in "20 million", "9.7 million"
    # or "2 hundred and five"; anywhere else a numeral is an error
    if not any(_is_numeral(word) for word in group):
        return number_formation(group)
    rest = group[1:]
    if _is_numeral(group[0]) and not any(_is_numeral(word) for word in rest):
        value = Decimal(group[0])
        if not rest:
            return value
        if rest[0] == 'hundred':
            below: List[int] = [american_number_system[word] for word in rest[1:]]
            if 100 not in below and 0 not in below:
                _check_below_hundred(below)
                return value * 100 + sum(below)
    raise ValueError("Malformed number! Please enter a valid number word (eg. two million twenty three thousand and forty nine)")


"""
function to convert post decimal digit words to numerial digits
input: list of strings
output: double
"""


def _decimal_digits(decimal_digit_words: List[str]) -> Optional[str]:
    decimal_number_str = []
    for dec_word in decimal_digit_words:
        if dec_word not in decimal_words:
            return None
        decimal_number_str.append(str(american_number_system[dec_word]))
    return ''.join(decimal_number_str)


def get_decimal_sum(decimal_digit_words: List[str]) -> float:
    digits = _decimal_digits(decimal_digit_words)
    if digits is None:
        return 0
    return float('0.' + digits)


"""
function to return integer for an input `number_sentence` string
input: string
output: int or double or None
"""


def word_to_num(number_sentence: str) -> Union[int, float]:
    if not isinstance(number_sentence, str):
        raise ValueError("Type of input is not string! Please enter a valid number word (eg. \'two million twenty three thousand and forty nine\')")

    # return the number if user enters a number string, like "112", "-20",
    # "2,345", "4.5" or "19."
    stripped = number_sentence.strip().rstrip('.,;:!? ')
    if re.fullmatch(r"[+-]?(\d{1,3}(,\d{3})+|\d+)(\.\d+)?", stripped):
        stripped = stripped.replace(',', '')
        return float(stripped) if '.' in stripped else int(stripped)

    number_sentence = number_sentence.lower()  # converting input to lowercase

    # split into words; hyphens, commas, full stops and other punctuation
    # only separate words, so "twenty-three." and "five thousand, six hundred" work
    split_words = re.findall(r"[a-z]+|\d+(?:\.\d+)?", number_sentence)

    clean_numbers = []
    clean_decimal_numbers = []

    # removing and, & etc.
    sign = 1
    for index, word in enumerate(split_words):
        next_word = split_words[index + 1] if index + 1 < len(split_words) else ''
        if word in american_number_system:
            clean_numbers.append(word)
        elif _is_numeral(word) and (next_word == 'hundred' or next_word in scale_words):
            clean_numbers.append(word)  # "20 million", "9.7 million", "2 hundred"
        elif word in negative_words and not clean_numbers:
            sign = -1  # "minus five", "negative two point five"

    # Error message if the user enters invalid input!
    if len(clean_numbers) == 0:
        raise ValueError("No valid number words found! Please enter a valid number word (eg. two million twenty three thousand and forty nine)") 

    # Error if user enters a scale word (thousand, million...) or decimal point twice
    if any(clean_numbers.count(word) > 1 for word in scale_words + ['point']):
        raise ValueError("Redundant number word! Please enter a valid number word (eg. two million twenty three thousand and forty nine)")

    # separate decimal part of number (if exists)
    if clean_numbers.count('point') == 1:
        clean_decimal_numbers = clean_numbers[clean_numbers.index('point')+1:]
        clean_numbers = clean_numbers[:clean_numbers.index('point')]

    # "four point nine million": the decimal belongs to the scale word after it
    scales_after_point = [word for word in clean_decimal_numbers if word in scale_words]
    if scales_after_point:
        scale_index = clean_decimal_numbers.index(scales_after_point[0])
        decimal_digits = _decimal_digits(clean_decimal_numbers[:scale_index])
        if not decimal_digits or any(word in scale_words for word in clean_numbers):
            raise ValueError("Malformed number! Please enter a valid number word (eg. two million twenty three thousand and forty nine)")
        whole = number_formation(clean_numbers) if clean_numbers else 0
        clean_numbers = ['{}.{}'.format(whole, decimal_digits)] + clean_decimal_numbers[scale_index:]
        clean_decimal_numbers = []

    total: Union[int, Decimal] = 0  # storing the number to be returned
    group: List[str] = []  # number words since the last scale word (thousand, million...)
    last_scale: Optional[int] = None

    for word in clean_numbers:
        if word in scale_words:
            scale: int = american_number_system[word]
            # scale words must get smaller: "two million three thousand"
            if last_scale is not None and scale >= last_scale:
                raise ValueError("Malformed number! Please enter a valid number word (eg. two million twenty three thousand and forty nine)")
            if group:
                multiplier: Union[int, Decimal] = _group_value(group)
            elif last_scale is None:
                multiplier = 1  # a leading scale word, as in "thousand and five"
            else:
                raise ValueError("Malformed number! Please enter a valid number word (eg. two million twenty three thousand and forty nine)")
            total += multiplier * scale
            group = []
            last_scale = scale
        else:
            group.append(word)

    if group:
        total += _group_value(group)

    total_sum: Union[int, float]
    if isinstance(total, Decimal):  # a numeral such as "9.7" was used
        if total == total.to_integral_value():
            total_sum = int(total)
        elif clean_decimal_numbers:
            raise ValueError("Malformed number! Please enter a valid number word (eg. two million twenty three thousand and forty nine)")
        else:
            total_sum = float(total)
    else:
        total_sum = total

    # adding decimal part to total_sum (if exists)
    if len(clean_decimal_numbers) > 0:
        decimal_digits = _decimal_digits(clean_decimal_numbers)
        if decimal_digits is not None:
            total_sum = float('{}.{}'.format(total_sum, decimal_digits))

    return sign * total_sum
