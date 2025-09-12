import tkinter as tk
from tkinter import ttk, messagebox
from Cola import Cola, graficar_cola
from Paciente import Paciente

class SistemaTurnos:
    def __init__(self, root):
        self.root = root
        self.root.title("Practica 2")
        self.root.geometry("800x500")
        
        # Cola dinámica
        self.cola = Cola()
        
        # Contenedor principal
        main_frame = tk.Frame(root, padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        # Sección formulario (izquierda)
        form_frame = tk.Frame(main_frame)
        form_frame.grid(row=0, column=0, sticky='nsew', padx=10)
        
        # Sección tabla + info cola (derecha)
        table_frame = tk.Frame(main_frame)
        table_frame.grid(row=0, column=1, sticky='nsew', padx=10)
        
        # Configurar redimensionamiento
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=3)
        main_frame.rowconfigure(0, weight=1)
        
        # Crear componentes
        self.crear_formulario(form_frame)
        self.crear_tabla(table_frame)
        self.crear_botones()
        
        # Área para mostrar gráfico
        self.label_imagen = tk.Label(self.root)
        self.label_imagen.pack(pady=10)
    
    def crear_formulario(self, frame):
        tk.Label(frame, text="Registro de Turnos", font=('Arial', 12, 'bold')).grid(row=0, column=0, pady=10, columnspan=2)
        
        # Campos
        tk.Label(frame, text="Nombre:").grid(row=1, column=0, sticky='w', pady=5)
        self.entrada_nombre = tk.Entry(frame, width=25)
        self.entrada_nombre.grid(row=1, column=1, pady=5)
        
        tk.Label(frame, text="Edad:").grid(row=2, column=0, sticky='w', pady=5)
        self.entrada_edad = tk.Entry(frame, width=25)
        self.entrada_edad.grid(row=2, column=1, pady=5)
        
        tk.Label(frame, text="Especialidad:").grid(row=3, column=0, sticky='w', pady=5)
        self.combo_especialidad = ttk.Combobox(
            frame,
            values=["Medicina General", "Pediatría", "Ginecología", "Dermatología"],
            width=23,
            state="readonly"
        )
        self.combo_especialidad.grid(row=3, column=1, pady=5)
        self.combo_especialidad.current(0)
        
        ttk.Button(frame, text="Registrar Turno", command=self.registrar_paciente).grid(row=4, columnspan=2, pady=15)
    
    def crear_tabla(self, frame):
        columnas = ['Nombre', 'Edad', 'Especialidad', 'T. Atención']
        self.tabla = ttk.Treeview(frame, columns=columnas, show='headings', height=5)
        
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=80, anchor='center')
        
        scroll = ttk.Scrollbar(frame, orient='vertical', command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)
        
        self.tabla.pack(side='left', fill='both', expand=True)
        scroll.pack(side='right', fill='y')
    
    def crear_botones(self):
        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=10)
        
        tk.Button(frame_botones, text="Atender Paciente", command=self.atender_paciente).pack(side="left", padx=10)
        tk.Button(frame_botones, text="Generar Gráfico", command=self.generar_grafico).pack(side="left", padx=10)
        tk.Button(frame_botones, text="Salir del programa", command=self.root.quit).pack(side="left", padx=10)

    # --- Métodos funcionales ---
    def registrar_paciente(self):
        nombre = self.entrada_nombre.get().strip()
        edad = self.entrada_edad.get().strip()
        especialidad = self.combo_especialidad.get()
        
        if not nombre or not edad:
            messagebox.showwarning("Error", "Complete todos los campos")
            return
        
        try:
            edad = int(edad)
        except ValueError:
            messagebox.showerror("Error", "La edad debe ser un número")
            return
        
        # Crear paciente y agregar a la cola
        paciente = Paciente(nombre, edad, especialidad)
        self.cola.push(paciente)
        
        # Resetear campos
        self.entrada_nombre.delete(0, tk.END)
        self.entrada_edad.delete(0, tk.END)
        self.combo_especialidad.current(0)
        
        messagebox.showinfo("Turno Registrado", f"Paciente {nombre} agregado a la cola")
        self.mostrar_cola()
    
    def atender_paciente(self):
        paciente = self.cola.pop()
        if paciente:
            messagebox.showinfo(
                "Paciente Atendido: ",
                f"Paciente atendido: {paciente.nombre}"
            )
        else:
            messagebox.showinfo("Cola Vacía", "No hay pacientes en espera")
        self.mostrar_cola()
        
    
    def mostrar_cola(self):
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        actual = self.cola.frente
        while actual:
            p = actual.paciente
            self.tabla.insert('', 'end', values=(p.nombre, p.edad, p.especialidad, p.tiempo_atencion))
            actual = actual.siguiente
    
    def generar_grafico(self):
        archivo = graficar_cola(self.cola)
        try:
            self.imagen_tk = tk.PhotoImage(file=archivo)
            self.label_imagen.config(image=self.imagen_tk)
        except Exception as e:
            print("Error al mostrar gráfico:", e)
            messagebox.showerror("Error", "No se pudo mostrar la imagen generada")


