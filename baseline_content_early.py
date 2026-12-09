# Tranche 1, Book 2: Early math review (Khan Academy, /math/early-math, 120 skills).
# Claim tuple: (statement, basis[, expr[, extra_body]])
#   expr: string evaluated exactly (Fraction/Decimal) -> recorded in the unit
#         computation record; "{r}" in the statement is replaced by the result.
#         A tuple (display, evalexpr) overrides the recorded display string.

COURSE = {
    "book": 2,
    "title": "Early math review",
    "ka": "Khan Academy course 'Early math review' (khanacademy.org/math/early-math), 120 skills, 8 units.",
    "units": [
        {
            "title": "Counting",
            "org": "The course opens with counting: counting objects one by one, counting in order, and the count sequence to 120. The census render collapsed this unit's topic list; the topics below are the distillation's organization of the unit's span.",
            "topics": [
                ("Counting objects", [
                    ("Counting a set of objects means saying the number words in order, one word for each object, and the last word said is the number of objects in the set.", "stipulation"),
                    ("A set of 8 objects counted in any order still counts to {r}.", "verified", "8"),
                    ("Counting 5 objects and then 3 more objects gives {r} objects in all.", "verified", "5 + 3"),
                ]),
                ("Counting in order", [
                    ("The whole numbers count in order 0, 1, 2, 3, 4, 5, and so on; each next number is one more than the number before it.", "stipulation"),
                    ("The number that comes just after 17 when counting is {r}.", "verified", "17 + 1"),
                    ("The number that comes just before 20 when counting is {r}.", "verified", "20 - 1"),
                ]),
                ("Counting by tens", [
                    ("Skip counting by tens runs 10, 20, 30, 40, 50, and so on; each step adds ten.", "stipulation"),
                    ("Counting by tens, the number after 40 is {r}.", "verified", "40 + 10"),
                    ("There are {r} tens in 100.", "verified", "100 // 10"),
                ]),
            ],
        },
        {
            "title": "Addition and subtraction intro",
            "org": "Addition as putting together and adding to; subtraction as taking apart and taking from; small numbers made in different ways; addition and subtraction as inverse operations.",
            "topics": [
                ("What addition means", [
                    ("Addition joins two quantities into one total: the numbers joined are the addends and the total is the sum.", "stipulation"),
                    ("Putting 4 objects with 3 objects gives {r} objects in all.", "verified", "4 + 3"),
                ]),
                ("What subtraction means", [
                    ("Subtraction takes one quantity away from another; the result is the difference.", "stipulation"),
                    ("Taking 2 objects away from 6 objects leaves {r} objects.", "verified", "6 - 2"),
                ]),
                ("Making small numbers", [
                    ("A number can be made by adding two smaller numbers in several ways; these are the number's addition pairs.", "stipulation"),
                    ("5 can be made as 2 + {r}.", "verified", "5 - 2"),
                    ("10 can be made as 6 + {r}.", "verified", "10 - 6"),
                ]),
                ("Relate addition and subtraction", [
                    ("Subtraction is the inverse of addition: a - b = c holds exactly when c + b = a.", "stipulation"),
                    ("Because 6 + 4 = 10, it follows that 10 - 4 = {r}.", "verified", "10 - 4"),
                    ("Because 9 - 5 = 4, it follows that 4 + 5 = {r}.", "verified", "4 + 5"),
                ]),
            ],
        },
        {
            "title": "Place value (tens and hundreds)",
            "org": "Digits hold places: ones, tens, hundreds. A three-digit number is hundreds plus tens plus ones, and comparing three-digit numbers starts at the hundreds place.",
            "topics": [
                ("Tens and hundreds", [
                    ("In a three-digit number the leftmost digit counts hundreds, the next counts tens, and the rightmost counts ones; 10 tens make 100 and 10 ones make 10.", "stipulation"),
                    ("The number 347 is 3 hundreds + 4 tens + {r} ones.", "verified", "347 - 300 - 40"),
                    ("2 hundreds + 5 tens + 9 ones is the number {r}.", "verified", "2*100 + 5*10 + 9"),
                ]),
                ("Comparing three-digit numbers", [
                    ("To compare two three-digit numbers, compare the hundreds digits first; if they tie, compare the tens, then the ones. The symbols <, =, > record less than, equal to, greater than.", "stipulation"),
                    ("512 compared with 489: 512 is the greater number, since {r} hundreds exceed 4 hundreds.", "verified", "512 // 100"),
                    ("305 and 350: 350 is greater, because the tens digits compare as {r} > 0.", "verified", "350 // 10 % 10"),
                ]),
            ],
        },
        {
            "title": "Addition and subtraction within 20",
            "org": "Fluency within 20: adding with ten frames and place-value blocks, making a ten, the meaning of the equal sign, and missing numbers in addition and subtraction sentences.",
            "topics": [
                ("Addition within 20", [
                    ("A sum of two one-digit numbers can be found by making a ten first: 7 + 6 = 7 + 3 + 3, filling the ten and adding what is left.", "stipulation"),
                    ("7 + 6 = {r}.", "verified", "7 + 6"),
                    ("8 + 7 = {r}.", "verified", "8 + 7"),
                    ("5 + 3 + 6 = {r}.", "verified", "5 + 3 + 6"),
                ]),
                ("Subtraction within 20", [
                    ("Subtraction within 20 can be done by counting back, or by thinking of the missing addend: 13 - 5 asks what added to 5 makes 13.", "stipulation"),
                    ("13 - 5 = {r}.", "verified", "13 - 5"),
                    ("17 - 9 = {r}.", "verified", "17 - 9"),
                ]),
                ("The equal sign", [
                    ("The equal sign means the expressions on its two sides have the same value; it does not mean 'the answer comes next'.", "stipulation"),
                    ("5 + 4 and 9 have the same value, so 5 + 4 = 9 is a true sentence, and 9 = {r} is the same fact written the other way.", "verified", "5 + 4"),
                ]),
                ("Missing number within 20", [
                    ("A missing addend is found by subtracting the known addend from the sum; a missing number in a subtraction sentence is found by adding or subtracting the two known numbers, as its place requires.", "stipulation"),
                    ("In the sentence ? + 6 = 14, the missing number is {r}.", "verified", "14 - 6"),
                    ("In the sentence 15 - ? = 9, the missing number is {r}.", "verified", "15 - 9"),
                ]),
            ],
        },
        {
            "title": "Addition and subtraction within 100",
            "org": "Two-digit addition and subtraction, with and without regrouping; adding ones and tens separately; strategies such as making tens and using the number line; word problems, including 'more' and 'fewer' comparisons, and missing-value problems.",
            "topics": [
                ("Adding 1s and 10s", [
                    ("Adding 10 to a two-digit number raises the tens digit by one and leaves the ones digit unchanged.", "stipulation"),
                    ("46 + 10 = {r}.", "verified", "46 + 10"),
                    ("46 + 1 = {r}.", "verified", "46 + 1"),
                ]),
                ("Adding two-digit numbers", [
                    ("Two-digit numbers add place by place: ones with ones, tens with tens; when the ones reach ten, ten ones regroup as one ten.", "stipulation"),
                    ("35 + 24 = {r}.", "verified", "35 + 24"),
                    ("47 + 38 = {r}.", "verified", "47 + 38"),
                    ("53 + 17, making a ten from 53 + 7 and adding the remaining 10, gives {r}.", "verified", "53 + 17"),
                ]),
                ("Subtracting two-digit numbers", [
                    ("Two-digit numbers subtract place by place; when the ones are not enough, one ten regroups as ten ones.", "stipulation"),
                    ("68 - 25 = {r}.", "verified", "68 - 25"),
                    ("82 - 37 = {r}.", "verified", "82 - 37"),
                ]),
                ("Word problems within 100", [
                    ("A word problem within 100 is solved by choosing the operation its story describes: joining or separating quantities is addition or subtraction, and comparing two quantities is subtraction.", "stipulation"),
                    ("A class with 28 students gains 14 more; the class then has {r} students.", "verified", "28 + 14"),
                    ("Of 73 crayons, 29 are used up; {r} crayons remain.", "verified", "73 - 29"),
                ]),
                ("Missing value problems within 100", [
                    ("In a + b = c with one number missing, the missing number is found from the other two: a missing addend by subtracting, a missing starting number by adding.", "stipulation"),
                    ("In the sentence ? - 18 = 45, the missing number is {r}.", "verified", "45 + 18"),
                ]),
            ],
        },
        {
            "title": "Addition and subtraction within 1000",
            "org": "Three-digit addition and subtraction: skip counting by hundreds, breaking apart by place value, adding with groups of ten and a hundred, and choosing strategies.",
            "topics": [
                ("Skip counting by 100s", [
                    ("Skip counting by hundreds runs 100, 200, 300, and so on; each step adds one hundred.", "stipulation"),
                    ("Skip counting by hundreds from 300, the next number is {r}.", "verified", "300 + 100"),
                ]),
                ("Adding two- and three-digit numbers", [
                    ("Three-digit addition breaks apart by place value: hundreds with hundreds, tens with tens, ones with ones, regrouping whenever a place reaches ten.", "stipulation"),
                    ("356 + 247 = {r}.", "verified", "356 + 247"),
                    ("499 + 1, by regrouping through every place, gives {r}.", "verified", "499 + 1"),
                ]),
                ("Subtracting two- and three-digit numbers", [
                    ("Three-digit subtraction breaks apart by place value and regroups a hundred as ten tens, or a ten as ten ones, when a place is not enough.", "stipulation"),
                    ("705 - 268 = {r}.", "verified", "705 - 268"),
                    ("1000 - 1 = {r}.", "verified", "1000 - 1"),
                ]),
            ],
        },
        {
            "title": "Measurement and data",
            "org": "Measuring length in centimeters, meters, inches, and feet; estimating lengths; and reading picture graphs, bar graphs, and line plots. The census render showed the measuring-length topic in full; the remaining topics are the distillation's organization of the unit's span.",
            "topics": [
                ("Measuring length", [
                    ("Length is measured by counting how many unit lengths fit along an object, with no gaps or overlaps; the same object measures to a larger number in a smaller unit.", "stipulation"),
                    ("A length of 3 meters is {r} centimeters.", "verified", ("3 m in cm", "3 * 100")),
                    ("A length of 2 feet is {r} inches.", "verified", ("2 ft in in", "2 * 12")),
                ]),
                ("Estimating length", [
                    ("Estimating a length means comparing the object with a known benchmark length, such as a centimeter (about a fingernail's width) or a meter (about a doorway's width).", "stipulation"),
                    ("A pencil of about 18 cm is closer to {r} cm than to 180 cm.", "verified", "18"),
                ]),
                ("Picture graphs and bar graphs", [
                    ("A picture graph uses one symbol per counted object (or per fixed group); a bar graph uses bar lengths; both are read by counting symbols or reading the bar against its scale.", "stipulation"),
                    ("A picture graph with 4 rows of 3 symbols, one symbol per object, shows {r} objects.", "verified", "4 * 3"),
                ]),
                ("Line plots", [
                    ("A line plot marks each measurement with an X above its place on a number line; the most crowded place is the most common measurement.", "stipulation"),
                    ("A line plot with X marks of counts 2, 5, and 3 records {r} measurements in all.", "verified", "2 + 5 + 3"),
                ]),
            ],
        },
        {
            "title": "Geometry",
            "org": "Recognizing and naming shapes, composing larger shapes from smaller ones, and cutting shapes into equal parts — the seed of fractions. The census render showed the composing topic; the remaining topics are the distillation's organization of the unit's span.",
            "topics": [
                ("Recognizing shapes", [
                    ("A shape is named by its sides and corners: a triangle has 3 sides, a quadrilateral 4, a pentagon 5, and a hexagon 6; a circle has no straight sides.", "stipulation"),
                    ("A hexagon and a triangle together have {r} sides.", "verified", "6 + 3"),
                ]),
                ("Composing shapes", [
                    ("Small shapes compose into larger ones: two right triangles can make a rectangle, and tangram pieces rearrange into many figures without changing total area.", "stipulation"),
                    ("Two triangles, each half of the same square, compose to {r} whole square.", "verified", ("two halves", "Fraction(1,2) + Fraction(1,2)")),
                ]),
                ("Equal parts of shapes", [
                    ("Cutting a shape into 2 equal parts makes halves, into 3 equal parts thirds, and into 4 equal parts fourths (quarters); the parts are equal shares of the whole.", "stipulation"),
                    ("One fourth plus one fourth of the same whole is {r} of the whole.", "verified", ("1/4 + 1/4", "Fraction(1,4) + Fraction(1,4)")),
                ]),
            ],
        },
    ],
}
