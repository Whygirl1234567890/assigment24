class IntegerToRoman:
    def __init__(self, number):
        """Store the integer value for conversion."""
        self.number = number

    def convert(self):
        """Convert the stored integer to a Roman numeral."""
        num = self.number
        
        # List of tuples (value, symbol)
        roman_map = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
        ]
        
        roman_numeral = ""

        for value, symbol in roman_map:
            while num >= value:
                roman_numeral += symbol
                num -= value

        return roman_numeral

    def __str__(self):
        """String representation of the conversion result."""
        return f"{self.number} → {self.convert()}"


# -------------------------------
# Example Usage (OOP in action)
# -------------------------------

num1 = IntegerToRoman(58)
print(num1)    # Output: 58 → LVIII

num2 = IntegerToRoman(1994)
print(num2)    # Output: 1994 → MCMXCIV

num3 = IntegerToRoman(2024)
print(num3)    # Output: 2024 → MMXXIV
