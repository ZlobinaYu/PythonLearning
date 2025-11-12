
import pandas as pd

def main():
    # Обработка файла "ЭДО.xlsx" БЕЗ dtype=str
    print("Читаю файл 'ЭДО.xlsx'...")
    df_edo = pd.read_excel("ЭДО.xlsx", engine='openpyxl')  # Убираем dtype=str
    
    # Обработка файла "EDI.xlsx" БЕЗ dtype=str  
    print("Читаю файл 'EDI.xlsx', вкладку 'ReportFull'...")
    df_edi = pd.read_excel("EDI.xlsx", sheet_name="ReportFull", engine='openpyxl')  # Убираем dtype=str
    
    # Для корректной работы contains с не-строковыми данными, преобразуем только при фильтрации
    def safe_contains(series, pattern, **kwargs):
        """Безопасный поиск подстроки в серии с любыми типами данных"""
        return series.astype(str).str.contains(pattern, **kwargs)
    
    # ========== Первый файл: Тензор ==========
    print("\n--- Создаю файл 'Тензор.xlsx' ---")
    # Фильтруем ЭДО по "2BE"
    mask_edo = df_edo.apply(lambda row: safe_contains(row, '2BE', na=False).any(), axis=1)
    filtered_edo = df_edo[mask_edo]
    print(f"Найдено {len(filtered_edo)} строк с '2BE' в файле 'ЭДО'")
    
    # Фильтруем EDI по "Tensor"
    mask_edi = safe_contains(df_edi["Провайдер"], "Tensor", na=False, case=False)
    filtered_edi = df_edi[mask_edi]
    print(f"Найдено {len(filtered_edi)} строк с 'Tensor' в столбце 'Провайдер'")
    
    with pd.ExcelWriter("Тензор.xlsx", engine='openpyxl') as writer:
        filtered_edi.to_excel(writer, sheet_name="EDI", index=False)
        filtered_edo.to_excel(writer, sheet_name="ЭДО", index=False)
    print("Файл 'Тензор.xlsx' успешно создан!")
    
    # ========== Второй файл: Корус ==========
    print("\n--- Создаю файл 'Корус.xlsx' ---")
    # Фильтруем ЭДО по "2BK"
    mask_edo = df_edo.apply(lambda row: safe_contains(row, '2BK', na=False).any(), axis=1)
    filtered_edo = df_edo[mask_edo]
    print(f"Найдено {len(filtered_edo)} строк с '2BK' в файле 'ЭДО'")
    
    # Фильтруем EDI по "Корус" или "SFERA"
    mask_edi = safe_contains(df_edi["Провайдер"], "Корус|SFERA", na=False, case=False)
    filtered_edi = df_edi[mask_edi]
    print(f"Найдено {len(filtered_edi)} строк с 'Корус' или 'SFERA' в столбце 'Провайдер'")
    
    with pd.ExcelWriter("Корус.xlsx", engine='openpyxl') as writer:
        filtered_edi.to_excel(writer, sheet_name="EDI", index=False)
        filtered_edo.to_excel(writer, sheet_name="ЭДО", index=False)
    print("Файл 'Корус.xlsx' успешно создан!")
    
    # ========== Третий файл: Лерадата ==========
    print("\n--- Создаю файл 'Лерадата.xlsx' ---")
    # Фильтруем ЭДО по "2LH"
    mask_edo = df_edo.apply(lambda row: safe_contains(row, '2LH', na=False).any(), axis=1)
    filtered_edo = df_edo[mask_edo]
    print(f"Найдено {len(filtered_edo)} строк с '2LH' в файле 'ЭДО'")
    
    # Фильтруем EDI по "LERADATA"
    mask_edi = safe_contains(df_edi["Провайдер"], "LERADATA", na=False, case=False)
    filtered_edi = df_edi[mask_edi]
    print(f"Найдено {len(filtered_edi)} строк с 'LERADATA' в столбце 'Провайдер'")
    
    with pd.ExcelWriter("Лерадата.xlsx", engine='openpyxl') as writer:
        filtered_edi.to_excel(writer, sheet_name="EDI", index=False)
        filtered_edo.to_excel(writer, sheet_name="ЭДО", index=False)
    print("Файл 'Лерадата.xlsx' успешно создан!")
    
    # ========== Четвертый файл: Контур Докробот ==========
    print("\n--- Создаю файл 'Контур Докробот.xlsx' ---")
    # Фильтруем ЭДО по "2BK" или "2LD"
    mask_edo = df_edo.apply(lambda row: safe_contains(row, '2BK|2LD', na=False).any(), axis=1)
    filtered_edo = df_edo[mask_edo]
    print(f"Найдено {len(filtered_edo)} строк с '2BK' или '2LD' в файле 'ЭДО'")
    
    # Фильтруем EDI по "KONTUR" или "EDISOFT"
    mask_edi = safe_contains(df_edi["Провайдер"], "KONTUR|EDISOFT", na=False, case=False)
    filtered_edi = df_edi[mask_edi]
    print(f"Найдено {len(filtered_edi)} строк с 'KONTUR' или 'EDISOFT' в столбце 'Провайдер'")
    
    with pd.ExcelWriter("Контур Докробот.xlsx", engine='openpyxl') as writer:
        filtered_edi.to_excel(writer, sheet_name="EDI", index=False)
        filtered_edo.to_excel(writer, sheet_name="ЭДО", index=False)
    print("Файл 'Контур Докробот.xlsx' успешно создан!")

if __name__ == "__main__":
    main()