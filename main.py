import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# Название файла JSON для хранения данных
JSON_FILE = 'books.json'

# Глобальный список для хранения данных всех книг
data_list = []

def load_from_json():
    """Загружает список книг из файла JSON."""
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_to_json():
    """Сохраняет текущий список книг в файл JSON."""
    with open(JSON_FILE, 'w', encoding='utf-8') as f:
        json.dump(data_list, f, ensure_ascii=False, indent=4)

def load_books():
    """Загружает книги из data_list в таблицу."""
    # Очистка текущего содержимого таблицы
    for item in tree.get_children():
        tree.delete(item)
    # Заполнение таблицы книгами из data_list
    for book in data_list:
        tree.insert('', 'end', values=(book['title'], book['author'], book['genre'], book['pages']))

def add_book():
    """Добавляет новую книгу в список и таблицу после проверки данных."""
    title = title_entry.get().strip()
    author = author_entry.get().strip()
    genre = genre_entry.get().strip()
    pages = pages_entry.get().strip()

    # Проверка пустых полей
    if not title or not author or not genre or not pages:
        messagebox.showerror("Ошибка", "Заполните все поля")
        return
    # Проверка что страницы — число
    if not pages.isdigit():
        messagebox.showerror("Ошибка", "Количество страниц должно быть числом")
        return

    # Создаем словарь книги
    book_data = {
        'title': title,
        'author': author,
        'genre': genre,
        'pages': pages
    }
    # Добавляем в глобальный список
    data_list.append(book_data)
    # Обновляем таблицу
    load_books()
    # Чистим поля ввода
    for entry in [title_entry, author_entry, genre_entry, pages_entry]:
        entry.delete(0, tk.END)

def apply_filter():
    """Фильтрует список по жанру и количеству страниц."""
    genre_filter_value = genre_filter.get().lower().strip()
    pages_filter_value = pages_filter.get().strip()

    # Очистка таблицы
    for item in tree.get_children():
        tree.delete(item)

    # Проход по всем книгам и отображение подходящих
    for book in data_list:
        # Фильтр по жанру
        if genre_filter_value and genre_filter_value != book['genre'].lower():
            continue
        # Фильтр по страницам
        if pages_filter_value.isdigit():
            if int(book['pages']) <= int(pages_filter_value):
                continue
        # Если прошли оба фильтра
        tree.insert('', 'end', values=(book['title'], book['author'], book['genre'], book['pages']))

# Создаем главное окно
root = tk.Tk()
root.title("Book Tracker")
root.geometry("700x600")  # Размер окна

# --- Поля для ввода данных ---
# Название книги
tk.Label(root, text="Название книги").grid(row=0, column=0, padx=5, pady=5, sticky='w')
title_entry = tk.Entry(root, width=30)
title_entry.grid(row=0, column=1, padx=5, pady=5)

# Автор
tk.Label(root, text="Автор").grid(row=1, column=0, padx=5, pady=5, sticky='w')
author_entry = tk.Entry(root, width=30)
author_entry.grid(row=1, column=1, padx=5, pady=5)

# Жанр
tk.Label(root, text="Жанр").grid(row=2, column=0, padx=5, pady=5, sticky='w')
genre_entry = tk.Entry(root, width=30)
genre_entry.grid(row=2, column=1, padx=5, pady=5)

# Количество страниц
tk.Label(root, text="Количество страниц").grid(row=3, column=0, padx=5, pady=5, sticky='w')
pages_entry = tk.Entry(root, width=30)
pages_entry.grid(row=3, column=1, padx=5, pady=5)

# --- Кнопка добавления книги ---
add_button = tk.Button(root, text="Добавить книгу", command=add_book)
add_button.grid(row=4, column=0, columnspan=2, pady=10)

# --- Таблица для отображения книг ---
columns = ("title", "author", "genre", "pages")
tree = ttk.Treeview(root, columns=columns, show='headings', height=10)

# Заголовки колонок
for col in columns:
    tree.heading(col, text=col.capitalize())

tree.grid(row=5, column=0, columnspan=4, padx=5, pady=5)

# --- Фильтры ---
tk.Label(root, text="Фильтр по жанру").grid(row=6, column=0, padx=5, pady=5, sticky='w')
genre_filter = tk.Entry(root, width=15)
genre_filter.grid(row=6, column=1, padx=5, pady=5)

tk.Label(root, text="Страницы больше чем").grid(row=6, column=2, padx=5, pady=5)
pages_filter = tk.Entry(root, width=15)
pages_filter.grid(row=6, column=3, padx=5, pady=5)

# Кнопка применения фильтров
filter_button = tk.Button(root, text="Применить фильтр", command=apply_filter)
filter_button.grid(row=7, column=0, columnspan=4, pady=10)

# --- Кнопка сохранить ---
save_button = tk.Button(root, text="Сохранить в JSON", command=save_to_json)
save_button.grid(row=8, column=0, columnspan=2, pady=5)

# --- Загрузка данных при запуске ---
data_list = load_from_json()
load_books()

# Запуск главного цикла
root.mainloop()