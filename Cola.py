from graphviz import Digraph
from Paciente import Paciente

class Nodo:
    def __init__(self, paciente):
        self.paciente = paciente
        self.siguiente = None

class Cola:
    def __init__(self):
        self.frente = None
        self.final = None
        self.tamaño = 0

    def push(self, paciente: Paciente):
        """Encola un paciente al final y actualiza tiempos de espera"""
        nuevo = Nodo(paciente)
        if self.final:
            self.final.siguiente = nuevo
        self.final = nuevo
        if not self.frente:
            self.frente = nuevo
        self.tamaño += 1
        # Actualizar los tiempos de espera de todos en la cola
        self._actualizar_tiempos()

    def pop(self):
        """Desencola al paciente del frente (FIFO)"""
        if self.frente:
            paciente = self.frente.paciente
            self.frente = self.frente.siguiente
            if not self.frente:
                self.final = None
            self.tamaño -= 1
            # Actualizar tiempos de los que siguen en cola
            self._actualizar_tiempos()
            return paciente
        return None

    def esta_vacia(self):
        return self.tamaño == 0

    def _actualizar_tiempos(self):
        """Recorre la cola y actualiza el tiempo de espera de cada paciente"""
        actual = self.frente
        tiempo_acumulado = 0
        while actual:
            actual.paciente.tiempo_espera = tiempo_acumulado
            tiempo_acumulado += actual.paciente.tiempo_atencion
            actual = actual.siguiente

    def calcular_tiempo_total(self):
        """Devuelve el estado de la cola con tiempos acumulados"""
        actual = self.frente
        resultado = ""
        while actual:
            paciente = actual.paciente
            tiempo_total = paciente.tiempo_espera + paciente.tiempo_atencion
            resultado += (f"Paciente: {paciente.nombre}, "
                        f"Especialidad: {paciente.especialidad}, "
                        f"Espera: {paciente.tiempo_espera} min, "
                        f"Atención: {paciente.tiempo_atencion} min, "
                        f"Total: {tiempo_total} min\n")
            actual = actual.siguiente
        return resultado if resultado else "No hay pacientes en la cola."

# ------------------ Graphviz ------------------
def graficar_cola(cola: Cola):
    """Genera un gráfico lineal simple de la cola con un nodo de inicio"""
    dot = Digraph(comment="Cola de Turnos Médicos")
    dot.attr(rankdir="LR", fontsize="14")  # de izquierda a derecha
    
    if cola.esta_vacia():
        dot.node("vacia", "Cola Vacía", shape="ellipse", style="filled", fillcolor="lightgray")
    else:
        # Nodo inicial
        dot.node("inicio", "INICIO", shape="circle", style="filled", fillcolor="lightgreen")

        actual = cola.frente
        i = 0
        anterior = "inicio"  # para conectar desde INICIO
        while actual:
            p = actual.paciente
            etiqueta = (
                f"{p.nombre}\n{p.especialidad}\n"
                f"Espera: {p.tiempo_espera} min\n"
                f"Atención: {p.tiempo_atencion} min\n"
                f"Total: {p.tiempo_espera + p.tiempo_atencion} min"
            )
            dot.node(f"nodo_{i}", etiqueta, shape="box", style="filled", fillcolor="lightblue")
            dot.edge(anterior, f"nodo_{i}")  # conectar con el anterior
            anterior = f"nodo_{i}"
            
            actual = actual.siguiente
            i += 1
    
    archivo = "cola_turnos"
    dot.render(archivo, format="png", cleanup=True)
    return archivo + ".png"
