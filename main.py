NUMERO = 1000
CONTADOR = 1

while CONTADOR <= NUMERO:
    if CONTADOR % 3 == 0 and CONTADOR % 5 == 0:
        print("Fizzbuzz")
    elif CONTADOR % 3 == 0:
        print("Fizz")
    elif CONTADOR % 5 == 0:
        print("Buzz")
    else:
        print(CONTADOR)

    CONTADOR += 1