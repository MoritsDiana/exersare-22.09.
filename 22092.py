def citeste_lista_int():
    n = int(input('Nr. de elemente (int) = '))
    lista_int = []
    for i in range(n):
        elem = int(input(f'Elementul {i} este: '))
        lista_int.append(elem)
    return lista_int

def citeste_lista_float():
    n = int(input('Nr. de elemente (float) = '))
    lista_float = []
    for i in range(n):
        elem = float(input(f'Elementul {i} este: '))
        lista_float.append(elem)
    return lista_float

def citeste_lista_str():
    n = int(input('Nr. de elemente (str) = '))
    lista_str = []
    for i in range(n):
        elem = input(f'Elementul {i} este: ')
        lista_str.append(elem)
    return lista_str

lista_int = citeste_lista_int()
print("Lista de int:", lista_int)
if lista_int:
    print("Tipul elementului din lista de int:", type(lista_int[0]))

lista_float = citeste_lista_float()
print("Lista de float:", lista_float)
if lista_float:
    print("Tipul elementului din lista de float:", type(lista_float[0]))

lista_str = citeste_lista_str()
print("Lista de str:", lista_str)
if lista_str:
    print("Tipul elementului din lista de str:", type(lista_str[0]))