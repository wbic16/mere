# Tranche 1, Book 3: Arithmetic (Khan Academy, /math/arithmetic, 203 skills, 19 units).
# Claim tuple: (statement, basis[, expr[, extra_body]]); see content_early.py.

COURSE = {
    "book": 3,
    "title": "Arithmetic",
    "ka": "Khan Academy course 'Arithmetic' (khanacademy.org/math/arithmetic), 203 skills, 19 units.",
    "units": [
        {
            "title": "Intro to multiplication",
            "org": "Multiplication introduced as equal groups, repeated addition, arrays, and skips on the number line; the commutative property closes the unit.",
            "topics": [
                ("Multiplication as equal groups", [
                    ("Multiplication a x b counts equal groups: a groups of b objects each, and equally b groups of a; its result is the product.", "stipulation"),
                    ("Multiplication as repeated addition: a x b is b added to itself a times, so 4 x 3 = 3 + 3 + 3 + 3.", "stipulation"),
                    ("4 groups of 3 objects hold {r} objects in all.", "verified", "4 * 3"),
                ]),
                ("Multiplication on the number line", [
                    ("On the number line, a x b is a jumps of length b starting from 0, landing at the product.", "stipulation"),
                    ("3 jumps of 4 on the number line land at {r}.", "verified", "3 * 4"),
                ]),
                ("Multiplication with arrays", [
                    ("An array of a rows with b objects in each row holds a x b objects; turning the array on its side swaps rows and columns without changing the count.", "stipulation"),
                    ("An array of 5 rows of 6 holds {r} objects.", "verified", "5 * 6"),
                ]),
                ("Commutative property of multiplication", [
                    ("Commutative property of multiplication: for all whole numbers a and b, a x b = b x a.", "attributed"),
                    ("6 x 4 and 4 x 6 both equal {r}.", "verified", "6 * 4"),
                ]),
            ],
        },
        {
            "title": "1-digit multiplication",
            "org": "The one-digit multiplication facts, grouped by factor: by 0 and 1, by 2 and 4, by 5 and 10, by 3 and 6, and by 7, 8, and 9.",
            "topics": [
                ("Multiply by 0 or 1", [
                    ("Any number multiplied by 0 is 0, and any number multiplied by 1 is itself.", "stipulation"),
                    ("7 x 0 = {r} and 7 x 1 = 7.", "verified", "7 * 0"),
                    ("1 x 9 = {r}.", "verified", "1 * 9"),
                ]),
                ("Multiply by 2 or 4", [
                    ("Multiplying by 2 doubles a number; multiplying by 4 doubles it twice.", "stipulation"),
                    ("2 x 8 = {r}.", "verified", "2 * 8"),
                    ("4 x 7 = {r}.", "verified", "4 * 7"),
                    ("3 x 2 = {r}.", "verified", "3 * 2"),
                ]),
                ("Multiply by 5 or 10", [
                    ("Products with 5 end in 0 or 5; multiplying a whole number by 10 appends a zero, shifting every digit one place left.", "stipulation"),
                    ("5 x 9 = {r}.", "verified", "5 * 9"),
                    ("10 x 6 = {r}.", "verified", "10 * 6"),
                    ("4 x 2 = {r}.", "verified", "4 * 2"),
                ]),
                ("Multiply by 3 or 6", [
                    ("Multiplying by 6 is multiplying by 3 and then doubling.", "stipulation"),
                    ("3 x 7 = {r}.", "verified", "3 * 7"),
                    ("6 x 8 = {r}.", "verified", "6 * 8"),
                ]),
                ("Multiply by 7, 8, or 9", [
                    ("The remaining one-digit facts are anchored by known ones: 8 x 7 is double 4 x 7, and 9 x a is 10 x a minus a.", "stipulation"),
                    ("7 x 8 = {r}.", "verified", "7 * 8"),
                    ("9 x 7 = {r}.", "verified", "9 * 7", "", "LEDGER:A"),
                    ("9 x 9 = {r}.", "verified", "9 * 9"),
                ]),
            ],
        },
        {
            "title": "Intro to division",
            "org": "Division as sharing into equal groups and as the inverse of multiplication; the one-digit division facts, tied to the multiplication table.",
            "topics": [
                ("Divide by 1, 2, or 4", [
                    ("Division a / b asks how many groups of b make a, or how many objects fall in each of b equal groups; dividing by 1 leaves a number unchanged.", "stipulation"),
                    ("12 / 2 = {r}.", "verified", "12 // 2"),
                    ("12 / 4 = {r}.", "verified", "12 // 4"),
                ]),
                ("Divide by 5 or 10", [
                    ("Division facts with 5 and 10 are read back from multiplication by 5 and by 10.", "stipulation"),
                    ("45 / 5 = {r}.", "verified", "45 // 5"),
                    ("70 / 10 = {r}.", "verified", "70 // 10"),
                ]),
                ("Divide by 3 or 6", [
                    ("A division fact and its multiplication fact form one fact family: from 6 x 7 = 42 come 42 / 6 = 7 and 42 / 7 = 6.", "stipulation"),
                    ("42 / 6 = {r}.", "verified", "42 // 6"),
                    ("24 / 3 = {r}.", "verified", "24 // 3"),
                ]),
                ("Divide by 7, 8, or 9", [
                    ("Division by 7, 8, and 9 is checked by multiplying the quotient by the divisor.", "stipulation"),
                    ("56 / 8 = {r}.", "verified", "56 // 8"),
                    ("81 / 9 = {r}.", "verified", "81 // 9"),
                ]),
                ("Multiplication and division word problems", [
                    ("A word problem asking for a total of equal groups is multiplication; one asking for the size or the number of equal groups is division.", "stipulation"),
                    ("36 blueberries shared equally among 6 children give {r} blueberries each.", "verified", "36 // 6"),
                ]),
            ],
        },
        {
            "title": "Understand fractions",
            "org": "Fractions as equal parts of a whole and as points on the number line. The census render showed the number-line topic in full; the introductory topics are the distillation's organization of the unit's span.",
            "topics": [
                ("Fractions intro", [
                    ("A fraction a/b names a parts of a whole cut into b equal parts; a is the numerator and b the denominator, and b is never 0.", "stipulation"),
                    ("One part of a whole cut into 4 equal parts is the fraction {r}.", "verified", ("one of four equal parts", "Fraction(1,4)")),
                    ("A unit fraction has numerator 1: 1/b is one of b equal parts.", "stipulation"),
                ]),
                ("Fractions on the number line", [
                    ("A fraction is a point on the number line: a/b lies a steps of size 1/b from 0, so fractions greater than 1 lie past the mark 1.", "stipulation"),
                    ("The fraction 3/4 lies {r} unit-fraction steps of 1/4 from 0.", "verified", "3"),
                    ("5/4 on the number line is 1 whole and {r} more.", "verified", ("5/4 - 1", "Fraction(5,4) - 1")),
                ]),
                ("Equivalent fractions", [
                    ("Equivalent fractions name the same point on the number line; multiplying a fraction's numerator and denominator by the same nonzero whole number gives an equivalent fraction.", "stipulation"),
                    ("3/4 = 6/8.", "verified", "", "", "LEDGER:B"),
                    ("1/2 and 5/10 are equivalent fractions; 5/10 in lowest terms is {r}.", "verified", ("5/10 in lowest terms", "Fraction(5,10)")),
                ]),
            ],
        },
        {
            "title": "Place value through 1,000,000",
            "org": "Expanded form, regrouping whole numbers, and how multiplying or dividing by 10 moves every digit one place.",
            "topics": [
                ("Numbers in expanded form", [
                    ("Expanded form writes a number as the sum of its place values: each digit times its place.", "stipulation"),
                    ("4,382 in expanded form is 4000 + 300 + 80 + {r}.", "verified", "4382 - 4000 - 300 - 80"),
                    ("700,000 + 20,000 + 5,000 + 300 + 40 + 6 is the number {r}.", "verified", "700000 + 20000 + 5000 + 300 + 40 + 6"),
                ]),
                ("Regroup whole numbers", [
                    ("A whole number regroups by trading ten of one place for one of the next: 675 is 6 hundreds, 7 tens, 5 ones, and equally 67 tens and 5 ones.", "stipulation"),
                    ("675 written as tens and ones is {r} tens and 5 ones.", "verified", "675 // 10"),
                ]),
                ("How 10 relates to place value", [
                    ("Multiplying a whole number by 10 shifts each digit one place to the left (a zero fills the ones place); dividing by 10 shifts each digit one place to the right when the result stays whole.", "stipulation"),
                    ("34 x 10 = {r}.", "verified", "34 * 10"),
                    ("560 / 10 = {r}.", "verified", "560 // 10"),
                    ("10 x 10 = {r}.", "verified", "10 * 10"),
                ]),
            ],
        },
        {
            "title": "Add and subtract through 1,000,000",
            "org": "Adding and subtracting within 1,000 with place-value blocks and regrouping strategies — the standard algorithm in embryo. The census render showed the within-1,000 topics; the unit's span extends the same methods to 1,000,000.",
            "topics": [
                ("Adding within 1,000", [
                    ("Adding 10 or 100 changes only the tens or hundreds digit, unless a place overflows and regroups.", "stipulation"),
                    ("458 + 100 = {r}.", "verified", "458 + 100"),
                    ("458 + 37 = {r}.", "verified", "458 + 37"),
                ]),
                ("Subtracting within 1,000", [
                    ("Subtracting within 1,000 proceeds place by place, regrouping one of a higher place into ten of the next when needed.", "stipulation"),
                    ("913 - 100 = {r}.", "verified", "913 - 100"),
                    ("602 - 357 = {r}.", "verified", "602 - 357"),
                ]),
                ("Adding and subtracting to 1,000,000", [
                    ("The same place-by-place method, with regrouping, adds and subtracts numbers of any size; places line up by value, not by the right edge alone.", "stipulation"),
                    ("456,789 + 123,456 = {r}.", "verified", "456789 + 123456"),
                    ("1,000,000 - 999 = {r}.", "verified", "1000000 - 999"),
                ]),
            ],
        },
        {
            "title": "Multiply 1- and 2-digit numbers",
            "org": "Multi-digit multiplication through place value, area models, and partial products: the distributive property doing the work.",
            "topics": [
                ("Multiplication by 10s, 100s, and 1000s", [
                    ("Multiplying by a multiple of 10 multiplies by the nonzero digit and then by 10 for each trailing zero.", "stipulation"),
                    ("7 x 300 = {r}.", "verified", "7 * 300"),
                    ("4 x 2,000 = {r}.", "verified", "4 * 2000"),
                ]),
                ("Area models and the distributive property", [
                    ("Distributive property: for all numbers a, b, c, a x (b + c) = a x b + a x c; an area model draws it as one rectangle split into two.", "stipulation"),
                    ("6 x 27, split as 6 x 20 + 6 x 7, equals {r}.", "verified", "6 * 20 + 6 * 7"),
                    ("16 x 27, by the area model (10 + 6) x (20 + 7) = 200 + 70 + 120 + 42, equals {r}.", "verified", "16 * 27"),
                ]),
                ("Multiply with partial products", [
                    ("The standard multiplication algorithm records the partial products place by place and adds them; regrouping carries tens into the next place.", "stipulation"),
                    ("234 x 3 = {r}.", "verified", "234 * 3"),
                    ("78 x 65 = {r}.", "verified", "78 * 65"),
                ]),
                ("Multiply by 10s", [
                    ("Two factors that are multiples of 10 multiply by their nonzero digits, with the zeros of both factors appended to the product.", "stipulation"),
                    ("30 x 40 = {r}.", "verified", "30 * 40"),
                ]),
            ],
        },
        {
            "title": "Divide with remainders",
            "org": "Division of multiples of ten, division by place value and area models, and partial quotients; remainders appear when the dividend is not a multiple of the divisor.",
            "topics": [
                ("Divide multiples of 10, 100, and 1,000", [
                    ("Dividing a multiple of 10 by a one-digit number divides the nonzero part and keeps the place: 2,400 / 4 asks how many 4s in 24 hundreds.", "stipulation"),
                    ("2400 / 4 = {r}.", "verified", "2400 // 4"),
                    ("560 / 7, read as 56 tens divided by 7, equals {r}.", "verified", "560 // 7"),
                ]),
                ("Division with place value and area models", [
                    ("Long division shares the dividend place by place from the largest place down; an area model reverses multiplication the same way.", "stipulation"),
                    ("963 / 3 = {r}.", "verified", "963 // 3"),
                ]),
                ("Partial quotients and remainders", [
                    ("Dividing a by b gives a quotient q and a remainder r with a = b x q + r and 0 <= r < b; partial quotients reach q by subtracting easy multiples of b.", "stipulation"),
                    ("100 / 7 gives quotient 14 and remainder {r}.", "verified", "100 - 7 * 14"),
                    ("945 / 5 = {r} with no remainder.", "verified", "945 // 5"),
                ]),
                ("Multi-step word problems", [
                    ("A multi-step problem chains operations: each step's result feeds the next, and the question asked decides the last step.", "stipulation"),
                    ("5 boxes of 24 pencils, with 17 pencils given away, leave {r} pencils.", "verified", "5 * 24 - 17"),
                ]),
            ],
        },
        {
            "title": "Add and subtract fractions (like denominators)",
            "org": "Adding and subtracting fractions and mixed numbers whose denominators agree: add the numerators, keep the denominator. The census render showed the mixed-number topic; the fraction topics before it are the distillation's organization of the unit's span.",
            "topics": [
                ("Decomposing fractions", [
                    ("A fraction decomposes into unit fractions: a/b is a copies of 1/b added together, and equally into any split of the numerator, such as 5/8 = 2/8 + 3/8.", "stipulation"),
                    ("5/8 written as 2/8 + 3/8 checks out: 2/8 + 3/8 = {r}.", "verified", ("2/8 + 3/8", "Fraction(2,8) + Fraction(3,8)")),
                ]),
                ("Adding and subtracting fractions with like denominators", [
                    ("Fractions with the same denominator add and subtract by their numerators alone: a/c + b/c = (a + b)/c and a/c - b/c = (a - b)/c.", "stipulation"),
                    ("3/7 + 2/7 = {r}.", "verified", ("3/7 + 2/7", "Fraction(3,7) + Fraction(2,7)")),
                    ("9/10 - 4/10 = {r}.", "verified", ("9/10 - 4/10", "Fraction(9,10) - Fraction(4,10)")),
                ]),
                ("Adding and subtracting mixed numbers", [
                    ("A mixed number is a whole number plus a fraction; mixed numbers with like denominators add whole parts and fraction parts separately, regrouping when the fraction part passes 1.", "stipulation"),
                    ("2 1/5 + 3 2/5 = {r} as a mixed number's value.", "verified", ("2 1/5 + 3 2/5", "Fraction(11,5) + Fraction(17,5)")),
                    ("5 3/4 - 2 1/4 = {r} as a mixed number's value.", "verified", ("5 3/4 - 2 1/4", "Fraction(23,4) - Fraction(9,4)")),
                ]),
            ],
        },
        {
            "title": "Multiply fractions",
            "org": "Multiplying fractions by whole numbers and by fractions, mixed numbers included, and the area of rectangles with fractional sides.",
            "topics": [
                ("Multiplying fractions and whole numbers", [
                    ("A whole number times a fraction multiplies the numerator: n x (a/b) = (n x a)/b, which the number line shows as n jumps of a/b.", "stipulation"),
                    ("3 x 2/5 = {r}.", "verified", ("3 x 2/5", "3 * Fraction(2,5)")),
                    ("4 x 1/3 = {r}.", "verified", ("4 x 1/3", "4 * Fraction(1,3)")),
                ]),
                ("Multiplying fractions by fractions", [
                    ("Fraction times fraction multiplies numerators and multiplies denominators: (a/b) x (c/d) = (a x c)/(b x d).", "stipulation"),
                    ("2/3 x 3/5 = {r}.", "verified", ("2/3 x 3/5", "Fraction(2,3) * Fraction(3,5)")),
                    ("1/2 x 1/2 = {r}.", "verified", ("1/2 x 1/2", "Fraction(1,2) * Fraction(1,2)")),
                ]),
                ("Multiplying mixed numbers", [
                    ("Mixed numbers multiply by first rewriting each as a single fraction, then multiplying numerators and denominators.", "stipulation"),
                    ("1 1/2 x 2 1/3 = {r}.", "verified", ("1 1/2 x 2 1/3", "Fraction(3,2) * Fraction(7,3)")),
                ]),
                ("Area with fractional side lengths", [
                    ("The area of a rectangle is length times width, fractional sides included; a fractional side tiles the rectangle with fractional unit squares.", "stipulation"),
                    ("A rectangle 3/4 by 2/3 has area {r} square units.", "verified", ("3/4 x 2/3", "Fraction(3,4) * Fraction(2,3)")),
                ]),
            ],
        },
        {
            "title": "Decimals and place value",
            "org": "Decimals as fractions with denominators 10, 100, 1000: decimal place value to thousandths, decimals on the number line, and decimals in expanded form.",
            "topics": [
                ("Decimal fractions", [
                    ("A decimal is a fraction whose denominator is a power of ten, written by place value: 0.1 is 1/10, 0.01 is 1/100, 0.001 is 1/1000.", "stipulation"),
                    ("The decimal 2.35 is the fraction {r} in lowest terms.", "verified", ("2.35 as a fraction", "Fraction(235,100)")),
                    ("A decimal greater than 1 such as 1.7 is 1 and {r} tenths.", "verified", ("1.7 - 1 in tenths", "Fraction(7,10)")),
                ]),
                ("Writing fractions as decimals", [
                    ("A fraction with denominator 10 or 100 rewrites directly as a decimal by place value.", "stipulation"),
                    ("37/100 written as a decimal is {r}.", "verified", ("37/100 as decimal", "Decimal(37) / Decimal(100)")),
                    ("3/10 written as a decimal is {r}.", "verified", ("3/10 as decimal", "Decimal(3) / Decimal(10)")),
                ]),
                ("Decimals on the number line and in expanded form", [
                    ("Decimals sit on the number line by their place value; expanded form splits a decimal into its whole and decimal place values.", "stipulation"),
                    ("4.207 in expanded form is 4 + 0.2 + 0 + {r}.", "verified", ("thousandths part of 4.207", "Decimal('0.007')")),
                    ("Between 0.3 and 0.4 on the number line lies 0.35, and 0.35 - 0.3 = {r}.", "verified", ("0.35 - 0.3", "Decimal('0.35') - Decimal('0.3')")),
                ]),
            ],
        },
        {
            "title": "Add and subtract decimals",
            "org": "Decimal addition and subtraction by lining up the decimal points — place with place — with estimation first to check reasonableness.",
            "topics": [
                ("Adding decimals", [
                    ("Decimals add place by place with decimal points aligned, exactly as whole numbers add; an estimate first bounds the answer.", "stipulation"),
                    ("2.5 + 1.25 = {r}.", "verified", ("2.5 + 1.25", "Decimal('2.5') + Decimal('1.25')")),
                    ("9.9 + 0.2, regrouping across the point, equals {r}.", "verified", ("9.9 + 0.2", "Decimal('9.9') + Decimal('0.2')")),
                ]),
                ("Subtracting decimals", [
                    ("Decimals subtract place by place with decimal points aligned, annexing zeros so both numbers show the same places.", "stipulation"),
                    ("5.7 - 2.35 = {r}.", "verified", ("5.7 - 2.35", "Decimal('5.7') - Decimal('2.35')")),
                    ("10 - 0.75 = {r}.", "verified", ("10 - 0.75", "Decimal(10) - Decimal('0.75')")),
                ]),
            ],
        },
        {
            "title": "Add and subtract fractions (different denominators)",
            "org": "Unlike denominators are made alike through equivalent fractions — denominators of 10 and 100 first, then any common denominator — before numerators add or subtract.",
            "topics": [
                ("Fractions with denominators of 10 and 100", [
                    ("Tenths rewrite as hundredths by multiplying numerator and denominator by 10, after which tenths and hundredths add directly.", "stipulation"),
                    ("7/10 + 13/100 = {r}.", "verified", ("7/10 + 13/100", "Fraction(7,10) + Fraction(13,100)")),
                    ("3/10 decomposed as hundredths is {r} hundredths.", "verified", ("3/10 in hundredths", "Fraction(3,10) * 100")),
                ]),
                ("Adding and subtracting fractions with unlike denominators", [
                    ("To add or subtract fractions with unlike denominators, rewrite both over a common denominator — the product of the denominators always works — then combine numerators.", "stipulation"),
                    ("5/6 + 1/4 = {r}.", "verified", ("5/6 + 1/4", "Fraction(5,6) + Fraction(1,4)")),
                    ("3/4 - 5/8 = {r}.", "verified", ("3/4 - 5/8", "Fraction(3,4) - Fraction(5,8)")),
                    ("1/2 + 1/3 + 1/6 = {r}.", "verified", ("1/2 + 1/3 + 1/6", "Fraction(1,2) + Fraction(1,3) + Fraction(1,6)")),
                ]),
                ("Mixed numbers with unlike denominators", [
                    ("Mixed numbers with unlike denominators add or subtract after the fraction parts are rewritten over a common denominator, regrouping between whole and fraction parts as needed.", "stipulation"),
                    ("19 3/18 + 18 2/3 = {r} as a single fraction.", "verified", ("19 3/18 + 18 2/3", "Fraction(345,18) + Fraction(56,3)")),
                    ("7 6/9 - 3 2/5 = {r} as a single fraction.", "verified", ("7 6/9 - 3 2/5", "Fraction(69,9) - Fraction(17,5)")),
                ]),
            ],
        },
        {
            "title": "Multiply and divide multi-digit numbers",
            "org": "Strategies for multiplying and dividing with multiples of ten: factor out the tens, work with the nonzero digits, and restore the places.",
            "topics": [
                ("Multiply with multiples of 10, 100, and 1,000", [
                    ("Multiplying multiples of ten factors out the tens: 30 x 400 = 3 x 4 with two factors of 10 restored, that is, times 1000 in all.", "stipulation"),
                    ("30 x 400 = {r}.", "verified", "30 * 400"),
                    ("600 x 50 = {r}.", "verified", "600 * 50"),
                ]),
                ("Divide with multiples of 10, 100, and 1,000", [
                    ("Dividing multiples of ten cancels shared factors of ten first: 4,800 / 60 is 480 / 6 with the tens cancelled.", "stipulation"),
                    ("4800 / 60 = {r}.", "verified", "4800 // 60"),
                    ("9000 / 300 = {r}.", "verified", "9000 // 300"),
                ]),
            ],
        },
        {
            "title": "Divide fractions",
            "org": "Fraction division: unit fractions divided by whole numbers, then fractions by fractions through reciprocals — multiply by the reciprocal.",
            "topics": [
                ("Dividing unit fractions by whole numbers", [
                    ("Dividing a unit fraction by a whole number shares each part again: (1/b) / n = 1/(b x n).", "stipulation"),
                    ("(1/3) / 4 = {r}.", "verified", ("(1/3) / 4", "Fraction(1,3) / 4")),
                    ("(1/5) / 2 = {r}.", "verified", ("(1/5) / 2", "Fraction(1,5) / 2")),
                ]),
                ("Dividing fractions by fractions", [
                    ("The reciprocal of a/b is b/a; dividing by a fraction multiplies by its reciprocal: (a/b) / (c/d) = (a/b) x (d/c).", "stipulation"),
                    ("2/5 / 7/3 = {r}.", "verified", ("2/5 / 7/3", "Fraction(2,5) / Fraction(7,3)")),
                    ("3/5 / 1/2 = {r}.", "verified", ("3/5 / 1/2", "Fraction(3,5) / Fraction(1,2)")),
                    ("4 / 2/3 = {r}.", "verified", ("4 / 2/3", "4 / Fraction(2,3)")),
                ]),
                ("Dividing mixed numbers", [
                    ("Mixed numbers divide by rewriting each as a single fraction and multiplying by the reciprocal of the divisor.", "stipulation"),
                    ("2 1/2 / 1 1/4 = {r}.", "verified", ("2 1/2 / 1 1/4", "Fraction(5,2) / Fraction(5,4)")),
                ]),
            ],
        },
        {
            "title": "Multiply and divide decimals",
            "org": "Decimal multiplication and division: multiply as whole numbers and place the point by the factors' decimal places; divide by clearing the divisor's decimal.",
            "topics": [
                ("Multiplying decimals and whole numbers", [
                    ("A decimal times a whole number multiplies as whole numbers do, with the decimal point placed by the decimal factor's places.", "stipulation"),
                    ("2.5 x 4 = {r}.", "verified", ("2.5 x 4", "Decimal('2.5') * 4")),
                    ("0.6 x 7 = {r}.", "verified", ("0.6 x 7", "Decimal('0.6') * 7")),
                ]),
                ("Multiplying decimals by decimals", [
                    ("Decimal times decimal: multiply the whole-number values, then place the point so the product carries the sum of the factors' decimal places.", "stipulation"),
                    ("1.2 x 0.3 = {r}.", "verified", ("1.2 x 0.3", "Decimal('1.2') * Decimal('0.3')")),
                ]),
                ("Divide whole numbers to get a decimal quotient", [
                    ("A whole-number division that does not come out even continues past the point by annexing zeros: the quotient is a decimal.", "stipulation"),
                    ("5 / 2 = {r}.", "verified", ("5 / 2 as decimal", "Decimal(5) / Decimal(2)")),
                    ("78 / 12 = {r}.", "verified", ("78 / 12 as decimal", "Decimal(78) / Decimal(12)")),
                ]),
                ("Divide decimals", [
                    ("Dividing by a decimal first multiplies divisor and dividend by the power of ten that makes the divisor whole; the quotient is unchanged.", "stipulation"),
                    ("4.5 / 3 = {r}.", "verified", ("4.5 / 3", "Decimal('4.5') / 3")),
                    ("6 / 0.5 = {r}.", "verified", ("6 / 0.5", "Decimal(6) / Decimal('0.5')")),
                ]),
            ],
        },
        {
            "title": "Exponents and powers of ten",
            "org": "Exponents as repeated multiplication, powers of ten moving the decimal point, and the order of operations that ties the course together.",
            "topics": [
                ("Multiplying and dividing by powers of ten", [
                    ("Multiplying a number by 10^k moves its decimal point k places right; dividing by 10^k moves it k places left.", "stipulation"),
                    ("100 x 10 = {r}.", "verified", "100 * 10"),
                    ("3.7 x 100 = {r}.", "verified", ("3.7 x 100", "Decimal('3.7') * 100")),
                    ("450 / 100 = {r}.", "verified", ("450 / 100", "Decimal(450) / Decimal(100)")),
                ]),
                ("Exponents", [
                    ("An exponent counts repeated multiplication: a^n is a multiplied by itself n times, and 10^3 names three factors of 10.", "stipulation"),
                    ("10^3 = {r}.", "verified", "10**3", "", "LEDGER:C"),
                    ("2^5 = {r}.", "verified", "2**5"),
                ]),
                ("Order of operations with exponents", [
                    ("Order of operations (convention): parentheses first, then exponents, then multiplication and division left to right, then addition and subtraction left to right.", "stipulation"),
                    ("Under the order of operations, 2 + 3 x 4 = {r}.", "verified", "2 + 3 * 4"),
                    ("Under the order of operations, (2 + 3) x 4 = {r}.", "verified", "(2 + 3) * 4"),
                    ("Under the order of operations, 10 - 2^3 = {r}.", "verified", "10 - 2**3"),
                ]),
            ],
        },
        {
            "title": "Add and subtract negative numbers",
            "org": "Negative numbers enter: the negative sign as opposite, negative fractions and decimals on the number line, and adding and subtracting signed fractions.",
            "topics": [
                ("Negative symbol as opposite", [
                    ("The negative sign names the opposite: -a is the number the same distance from 0 as a, on the other side; the opposite of a negative number is positive.", "stipulation"),
                    ("The opposite of -7 is {r}.", "verified", "-(-7)"),
                    ("A number plus its opposite is {r}.", "verified", "5 + (-5)"),
                ]),
                ("Negative decimals and fractions on the number line", [
                    ("Negative fractions and decimals sit on the number line left of 0, ordered as their positive mirrors are ordered right of 0, reversed.", "stipulation"),
                    ("-1/2 + 1/2 = {r}.", "verified", ("-1/2 + 1/2", "Fraction(-1,2) + Fraction(1,2)")),
                ]),
                ("Adding and subtracting negative fractions", [
                    ("Adding a negative fraction moves left on the number line; subtracting a negative is adding its opposite.", "stipulation"),
                    ("-3/4 + 1/2 = {r}.", "verified", ("-3/4 + 1/2", "Fraction(-3,4) + Fraction(1,2)")),
                    ("1/3 - (-2/3) = {r}.", "verified", ("1/3 - (-2/3)", "Fraction(1,3) - Fraction(-2,3)")),
                ]),
            ],
        },
        {
            "title": "Multiply and divide negative numbers",
            "org": "Sign rules for multiplication and division, negative signs in fractions, and one-step equations with negative rational numbers.",
            "topics": [
                ("Multiply and divide integers", [
                    ("Sign rules: a positive times a negative is negative; a negative times a negative is positive; division follows the same sign rules.", "stipulation"),
                    ("-4 x 5 = {r}.", "verified", "-4 * 5"),
                    ("-4 x -5 = {r}.", "verified", "-4 * -5"),
                    ("-24 / 6 = {r}.", "verified", "-24 // 6"),
                    ("-24 / -6 = {r}.", "verified", "(-24) // (-6)"),
                ]),
                ("Negative signs in fractions", [
                    ("A negative sign on a fraction may sit on the numerator, the denominator, or the whole fraction with the same value: -(a/b) = (-a)/b = a/(-b).", "stipulation"),
                    ("(-3)/4 and 3/(-4) both equal {r}.", "verified", ("(-3)/4", "Fraction(-3,4)")),
                ]),
                ("One-step equations with negative rational numbers", [
                    ("A one-step equation with a negative coefficient solves by the inverse operation, sign rules included: from -3x = 12, dividing both sides by -3 gives the solution.", "stipulation"),
                    ("The solution of -3x = 12 is x = {r}.", "verified", "12 // -3"),
                ]),
            ],
        },
    ],
}
