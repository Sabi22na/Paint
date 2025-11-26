import tkinter as tk
from tkinter import colorchooser, messagebox, simpledialog, filedialog
from PIL import ImageGrab
class PaintApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Графический редактор")
        self.root.geometry("800x600")
        self.brush_color = "black"
        self.brush_size = 3
        self.drawing = False
        self.last_x, self.last_y = None, None

        # Создание меню
        self._create_menu()

        # Создание холста
        self.canvas = tk.Canvas(self.root, bg="white", cursor="cross")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Привязка событий
        self.canvas.bind("<Button-1>", self.start_drawing)
        self.canvas.bind("<B1-Motion>", self.draw)
        self.canvas.bind("<ButtonRelease-1>", self.stop_drawing)

    def _create_menu(self):
        """Создаёт меню приложения."""
        menu_bar = tk.Menu(self.root)
        self.root.config(menu=menu_bar)

        # Меню Файл
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Очистить", command=self.clear_canvas)
        file_menu.add_command(label="Сохранить", command=self.save_canvas)
        file_menu.add_command(label="Выход", command=self.root.quit)
        menu_bar.add_cascade(label="Файл", menu=file_menu)

        # Меню Настройки
        settings_menu = tk.Menu(menu_bar, tearoff=0)
        settings_menu.add_command(label="Цвет кисти", command=self.choose_color)
        settings_menu.add_command(label="Толщина кисти", command=self.choose_brush_size)
        menu_bar.add_cascade(label="Настройки", menu=settings_menu)

    def start_drawing(self, event):
        """Начало рисования."""
        self.drawing = True
        self.last_x, self.last_y = event.x, event.y

    def draw(self, event):
        """Процесс рисования."""
        if self.drawing and self.last_x is not None and self.last_y is not None:
            try:
                self.canvas.create_line(
                    self.last_x, self.last_y,
                    event.x, event.y,
                    fill=self.brush_color,
                    width=self.brush_size,
                    capstyle=tk.ROUND,
                    smooth=True
                )
                self.last_x, self.last_y = event.x, event.y
            except Exception as e:
                messagebox.showerror("Ошибка рисования", f"Не удалось нарисовать линию: {e}")

    def stop_drawing(self, _event):
        """Завершение рисования."""
        self.drawing = False
        self.last_x, self.last_y = None, None

    def clear_canvas(self):
        """Очистка холста."""
        try:
            self.canvas.delete("all")
        except Exception as e:
            messagebox.showerror("Ошибка очистки", f"Не удалось очистить холст: {e}")

    def save_canvas(self):
        """Сохраняет содержимое холста как изображение PNG."""
        try:
            # Координаты холста относительно экрана
            x = self.root.winfo_rootx() + self.canvas.winfo_x()
            y = self.root.winfo_rooty() + self.canvas.winfo_y()
            x1 = x + self.canvas.winfo_width()
            y1 = y + self.canvas.winfo_height()

            # Делаем скриншот только холста
            img = ImageGrab.grab(bbox=(x, y, x1, y1))

            # Диалог сохранения
            file_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
                title="Сохранить рисунок"
            )

            if file_path:
                img.save(file_path)
                messagebox.showinfo("Успех", f"Рисунок сохранён как {file_path}")
        except Exception as e:
            messagebox.showerror("Ошибка сохранения", f"Не удалось сохранить рисунок: {e}")

    def choose_color(self):
        """Выбор цвета кисти."""
        try:
            color = colorchooser.askcolor(title="Выберите цвет кисти")[1]
            if color:
                self.brush_color = color
        except Exception as e:
            messagebox.showerror("Ошибка выбора цвета", f"Не удалось выбрать цвет: {e}")

    def choose_brush_size(self):
        """Выбор толщины кисти."""
        try:
            size = simpledialog.askinteger("Толщина кисти", "Введите размер (1–100):", minvalue=1, maxvalue=100)
            if size:
                self.brush_size = size
        except Exception as e:
            messagebox.showerror("Ошибка выбора толщины", f"Не удалось установить размер кисти: {e}")

def main():
    try:
        root = tk.Tk()
        app = PaintApp(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("Критическая ошибка", f"Приложение завершилось с ошибкой: {e}")

if __name__ == "__main__":
    main()
