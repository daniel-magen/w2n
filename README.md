# Word to Number

This is a Python module to convert number words (eg. twenty one) to numeric digits (21).
It works for numbers up to the quadrillions, the Indian lakh and crore, negative
numbers ("minus five"), decimals ("two point three") and numerals mixed with scale
words ("9.7 million").
Below is the installation, usage and other details of this module.

## Installation

    pip install word2number

word2number 1.2 needs Python 3.9 or newer and has no dependencies.

## Usage

First you have to import the module using the below code.

    from word2number import w2n

Then you can use the **word_to_num** method to convert a number-word to numeric digits, as shown below.
```
>>> w2n.word_to_num("two million three thousand nine hundred and eighty four")
2003984
>>> w2n.word_to_num("twenty five hundred")
2500
>>> w2n.word_to_num("one trillion")
1000000000000
>>> w2n.word_to_num("minus five")
-5
>>> w2n.word_to_num("two point three")
2.3
>>> w2n.word_to_num("9.7 million")
9700000
>>> w2n.word_to_num("two point five billion")
2500000000
>>> w2n.word_to_num("twenty five lakh")
2500000
>>> w2n.word_to_num("Twenty three.")
23
>>> w2n.word_to_num("112")
112
>>> w2n.word_to_num("one hundred thirty-five")
135
```
Input that is not a number raises `ValueError`:
```
>>> w2n.word_to_num("million million")
ValueError: Redundant number word! Please enter a valid number word (eg. two million twenty three thousand and forty nine)
>>> w2n.word_to_num("blah")
ValueError: No valid number words found! Please enter a valid number word (eg. two million twenty three thousand and forty nine)
```
## Bugs/Errors

If you find a bug, please open an issue on [GitHub](https://github.com/akshaynagpal/w2n/issues)
with an example input, the result you got and the result you expected.

## Changes

See [CHANGELOG.md](CHANGELOG.md).

## Contributors
- Ben Batorsky [bpben](https://github.com/bpben)
- Alex [ledovsky](https://github.com/ledovsky)
- Tal Yarkoni [tyarkoni](https://github.com/tyarkoni)
- ButteredGroove [ButteredGroove](https://github.com/ButteredGroove)

## License
The MIT License (MIT)

Copyright (c) 2016 Akshay Nagpal (https://github.com/akshaynagpal)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
