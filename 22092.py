def problema1():
    key_value = {
        2: '56',
        1: '2',
        4: '12',
        5: '24',
        6: '18',
        3: '323'
    }

    valori = []
    for key in key_value:
        valori.append(int(key_value[key]))

    valori.sort()

    for v in valori:
        print(v, end=" ")
    print()


def problema2():
    key_value = {
        2: '56',
        1: '2',
        4: '12',
        5: '24',
        6: '18',
        3: '323'
    }

    elemente = []
    for key in key_value:
        elemente.append((key, int(key_value[key])))

    elemente.sort(key=lambda x: (x[1], x[0]))

    print(elemente)


def main():
    problema1()
    problema2()


main()
