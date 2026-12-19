def clean_names(text):
    t = text.strip()  # убираем пробелы по краям
    if t == "":
        return ""
    s = t.split()  # делим на слова
    res = []
    for i in s:
        res.append(i.title())  # делаем с большой буквы и добавляем в список
    ans = ", ".join(res)  # склеиваем через запятую
    return ans
def main():
    a = "  аННА   иВАН    МАРИЯ  "
    b = "   пЕТР   "
    c = "     "
    print(clean_names(a))
    print(clean_names(b))
    print(clean_names(c))
if __name__ == "__main__":
    main()
