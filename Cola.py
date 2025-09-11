from graphviz import Digraph


class Nodo:
    def __init__(self, paciente):
        self.paciente = paciente
        self.siguiente = None

class Cola:
    def __init__(self):
        self.frente = None
        self.final = None
        self.tamaño = 0

    def push(self, paciente):
        nuevo = Nodo(paciente)
        if self.final:
            self.final.siguiente = nuevo
        self.final = nuevo
        if not self.frente:
            self.frente = nuevo
        self.tamaño += 1

    def pop(self):
        if self.frente:
            paciente = self.frente.paciente
            self.frente = self.frente.siguiente
            if not self.frente:
                self.final = None
            self.tamaño -= 1
            return paciente
        return None

    def esta_vacia(self):
        return self.tamaño == 0

    def calcular_tiempo_total(self):
        actual = self.frente
        tiempo = 0
        resultado = ""  
        while actual:
            tiempo += actual.paciente.tiempo_atencion
            resultado += f"Paciente: {actual.paciente.nombre}, Tiempo total estimado: {tiempo} min\n"
            actual = actual.siguiente
        return resultado if resultado else "No hay pacientes en la cola."



from graphviz import Digraph

def graficar_cola(cola):
    dot = Digraph(comment='Cola de Turnos Médicos')
    dot.attr(rankdir='LR', label='Cola de Turnos Médicos', fontsize='20', labelloc='top')
    dot.attr('node', shape='rectangle', style='filled')

    if cola.esta_vacia():
        dot.node('empty', 'Cola Vacía\n(frente = NULL)\n(final = NULL)', fillcolor='lightgray', shape='ellipse')
    else:
        actual = cola.frente
        i = 0
        while actual:
            paciente = actual.paciente
            etiqueta = f"{paciente.nombre}\n{paciente.edad} años\n{paciente.especialidad}\nAtención: {paciente.tiempo_atencion} min"
            color = 'lightgreen' if i == 0 else 'lightyellow'
            dot.node(f'nodo_{i}', etiqueta, fillcolor=color)
            if i == 0:
                dot.node('frente_ptr', 'FRENTE', fillcolor='lightblue', shape='diamond')
                dot.edge('frente_ptr', f'nodo_{i}', color='green', style='bold')
            if actual.siguiente:
                dot.edge(f'nodo_{i}', f'nodo_{i+1}', label='siguiente', color='blue')
            else:
                dot.node('final_ptr', 'FINAL', fillcolor='lightcoral', shape='diamond')
                dot.edge('final_ptr', f'nodo_{i}', color='red', style='bold')
                dot.node(f'null_{i}', 'NULL', fillcolor='gray', shape='circle')
                dot.edge(f'nodo_{i}', f'null_{i}', label='siguiente', color='gray', style='dashed')
            actual = actual.siguiente
            i += 1

    archivo = "cola_turnos"
    dot.render(archivo, format='png', cleanup=True)
    return archivo + ".png"
