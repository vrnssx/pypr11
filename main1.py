import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 120)
pd.set_option("display.expand_frame_repr", False)

def title(text: str):
    print("\n" + "=" * 70)
    print(text)
    print("=" * 70)

def show(df: pd.DataFrame, name: str, rows: int | None = None):
    print(f"\n{name}:")
    if rows is None:
        print(df.to_string(index=False))
    else:
        print(df.head(rows).to_string(index=False))

institutions = {
    "Ліцей №1": {"тип": "школа", "кількість учнів": 520},
    "Коледж Техно": {"тип": "технікум", "кількість учнів": 310},
    "Училище Мистецтв": {"тип": "училище", "кількість учнів": 200},
    "Школа №14": {"тип": "школа", "кількість учнів": 760},
    "Технікум Авто": {"тип": "технікум", "кількість учнів": 450},
    "Школа №9": {"тип": "школа", "кількість учнів": 610}
}

title("Вивід словника (первинні дані)")
for key, value in institutions.items():
    print(f"- {key}: тип = {value['тип']}, кількість учнів = {value['кількість учнів']}")

title("Перетворення словника на DataFrame + додаткові стовпці")

df = pd.DataFrame.from_dict(institutions, orient="index")
df.index.name = "Назва закладу"
df.reset_index(inplace=True)

df["Витрати на учня, грн"] = [12000, 15000, 10000, 13000, 14000, 12500]

df["Загальні витрати, грн"] = df["кількість учнів"] * df["Витрати на учня, грн"]

show(df, "DataFrame (повністю)")

title("Базовий аналіз даних")

show(df, "Перші 3 рядки (df.head(3))", rows=3)

print("\nТипи даних (df.dtypes):")
print(df.dtypes.to_string())

print(f"\nРозмір DataFrame (df.shape): {df.shape} (рядки, стовпці)")

print("\nОписова статистика (df.describe()):")
print(df.describe(numeric_only=True).to_string())

title("Фільтрація даних (витрати на учня > 13 000 грн)")

filtered = df[df["Витрати на учня, грн"] > 13000]
show(filtered, "Відібрані заклади")

title("Сортування (за спаданням загальних витрат)")

sorted_df = df.sort_values(by="Загальні витрати, грн", ascending=False)
show(sorted_df, "Відсортована таблиця")

title("Групування та середні значення")

mean_students = df.groupby("тип")["кількість учнів"].mean()
print("\nСередня кількість учнів за типом закладу:")
print(mean_students.to_string())


title("Додаткові операції агрегації")

agg = df.groupby("тип").agg(
    Максимальні_загальні_витрати=("Загальні витрати, грн", "max"),
    Середні_загальні_витрати=("Загальні витрати, грн", "mean"),
    Кількість_унікальних_закладів=("Назва закладу", "nunique"),
)

print("\nАгрегація за типом закладу:")
print(agg.to_string())

title("Готово")
