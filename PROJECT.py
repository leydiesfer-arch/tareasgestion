import tkinter as tk
from tkinter import messagebox


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Tareas")
        self.root.geometry("400x450")

        self.label = tk.Label(root, text="Nueva Tarea:", font=("Times New Roman", 10, "bold"))
        self.label.pack(pady=5)

        self.task_entry = tk.Entry(root, width=35, font=("Arial", 12))
        self.task_entry.pack(pady=5)
        self.task_entry.bind('<Return>', lambda event: self.add_task())  # Evento Enter

        self.add_button = tk.Button(root, text="Añadir Tarea", command=self.add_task, bg="#4caf50", fg="white")
        self.add_button.pack(pady=5)

        self.tasks_listbox = tk.Listbox(root, width=45, height=10, font=("Arial", 11), selectmode=tk.SINGLE)
        self.tasks_listbox.pack(pady=10, padx=10)
        self.tasks_listbox.bind('<Double-Button-1>', lambda event: self.mark_completed())  # Doble clic

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        self.complete_button = tk.Button(btn_frame, text="Marcar Completada", command=self.mark_completed, bg="#2196f3",fg="white")
        self.complete_button.grid(row=0, column=0, padx=5)

        self.delete_button = tk.Button(btn_frame, text="Eliminar Tarea", command=self.delete_task, bg="#f44336", fg="white")
        self.delete_button.grid(row=0, column=1, padx=5)


    def add_task(self):
        task = self.task_entry.get()
        if task != "":
            self.tasks_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Atención", "Escribe una tarea primero.")

    def mark_completed(self):
        try:
            index = self.tasks_listbox.curselection()[0]
            task = self.tasks_listbox.get(index)

            # Cambiar estado visual (si no está marcada ya)
            if "✔ " not in task:
                self.tasks_listbox.delete(index)
                self.tasks_listbox.insert(index, f"✔ {task}")
                self.tasks_listbox.itemconfig(index, fg="gray")
        except IndexError:
            messagebox.showwarning("Atención", "Selecciona una tarea de la lista.")

    def delete_task(self):
        try:
            index = self.tasks_listbox.curselection()[0]
            self.tasks_listbox.delete(index)
        except IndexError:
            messagebox.showwarning("Atención", "Selecciona qué tarea eliminar.")


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()