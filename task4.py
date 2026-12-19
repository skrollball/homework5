def make_rating(students):
    res = sorted(students, key=lambda x: (-x[1], x[0].lower()))  # сортируем по убыванию баллов и по имени без учёта регистра
    return res
def main():
    t1 = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]
    t2 = []
    print(make_rating(t1))  # выводим новый отсортированный список
    print(t1)  # проверяем, что исходный список не изменился
    print(make_rating(t2))
if __name__ == "__main__":
    main()

