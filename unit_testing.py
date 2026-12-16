import unittest
from word2number import w2n


class TestW2N(unittest.TestCase):
    def test_positives(self):
        self.assertEqual(w2n.word_to_num("two million three thousand nine hundred and eighty four"), 2003984)
        self.assertEqual(w2n.word_to_num("nineteen"), 19)
        self.assertEqual(w2n.word_to_num("two thousand and nineteen"), 2019)
        self.assertEqual(w2n.word_to_num("two million three thousand and nineteen"), 2003019)
        self.assertEqual(w2n.word_to_num('three billion'), 3000000000)
        self.assertEqual(w2n.word_to_num('three million'), 3000000)
        self.assertEqual(w2n.word_to_num('one hundred twenty three million four hundred fifty six thousand seven hundred and eighty nine')
, 123456789)
        self.assertEqual(w2n.word_to_num('eleven'), 11)
        self.assertEqual(w2n.word_to_num('nineteen billion and nineteen'), 19000000019)
        self.assertEqual(w2n.word_to_num('one hundred and forty two'), 142)
        self.assertEqual(w2n.word_to_num('112'), 112)
        self.assertEqual(w2n.word_to_num('11211234'), 11211234)
        self.assertEqual(w2n.word_to_num(' 112 '), 112)
        self.assertEqual(w2n.word_to_num('five'), 5)
        self.assertEqual(w2n.word_to_num('two million twenty three thousand and forty nine'), 2023049)
        self.assertEqual(w2n.word_to_num('two point three'), 2.3)
        self.assertEqual(w2n.word_to_num('two million twenty three thousand and forty nine point two three six nine'), 2023049.2369)
        self.assertEqual(w2n.word_to_num('one billion two million twenty three thousand and forty nine point two three six nine'), 1002023049.2369)
        self.assertEqual(w2n.word_to_num('point one'), 0.1)
        self.assertEqual(w2n.word_to_num('point'), 0)
        self.assertEqual(w2n.word_to_num('point nineteen'), 0)
        self.assertEqual(w2n.word_to_num('one hundred thirty-five'), 135)
        self.assertEqual(w2n.word_to_num('hundred'), 100)
        self.assertEqual(w2n.word_to_num('thousand'), 1000)
        self.assertEqual(w2n.word_to_num('million'), 1000000)
        self.assertEqual(w2n.word_to_num('billion'), 1000000000)
        self.assertEqual(w2n.word_to_num('nine point nine nine nine'), 9.999)
        self.assertEqual(w2n.word_to_num('seventh point nineteen'), 0)
        self.assertEqual(w2n.word_to_num('one million one thousand'), 1001000)
        self.assertEqual(w2n.word_to_num('two million thirty thousand'), 2030000)
        self.assertEqual(w2n.word_to_num('one million two hundred thousand'), 1200000)
        self.assertEqual(w2n.word_to_num('five million six hundred thousand'), 5600000)
        self.assertEqual(
            w2n.word_to_num('one billion one million one thousand'),
            1001001000,
        )
        self.assertEqual(w2n.word_to_num('one billion one million'), 1001000000)
        self.assertEqual(
            w2n.word_to_num('one million one thousand point five'),
            1001000.5,
        )
        self.assertEqual(w2n.word_to_num('three point nine seven'), 3.97)
        self.assertEqual(w2n.word_to_num('two point seven eight'), 2.78)
        self.assertEqual(w2n.word_to_num('one point eight six'), 1.86)
        self.assertEqual(w2n.word_to_num('two point seven two'), 2.72)
        self.assertEqual(w2n.word_to_num('one point eight four'), 1.84)
        self.assertEqual(w2n.word_to_num('two point two eight'), 2.28)
        self.assertEqual(w2n.word_to_num('two point four seven'), 2.47)
        self.assertEqual(w2n.word_to_num('one point five nine'), 1.59)
        self.assertEqual(w2n.word_to_num('two point zero zero five'), 2.005)
        self.assertEqual(w2n.word_to_num('two point nineteen'), 2)

    def test_leading_scale_word(self):
        # cases from PR #82 by Dawshane Jerrynass Djie-Edze
        self.assertEqual(w2n.word_to_num("thousand and five"), 1005)
        self.assertEqual(w2n.word_to_num("thousand twenty"), 1020)
        self.assertEqual(w2n.word_to_num("million and ten"), 1000010)
        self.assertEqual(w2n.word_to_num("billion and one"), 1000000001)
        self.assertEqual(w2n.word_to_num("million two thousand and fifty"), 1002050)
        self.assertEqual(w2n.word_to_num("thousand point five"), 1000.5)
        self.assertEqual(w2n.word_to_num("million point zero five"), 1000000.05)

    def test_bad_scale_order_is_value_error(self):
        self.assertRaises(ValueError, w2n.word_to_num, "million billion")
        self.assertRaises(ValueError, w2n.word_to_num, "one billion million")
        self.assertRaises(ValueError, w2n.word_to_num, "")
        self.assertRaises(ValueError, w2n.word_to_num, "   ")
        self.assertRaises(ValueError, w2n.word_to_num, "random text with no numbers")

    def test_hundreds(self):
        self.assertEqual(w2n.word_to_num("twenty five hundred"), 2500)
        self.assertEqual(w2n.word_to_num("twenty one hundred"), 2100)
        self.assertEqual(w2n.word_to_num("nineteen hundred and eighty four"), 1984)
        self.assertEqual(w2n.word_to_num("twelve hundred"), 1200)
        self.assertEqual(w2n.word_to_num("twenty five hundred thousand"), 2500000)
        self.assertEqual(w2n.word_to_num("hundred and five"), 105)
        self.assertEqual(w2n.word_to_num("hundred twenty five"), 125)
        self.assertEqual(w2n.word_to_num("hundred and five point two"), 105.2)
        self.assertEqual(w2n.word_to_num("billion and one hundred"), 1000000100)

    def test_trillion(self):
        self.assertEqual(w2n.word_to_num("one trillion"), 1000000000000)
        self.assertEqual(w2n.word_to_num("trillion"), 1000000000000)
        self.assertEqual(w2n.word_to_num("two trillion three billion"), 2003000000000)
        self.assertEqual(w2n.word_to_num("nine hundred ninety nine trillion nine hundred ninety nine billion nine hundred ninety nine million nine hundred ninety nine thousand nine hundred ninety nine"), 999999999999999)
        self.assertRaises(ValueError, w2n.word_to_num, "one trillion two trillion")
        self.assertRaises(ValueError, w2n.word_to_num, "one billion one trillion")

    def test_decimal_before_scale_word(self):
        # these gave 4, 2, 0 and 1 because the part after "point" was dropped
        self.assertEqual(w2n.word_to_num("four point nine million"), 4900000)
        self.assertEqual(w2n.word_to_num("two point five billion"), 2500000000)
        self.assertEqual(w2n.word_to_num("point five million"), 500000)
        self.assertEqual(w2n.word_to_num("one point two three four five thousand"), 1234.5)
        self.assertEqual(w2n.word_to_num("minus three point five thousand"), -3500)
        self.assertEqual(w2n.word_to_num("one point five million two hundred thousand"), 1700000)
        self.assertEqual(w2n.word_to_num("twenty one point zero five crore"), 210500000)
        self.assertRaises(ValueError, w2n.word_to_num, "two point million")
        self.assertRaises(ValueError, w2n.word_to_num, "one thousand point five million")
        self.assertRaises(ValueError, w2n.word_to_num, "two point five million point three")
        self.assertRaises(ValueError, w2n.word_to_num, "one point two three four five six thousand point five")

    def test_quadrillion(self):
        # issue #21
        self.assertEqual(w2n.word_to_num("one quadrillion two hundred thirty four trillion one hundred twenty three billion four hundred twelve million three hundred forty one thousand two hundred thirty four"), 1234123412341234)
        self.assertEqual(w2n.word_to_num("quadrillion"), 10 ** 15)
        self.assertRaises(ValueError, w2n.word_to_num, "one trillion one quadrillion")

    def test_indian_numbering(self):
        # issue #32
        self.assertEqual(w2n.word_to_num("one lakh"), 100000)
        self.assertEqual(w2n.word_to_num("twenty five lakh"), 2500000)
        self.assertEqual(w2n.word_to_num("one crore twenty lakh thirty thousand"), 12030000)
        self.assertEqual(w2n.word_to_num("five lac two thousand and one"), 502001)
        self.assertEqual(w2n.word_to_num("1.5 crore"), 15000000)
        self.assertRaises(ValueError, w2n.word_to_num, "one lakh one crore")
        self.assertRaises(ValueError, w2n.word_to_num, "one lakh two lakh")

    def test_minus_and_negative(self):
        self.assertEqual(w2n.word_to_num("minus five"), -5)
        self.assertEqual(w2n.word_to_num("negative twenty"), -20)
        self.assertEqual(w2n.word_to_num("Minus two thousand and nineteen"), -2019)
        self.assertEqual(w2n.word_to_num("negative point six"), -0.6)
        self.assertEqual(w2n.word_to_num("minus three point one four"), -3.14)
        self.assertEqual(w2n.word_to_num("the temperature is minus four"), -4)
        # only a sign word before the number counts
        self.assertEqual(w2n.word_to_num("five negative reviews"), 5)
        self.assertRaises(ValueError, w2n.word_to_num, "minus")

    def test_nonsense_is_rejected(self):
        # these used to return made-up numbers (5, 10, 180, 10000, 201, 120, 25)
        for text in ["one two three", "five five", "ninety ninety",
                     "hundred hundred", "one hundred one hundred",
                     "five four hundred", "five twenty", "zero five",
                     "twenty thirty thousand", "nineteen eighty four"]:
            self.assertRaises(ValueError, w2n.word_to_num, text)
        # still fine
        self.assertEqual(w2n.word_to_num("zero"), 0)
        self.assertEqual(w2n.word_to_num("zero point five"), 0.5)
        self.assertEqual(w2n.word_to_num("a hundred"), 100)
        self.assertEqual(w2n.word_to_num("ninety nine hundred"), 9900)

    def test_punctuation(self):
        # issues #41, #69 and #76
        self.assertEqual(w2n.word_to_num("Twenty three."), 23)
        self.assertEqual(w2n.word_to_num("five thousand, six hundred"), 5600)
        self.assertEqual(w2n.word_to_num("at least five million."), 5000000)
        self.assertEqual(w2n.word_to_num("one hundred, twenty-five!"), 125)
        self.assertEqual(w2n.word_to_num("(forty two)"), 42)
        self.assertEqual(w2n.word_to_num("two point five."), 2.5)
        # a list of numbers is still not one number
        self.assertRaises(ValueError, w2n.word_to_num, "four, seven, twelve, three")

    def test_numerals_with_words(self):
        # issues #3, #22 and #79
        self.assertEqual(w2n.word_to_num("20 million"), 20000000)
        self.assertEqual(w2n.word_to_num("9.7 million"), 9700000)
        self.assertEqual(w2n.word_to_num("4 thousand"), 4000)
        self.assertEqual(w2n.word_to_num("2 hundred"), 200)
        self.assertEqual(w2n.word_to_num("2 hundred and five"), 205)
        self.assertEqual(w2n.word_to_num("1.5 thousand"), 1500)
        self.assertEqual(w2n.word_to_num("1.25 thousand"), 1250)
        self.assertEqual(w2n.word_to_num("1.5 thousand point five"), 1500.5)
        self.assertEqual(w2n.word_to_num("2.5 billion"), 2500000000)
        self.assertEqual(w2n.word_to_num("3 million 2 hundred thousand"), 3200000)
        self.assertEqual(w2n.word_to_num("minus 5 thousand"), -5000)
        self.assertEqual(w2n.word_to_num("1.2345 thousand"), 1234.5)
        self.assertEqual(w2n.word_to_num("Chapter 7, two hundred"), 200)
        self.assertEqual(w2n.word_to_num("-20"), -20)
        self.assertEqual(w2n.word_to_num("2,345"), 2345)
        self.assertEqual(w2n.word_to_num("1,000,000"), 1000000)
        # cases from PRs #51 and #52
        self.assertEqual(w2n.word_to_num("2.3"), 2.3)
        self.assertEqual(w2n.word_to_num("-4.34"), -4.34)
        self.assertEqual(w2n.word_to_num("-1002023049.2369"), -1002023049.2369)
        self.assertEqual(w2n.word_to_num("19."), 19)
        self.assertEqual(w2n.word_to_num("19,"), 19)
        self.assertEqual(w2n.word_to_num("19 ;"), 19)
        self.assertEqual(w2n.word_to_num("1,234.5"), 1234.5)
        self.assertRaises(ValueError, w2n.word_to_num, "1.2.3")
        self.assertRaises(ValueError, w2n.word_to_num, "twenty 5 hundred")
        self.assertRaises(ValueError, w2n.word_to_num, "1.2345 thousand point five")
        self.assertRaises(ValueError, w2n.word_to_num, "2,3,4,5")

    def test_package_level_import(self):
        # issues #49 and #64: "import word2number" then word2number.word_to_num
        import word2number
        self.assertEqual(word2number.word_to_num("forty two"), 42)

    def test_negatives(self):
        self.assertRaises(ValueError, w2n.word_to_num, '112-')
        self.assertRaises(ValueError, w2n.word_to_num, '-')
        self.assertRaises(ValueError, w2n.word_to_num, 'on')
        self.assertRaises(ValueError, w2n.word_to_num, 'million million')
        self.assertRaises(ValueError, w2n.word_to_num, 'three million million')
        self.assertRaises(ValueError, w2n.word_to_num, 'million four million')
        self.assertRaises(ValueError, w2n.word_to_num, 'thousand million')
        self.assertRaises(ValueError, w2n.word_to_num, 'one billion point two million twenty three thousand and forty nine point two three six nine')
        self.assertRaises(ValueError, w2n.word_to_num, 112)

if __name__ == '__main__':
    unittest.main()
