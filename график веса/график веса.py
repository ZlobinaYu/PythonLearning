import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime

# Имя файла для хранения данных
FILENAME = "weight_log.csv"

# Загрузка данных с корректной обработкой дат
try:
    df = pd.read_csv(FILENAME)
    # Преобразуем столбец 'date' в datetime, некорректные значения станут NaT
    df["date"] = pd.to_datetime(df["date"], errors='coerce')
    # Удаляем строки, где дата не распознана
    df = df.dropna(subset=["date"])
    print("Загружены данные:")
    print(df[["date", "weight"]].to_string(index=False))
except FileNotFoundError:
    # Если файла нет — создаём пустой DataFrame
    df = pd.DataFrame(columns=["date", "weight"])
    print("Файл не найден. Создаём новый журнал.")

# Спрашиваем, добавлять ли новую запись
add = input("\nДобавить сегодняшний вес? (да/нет): ").strip().lower()
if add == "да":
    try:
        weight = float(input("Введите ваш вес (в кг): "))
        today_str = datetime.today().strftime("%Y-%m-%d")
        
        # Преобразуем все даты в строки для сравнения
        existing_dates = df["date"].dt.strftime("%Y-%m-%d").tolist()
        
        if today_str in existing_dates:
            print("⚠️  Запись на сегодня уже существует.")
        else:
            # Добавляем новую запись
            new_row = pd.DataFrame({
                "date": [pd.to_datetime(today_str)],
                "weight": [weight]
            })
            df = pd.concat([df, new_row], ignore_index=True)
            # Сохраняем в CSV (даты сохранятся в формате ISO)
            df.to_csv(FILENAME, index=False, date_format="%Y-%m-%d")
            print(f"✅ Запись добавлена: {today_str} — {weight} кг")
    except ValueError:
        print("❌ Неверный формат веса. Запись не добавлена.")

# Построение графика
if not df.empty:
    plt.figure(figsize=(10, 6))
    plt.plot(df["date"], df["weight"], marker='o', linestyle='-', color='steelblue', markersize=6)
    plt.title("Динамика веса", fontsize=16)
    plt.xlabel("Дата", fontsize=12)
    plt.ylabel("Вес (кг)", fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
else:
    print("Нет данных для отображения графика.")