def parent(num):

    def digitCount():
        return len(str(num))

    def evenDigitCount():
        count = 0
        for d in str(num):
            if int(d) % 2 == 0:
                count += 1
        return count

    def oddDigitCount():
        count = 0
        for d in str(num):
            if int(d) % 2 != 0:
                count += 1
        return count

    return [digitCount(), evenDigitCount(), oddDigitCount()]


# Input
num = 12345
print(parent(num))
