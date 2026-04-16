class Calculator:
    def add(self, *args):
        return sum(args)

    def multiply(self, *args):
        result = 1
        for num in args:
            result *= num
        return result

    def average(self, *args):
        return sum(args) / len(args) if args else 0


calc = Calculator()
print(calc.add(1, 2, 3, 4))
print(calc.multiply(2, 3, 4))
print(calc.average(10, 20, 30))
