def select_orders(codes):
    good = list(filter(lambda x: x.strip().upper().startswith("ORD-") and len(x.strip()) == 8 and x.strip()[4:].isdigit(), codes))  # отбираем коды нужного формата
    res = []
    for item in good:
        res.append(item.strip().upper())  # приводим подходящие коды к единому виду
    return res
def main():
    t1 = [" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"]
    t2 = []
    print(select_orders(t1))
    print(select_orders(t2))
if __name__ == "__main__":
    main()
