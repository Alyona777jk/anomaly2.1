# %%
import tkinter as tk
import random
from tkinter import messagebox

class BaseComponent:
    def __init__(self, master):
        self.master = master

    def handle_error(self, error):
        messagebox.showerror("Помилка", str(error))

class ClickCounterComponent(BaseComponent):
    def __init__(self, master):
        super().__init__(master)
        self.count = 0

        self.button = tk.Button(master, text="Натисни мене", command=self.click)
        self.button.pack(pady=10)

        self.label = tk.Label(master, text="Кількість натискань: 0")
        self.label.pack()

    def click(self):
        try:
            self.count += 1
            self.label.config(text=f"Кількість натискань: {self.count}")
        except Exception as e:
            self.handle_error(e)

class TSGComponent(BaseComponent):
    def __init__(self, master, rows=5, cols=5):
        super().__init__(master)
        self.rows = rows
        self.cols = cols
        self.cells = []
        self.font_states = {}

        self.frame = tk.Frame(master)
        self.frame.pack(pady=20)

        self.create_grid()

        master.bind("<F11>", self.fill_random)
        master.bind("<Escape>", self.clear_grid)

    def create_grid(self):
        try:
            for r in range(self.rows):
                row = []
                for c in range(self.cols):
                    entry = tk.Entry(self.frame, width=5, justify="center", font=("Arial", 12))
                    entry.grid(row=r, column=c, padx=2, pady=2)
                    entry.bind("<Button-1>", self.toggle_font)
                    row.append(entry)
                self.cells.append(row)
        except Exception as e:
            self.handle_error(e)

    def fill_random(self, event=None):
        try:
            for row in self.cells:
                for cell in row:
                    cell.delete(0, tk.END)
                    cell.insert(0, str(random.randint(0, 20)))
        except Exception as e:
            self.handle_error(e)

    def clear_grid(self, event=None):
        try:
            for row in self.cells:
                for cell in row:
                    cell.delete(0, tk.END)
        except Exception as e:
            self.handle_error(e)

    def toggle_font(self, event):
        try:
            cell = event.widget
            current_font = cell["font"]

            if cell not in self.font_states:
                self.font_states[cell] = False

            if not self.font_states[cell]:
                cell.config(font=("Arial", 24))
            else:
                cell.config(font=("Arial", 12))

            self.font_states[cell] = not self.font_states[cell]

        except Exception as e:
            self.handle_error(e)

class AnomalyApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Компоненти + Модель інтерфейсу аналізу даних")

        
        self.click_component = ClickCounterComponent(self.root)
        self.grid_component = TSGComponent(self.root)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    try:
        app = AnomalyApp()
        app.run()
    except Exception as e:
        messagebox.showerror("Критична помилка", str(e))


