import tkinter as tk
from Cola import Cola
from Tkinter import VentanaTurnos  # tu clase interfaz

if __name__ == "__main__":
    root = tk.Tk()
    cola = Cola()
    app = VentanaTurnos(root, cola)
    root.mainloop()
