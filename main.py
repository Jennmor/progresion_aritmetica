from series import ValidadorSeries

def main():

    serie_1 = [2,4,6,8,10]
    serie_2 = [1,2,4,8,16]
    serie_3 = [10,7,4,1,-2]

    validador1 = ValidadorSeries(serie_1)
    validador2 = ValidadorSeries(serie_2)
    validador3 = ValidadorSeries(serie_3)

    print(validador1.validar_progresion())
    print()
    print(validador2.validar_progresion())
    print()
    print(validador3.validar_progresion())


if __name__ == "__main__":
    main()