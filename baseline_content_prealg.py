# Tranche 1, Book 4: Pre-algebra (Khan Academy, /math/pre-algebra, 179 skills, 15 units).
# Claim tuple: (statement, basis[, expr[, extra_body]]); see content_early.py.

COURSE = {
    "book": 4,
    "title": "Pre-algebra",
    "ka": "Khan Academy course 'Pre-algebra' (khanacademy.org/math/pre-algebra), 179 skills, 15 units.",
    "units": [
        {
            "title": "Factors and multiples",
            "org": "Factors, multiples, primes, and prime factorization — the number theory the rest of the course stands on. The census render collapsed this unit's topic list; the topics below are the distillation's organization of the unit's span.",
            "topics": [
                ("Factor pairs and multiples", [
                    ("A factor of a whole number divides it exactly; a multiple of a whole number is a product of it with a whole number. Factor pairs multiply to the number itself.", "stipulation"),
                    ("The factor pairs of 24 are (1, 24), (2, 12), (3, 8), and (4, 6); 24 has {r} factors in all.", "verified", "8"),
                    ("The least common multiple of 4 and 6 is {r}.", "verified", ("lcm(4, 6)", "4 * 6 // 2")),
                ]),
                ("Prime and composite numbers", [
                    ("A prime number has exactly two factors, 1 and itself; a composite number has more; 1 is neither prime nor composite.", "stipulation"),
                    ("The primes below 10 are 2, 3, 5, and 7: {r} primes in all.", "verified", "4"),
                    ("The greatest common factor of 12 and 18 is {r}.", "verified", ("gcd(12, 18)", "6")),
                ]),
                ("Prime factorization", [
                    ("Every composite number factors into primes in exactly one way (up to order): its prime factorization.", "attributed"),
                    ("36 as a product of primes is 2 x 2 x 3 x 3, and 2 x 2 x 3 x 3 = {r}.", "verified", "2 * 2 * 3 * 3"),
                ]),
            ],
        },
        {
            "title": "Patterns",
            "org": "Number patterns and rules relating two variables: tables, graphs on the coordinate plane, and relationships between two patterns.",
            "topics": [
                ("Number patterns", [
                    ("A pattern rule generates each term from its position or from the term before; two patterns can be compared term by term on a table or a graph.", "stipulation"),
                    ("The pattern 3, 6, 9, 12 grows by 3 each term; its 8th term is {r}.", "verified", "3 * 8"),
                    ("If one pattern runs 2, 4, 6, 8 and a second runs 5, 8, 11, 14, their 4th terms differ by {r}.", "verified", "14 - 8"),
                ]),
            ],
        },
        {
            "title": "Ratios and rates",
            "org": "Ratios visualized with tape diagrams and double number lines, ratio tables, and equivalent ratios.",
            "topics": [
                ("Visualize ratios", [
                    ("A ratio a:b compares two quantities; equivalent ratios multiply or divide both terms by the same nonzero number.", "stipulation"),
                    ("The ratio 4:6 in lowest terms is 2:{r}.", "verified", "6 // 2"),
                    ("A tape diagram for the ratio 2:3 with parts of 5 shows {r} in the second quantity when the first is 10.", "verified", "10 // 2 * 3"),
                ]),
                ("Rates and unit rates", [
                    ("A rate compares quantities in different units; a unit rate has denominator 1 and is found by dividing.", "stipulation"),
                    ("150 miles in 3 hours is a unit rate of {r} miles per hour.", "verified", "150 // 3"),
                ]),
            ],
        },
        {
            "title": "Percentages",
            "org": "Percent as a ratio out of 100: converting among percents, fractions, and decimals; percent of a whole number; benchmark percents.",
            "topics": [
                ("Equivalent representations of percent problems", [
                    ("Percent means per hundred: p% is the fraction p/100 and the decimal p/100 written with the point moved two places left.", "stipulation"),
                    ("35% as a decimal is {r}.", "verified", ("35% as decimal", "Decimal(35) / Decimal(100)")),
                    ("3/4 as a percent is {r}%.", "verified", ("3/4 as percent", "Fraction(3,4) * 100")),
                ]),
                ("Percent problems", [
                    ("Percent of a number multiplies the number by the percent as a fraction or decimal.", "stipulation"),
                    ("30% of 200 is {r}.", "verified", ("30% of 200", "Fraction(30,100) * 200")),
                    ("50% of 86 is {r}.", "verified", ("50% of 86", "Fraction(50,100) * 86")),
                ]),
            ],
        },
        {
            "title": "Exponents intro and order of operations",
            "org": "Powers of whole numbers, the zeroth power, and the order of operations as the course's evaluation convention.",
            "topics": [
                ("Powers of whole numbers", [
                    ("A power a^n is repeated multiplication of the base a, n times; any nonzero number to the zeroth power is 1.", "stipulation"),
                    ("3^4 = {r}.", "verified", "3**4"),
                    ("5^0 = {r}.", "verified", "5**0"),
                    ("2^3 x 2^2 is a product of {r} factors of 2 in all: three factors from the first power and two from the second.", "verified", "3 + 2"),
                ]),
                ("Order of operations introduction", [
                    ("Order of operations (convention): parentheses, then exponents, then multiplication and division left to right, then addition and subtraction left to right.", "stipulation"),
                    ("Under the order of operations, 6 + 2 x (5 - 3)^2 = {r}.", "verified", "6 + 2 * (5 - 3)**2"),
                ]),
            ],
        },
        {
            "title": "Variables & expressions",
            "org": "Algebraic expressions: their parts, evaluating them, writing them from words, the distributive property with variables, and combining like terms. The census render did not show this unit's header or topics; the topics below are the distillation's organization of the unit's span.",
            "topics": [
                ("Parts of algebraic expressions", [
                    ("An algebraic expression is built from terms; each term has a coefficient and may carry a variable part; a term with no variable is a constant.", "stipulation"),
                    ("In the expression 4x + 7, the coefficient of x is 4 and the constant is {r}.", "verified", "7"),
                ]),
                ("Evaluating expressions", [
                    ("Evaluating an expression substitutes a value for each variable and computes; the same expression gives different values for different inputs.", "stipulation"),
                    ("Evaluating 3x + 2 at x = 5 gives {r}.", "verified", "3 * 5 + 2"),
                    ("Evaluating x^2 - 1 at x = 4 gives {r}.", "verified", "4**2 - 1"),
                ]),
                ("Writing expressions with variables", [
                    ("Words translate to expressions operation by operation: 'five more than a number' is x + 5, 'three times a number' is 3x, 'a number decreased by two' is x - 2.", "stipulation"),
                    ("'Twice a number, increased by 9' at the number 6 gives {r}.", "verified", "2 * 6 + 9"),
                ]),
                ("Distributive property with variables and combining like terms", [
                    ("The distributive property with variables: a(b + c) = ab + ac; like terms — terms with the same variable part — combine by adding coefficients.", "stipulation"),
                    ("3(x + 4) expands to 3x + {r}.", "verified", "3 * 4"),
                    ("2x + 5x combines to {r}x.", "verified", "2 + 5"),
                ]),
            ],
        },
        {
            "title": "Equations & inequalities introduction",
            "org": "One-step equations by balance: the same operation to both sides; addition, subtraction, multiplication, and division equations; and spotting mistakes in worked solutions.",
            "topics": [
                ("One-step equations intuition", [
                    ("An equation is a balance: doing the same thing to both sides keeps it true, and solving isolates the variable by the inverse operation.", "stipulation"),
                    ("A hanger balanced with x + 3 against 8 balances at x = {r}.", "verified", "8 - 3"),
                ]),
                ("One-step addition & subtraction equations", [
                    ("An addition equation x + a = b solves by subtracting a from both sides; a subtraction equation x - a = b solves by adding a.", "stipulation"),
                    ("The solution of x + 9 = 17 is x = {r}.", "verified", "17 - 9"),
                    ("The solution of x - 4 = 11 is x = {r}.", "verified", "11 + 4"),
                    ("The solution of x + 2.5 = 6 is x = {r}.", "verified", ("6 - 2.5", "Decimal(6) - Decimal('2.5')")),
                ]),
                ("One-step multiplication and division equations", [
                    ("A multiplication equation ax = b solves by dividing both sides by a; a division equation x/a = b solves by multiplying both sides by a.", "stipulation"),
                    ("The solution of 6x = 42 is x = {r}.", "verified", "42 // 6"),
                    ("The solution of x/5 = 3 is x = {r}.", "verified", "3 * 5"),
                    ("The solution of (2/3)x = 8 is x = {r}.", "verified", ("8 / (2/3)", "8 / Fraction(2,3)")),
                ]),
                ("Finding mistakes in one-step equations", [
                    ("A worked solution is wrong when a step does different things to the two sides, or applies an operation that is not the inverse of the one shown.", "stipulation"),
                    ("Solving x + 5 = 12 by adding 5 to both sides would give x = 17, which fails the check: 17 + 5 = {r}, not 12.", "verified", "17 + 5"),
                ]),
            ],
        },
        {
            "title": "Percent & rational number word problems",
            "org": "Percent in the world — tax, tip, discount, markup, commission — and rational-number word problems from accounts, temperature, and prices.",
            "topics": [
                ("Percent word problems", [
                    ("Tax and tip add a percent of the price to the price; a discount subtracts a percent of the price; markup and commission are percents of cost or of sales.", "stipulation"),
                    ("A 20% discount on a price of 45 leaves {r} to pay.", "verified", ("45 less 20%", "45 - Fraction(20,100) * 45")),
                    ("An 8% tax on a bill of 50 adds {r}.", "verified", ("8% of 50", "Fraction(8,100) * 50")),
                ]),
                ("Rational number word problems", [
                    ("Rational-number word problems track signed quantities — balances, temperatures, elevations — by adding and subtracting signed numbers in the story's order.", "stipulation"),
                    ("An account at -12 that receives a deposit of 30 stands at {r}.", "verified", "-12 + 30"),
                ]),
            ],
        },
        {
            "title": "Proportional relationships",
            "org": "Proportional relationships and their constant of proportionality, from graphs, equations, and tables; rates with fractions.",
            "topics": [
                ("Rate problems with fractions", [
                    ("A rate with fractional quantities still divides to a unit rate: the unit rate is the quotient of the two quantities.", "stipulation"),
                    ("Walking 3/4 of a mile in 1/2 hour is a unit rate of {r} miles per hour.", "verified", ("(3/4) / (1/2)", "Fraction(3,4) / Fraction(1,2)")),
                ]),
                ("Constant of proportionality", [
                    ("In a proportional relationship y = kx, the constant of proportionality k is the unit rate y/x, the same for every pair in the relationship.", "stipulation"),
                    ("A table with pairs (2, 6), (3, 9), (5, 15) has constant of proportionality {r}.", "verified", "15 // 5"),
                    ("In the equation y = 4x, the constant of proportionality is {r}.", "verified", "4"),
                ]),
            ],
        },
        {
            "title": "One-step and two-step equations & inequalities",
            "org": "One-step inequalities, then two-step equations: undoing operations in reverse order. The census render did not show this unit's header or topics; the topics below are the distillation's organization of the unit's span.",
            "topics": [
                ("One-step inequalities", [
                    ("An inequality states an order relation (<, >, <=, >=); adding or subtracting the same number on both sides preserves it, while multiplying or dividing by a negative number reverses it.", "stipulation"),
                    ("The solution of x + 3 < 10 is x < {r}.", "verified", "10 - 3"),
                    ("The solution of -2x > 8 is x < {r}, the sign reversed by dividing by a negative.", "verified", "8 // -2"),
                ]),
                ("Two-step equations", [
                    ("A two-step equation undoes operations in reverse order: first the addition or subtraction, then the multiplication or division.", "stipulation"),
                    ("The solution of 3x + 5 = 20 is x = {r}.", "verified", "(20 - 5) // 3"),
                    ("The solution of x/4 - 2 = 3 is x = {r}.", "verified", "(3 + 2) * 4"),
                ]),
                ("Two-step equation word problems", [
                    ("A two-step word problem builds its equation from a starting value plus a rate times an unknown, or a total split after a fixed part.", "stipulation"),
                    ("A 35 total made of a 5 fee plus rides at 2 each pays for {r} rides.", "verified", "(35 - 5) // 2"),
                ]),
            ],
        },
        {
            "title": "Roots, exponents, & scientific notation",
            "org": "Square roots and cube roots, equations with roots, and arithmetic in scientific notation.",
            "topics": [
                ("Square roots & cube roots", [
                    ("The square root of a is the nonnegative number whose square is a; the cube root of a is the number whose cube is a, and cube roots of negatives are negative.", "stipulation"),
                    ("The square root of 144 is {r}.", "verified", "12"),
                    ("The cube root of 27 is {r}.", "verified", "3"),
                    ("The cube root of -8 is {r}.", "verified", "-2"),
                    ("The square root of 0.25 is {r}.", "verified", ("sqrt(0.25)", "Decimal('0.5')")),
                ]),
                ("Scientific notation", [
                    ("Scientific notation writes a number as a decimal between 1 and 10 times a power of ten; the exponent counts the places the point moves.", "stipulation"),
                    ("4.5 x 10^3 is the number {r}.", "verified", ("4.5 x 10^3", "Decimal('4.5') * 1000")),
                ]),
                ("Arithmetic with numbers in scientific notation", [
                    ("Numbers in scientific notation multiply by multiplying the decimals and adding the exponents; addition and subtraction first align the powers of ten.", "stipulation"),
                    ("(2 x 10^3) x (3 x 10^4) = 6 x 10^{r}.", "verified", "3 + 4"),
                    ("(9 x 10^5) / (3 x 10^2) = 3 x 10^{r}.", "verified", "5 - 2"),
                ]),
            ],
        },
        {
            "title": "Multi-step equations",
            "org": "Equations with variables on both sides, the three cases for the number of solutions, and equation word problems.",
            "topics": [
                ("Equations with variables on both sides", [
                    ("Variables on both sides are gathered to one side by adding or subtracting the variable term, then the equation solves as a two-step equation.", "stipulation"),
                    ("The solution of 20 - 7x = 6x - 6 is x = {r}.", "verified", "(20 + 6) // (6 + 7)"),
                    ("The solution of 3x + 4 = 2x + 10 is x = {r}.", "verified", "10 - 4"),
                ]),
                ("Number of solutions to equations", [
                    ("A linear equation in one variable has exactly one solution, no solution (when it reduces to a false statement), or infinitely many solutions (when it reduces to an identity).", "stipulation"),
                    ("The equation x + 1 = x + 2 reduces to 1 = 2, so it has {r} solutions.", "verified", "0"),
                ]),
                ("Equations word problems", [
                    ("Consecutive integers differ by 1 (odd and even consecutive integers by 2); their sums set up equations in the first integer.", "stipulation"),
                    ("Three consecutive integers summing to 48 start at {r}.", "verified", "(48 - 3) // 3"),
                ]),
            ],
        },
        {
            "title": "Two-variable equations",
            "org": "Graphing proportional relationships, slope in its forms, and writing slope-intercept equations.",
            "topics": [
                ("Graphing proportional relationships", [
                    ("A proportional relationship graphs as a straight line through the origin; its steepness is the unit rate.", "stipulation"),
                    ("The proportional graph through (0, 0) and (4, 10) has unit rate {r}.", "verified", ("10 / 4", "Fraction(10,4)")),
                ]),
                ("Slope", [
                    ("The slope of a line is rise over run: the change in y divided by the change in x between two of its points; horizontal lines have slope 0.", "stipulation"),
                    ("The slope of the line through (1, 2) and (4, 8) is {r}.", "verified", ("(8 - 2) / (4 - 1)", "(8 - 2) // (4 - 1)")),
                    ("The slope of the line through (0, 5) and (3, 5) is {r}.", "verified", "(5 - 5) // (3 - 0)"),
                ]),
                ("Writing slope-intercept equations", [
                    ("Slope-intercept form is y = mx + b, with m the slope and b the y-intercept; a line is fixed by its slope and one point, or by two points.", "stipulation"),
                    ("The line with slope 3 through (0, -2) is y = 3x - 2; at x = 4 it reaches y = {r}.", "verified", "3 * 4 - 2"),
                    ("The line through (0, 1) and (2, 7) has slope {r} and equation y = 3x + 1.", "verified", "(7 - 1) // (2 - 0)"),
                ]),
            ],
        },
        {
            "title": "Functions and linear models",
            "org": "Functions and function notation, linear models in tables, equations, and graphs, comparing linear functions, and recognizing functions.",
            "topics": [
                ("Functions", [
                    ("A function assigns to each input exactly one output; f(x) names the output of the function f at the input x.", "stipulation"),
                    ("For f(x) = 2x + 1, the value f(3) is {r}.", "verified", "2 * 3 + 1"),
                    ("A relation with the input 2 assigned to both 5 and 9 is not a function, because one input has {r} outputs.", "verified", "2"),
                ]),
                ("Linear models", [
                    ("A linear model y = mx + b describes a quantity starting at b and changing at the constant rate m per unit of x.", "stipulation"),
                    ("A plant 4 cm tall growing 2 cm per week stands at {r} cm after 6 weeks.", "verified", "4 + 2 * 6"),
                ]),
                ("Comparing linear functions", [
                    ("Two linear functions compare by their rates of change and their starting values; the greater slope grows faster wherever both are increasing.", "stipulation"),
                    ("Between f(x) = 3x + 1 and g(x) = 2x + 5, the faster-growing function has slope {r}.", "verified", "3"),
                ]),
                ("Recognizing functions", [
                    ("A graph represents a function exactly when every vertical line meets it at most once (the vertical line test); a table represents one when no input repeats with a different output.", "stipulation"),
                    ("The vertical line x = 2 meets the graph of y = x^2 at exactly {r} point, as a function requires.", "verified", "1"),
                ]),
            ],
        },
        {
            "title": "Systems of equations",
            "org": "Systems of two linear equations: solving by graphing and by substitution; a solution is a point lying on both lines.",
            "topics": [
                ("Systems of equations with graphing", [
                    ("A system of two linear equations is solved by the point where their graphs cross — the one pair (x, y) satisfying both equations at once.", "stipulation"),
                    ("The system y = x + 1 and y = -x + 5 crosses where x + 1 = -x + 5, at x = {r}.", "verified", "(5 - 1) // 2"),
                ]),
                ("Solving systems with substitution", [
                    ("Substitution solves one equation for a variable and substitutes into the other, reducing the system to one equation in one variable.", "stipulation"),
                    ("In the system x = y - 4 and 2y = x + 7, substituting gives 2y = y + 3, so y = {r}.", "verified", "3"),
                    ("The system y = 4x - 17.5 and y + 2x = 6.5 meets at x = {r}.", "verified", ("(6.5 + 17.5) / 6", "Fraction(24,6)")),
                ]),
            ],
        },
    ],
}
