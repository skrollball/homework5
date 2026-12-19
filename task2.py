def parse_item(line):
    code, sep1, rest = line.partition("|")  # отделяем первую часть до первого символа |
    if sep1 == "":
        return None
    name, sep2, qty = rest.partition("|")  # отделяем название от количества
    if sep2 == "":
        return None
    code = code.strip().upper()  # убираем пробелы и переводим код в верхний регистр
    name = name.strip()
    qty = qty.strip()
    if code == "" or name == "" or qty == "":  # проверяем, что все поля непустые
        return None
    if not qty.isdigit():  # проверяем, что количество состоит только из цифр
        return None
    qty_num = int(qty)
    if qty_num <= 0:  # проверяем, что количество больше нуля
        return None
    return (code, name, qty_num)
def main():
    t1 = " bk-12 | Тетрадь | 4 "
    t2 = " pen-1|Ручка|0"
    t3 = "a-3|Ластик|два"
    t4 = "x-2|Папка"
    print(parse_item(t1))
    print(parse_item(t2))
    print(parse_item(t3))
    print(parse_item(t4))
if __name__ == "__main__":
    main()
