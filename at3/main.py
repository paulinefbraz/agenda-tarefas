import tkinter as tk
from views.interface import InterfaceTarefas

def main():
    root = tk.Tk()
    app = InterfaceTarefas(root)
    root.mainloop()

if __name__ == "__main__":
    main()