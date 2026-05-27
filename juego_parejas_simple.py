import tkinter as tk
from tkinter import messagebox
import random
import os

class JuegoParejasSimple:
    """Versión simplificada del juego de parejas - No requiere imágenes externas"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("JUEGO - Juego de Parejas")
        self.root.geometry("900x750")
        self.root.configure(bg="#e9e5d4")
        
        # Colores
        self.COLOR_DARK = "#1f1f1f"
        self.COLOR_LIGHT_BEIGE = "#e9e5d4"
        self.COLOR_HEADER = "#f5f4ed"
        self.COLOR_BUTTON_MATCH = "#5b7a3a"
        self.COLOR_BUTTON_START = "#404060"
        self.COLOR_CARD = "#ccd5ae"
        
        # Símbolos (emojis o texto que representan prendas)
        self.symbols = [
            "👔",      # Chaqueta Denim
            "👕",      # Polo Piqué
            "👖",      # Pantalón Chino
            "🧥",      # Cárdigan Trenzado
            "👗",      # Blusa Satinada
            "👗",      # Falda Plisada
            "🧦",      # Calcetines
            "🧣",      # Bufanda
            "👒",      # Sombrero
            "👜",      # Bolso
            "👠",      # Zapatos
            "🕶️"       # Gafas
        ]
        
        # Descripción de prendas (correlacionadas)
        self.prenda_nombres = [
            "Chaqueta\nDenim",
            "Polo\nPiqué",
            "Pantalón\nChino",
            "Cárdigan\nTrenzado",
            "Blusa\nSatinada",
            "Falda\nPlisada",
            "Calcetines",
            "Bufanda",
            "Sombrero",
            "Bolso",
            "Zapatos",
            "Gafas"
        ]
        
        # Variables del juego
        self.deck = []
        self.flipped = []
        self.matches = 0
        self.moves = 0
        self.timer = None
        self.seconds = 0
        self.score = 0
        self.card_buttons = []
        self.juego_activo = False
        
        # Crear interfaz
        self.crear_interfaz()
        
    def crear_interfaz(self):
        """Crea la interfaz gráfica del juego"""
        
        # Encabezado
        header = tk.Frame(self.root, bg=self.COLOR_HEADER, height=100)
        header.pack(fill=tk.X, padx=0, pady=0)
        header.pack_propagate(False)
        
        title = tk.Label(header, text="JUEGO — JUEGO DE PAREJAS", 
                        font=("Arial", 18, "bold"), bg=self.COLOR_HEADER, fg=self.COLOR_DARK)
        title.pack(pady=10)
        
        subtitle = tk.Label(header, text="Encuentra todas las parejas. Haz clic en dos cartas para comprobar si coinciden.", 
                           font=("Arial", 11), bg=self.COLOR_HEADER, fg=self.COLOR_DARK)
        subtitle.pack(pady=5)
        
        # Controles
        controls_frame = tk.Frame(self.root, bg=self.COLOR_LIGHT_BEIGE)
        controls_frame.pack(fill=tk.X, padx=20, pady=15)
        
        self.btn_start = tk.Button(controls_frame, text="Iniciar", command=self.iniciar_juego,
                                  bg=self.COLOR_BUTTON_START, fg="white", font=("Arial", 11, "bold"),
                                  padx=15, pady=10, relief=tk.FLAT, cursor="hand2")
        self.btn_start.pack(side=tk.LEFT, padx=8)
        
        self.btn_restart = tk.Button(controls_frame, text="Reiniciar", command=self.reiniciar_juego,
                                    bg=self.COLOR_BUTTON_MATCH, fg="white", font=("Arial", 11, "bold"),
                                    padx=15, pady=10, relief=tk.FLAT, cursor="hand2")
        self.btn_restart.pack(side=tk.LEFT, padx=8)
        
        # Movimientos
        self.lbl_moves = tk.Label(controls_frame, text="Movimientos: 0", 
                                 font=("Arial", 12, "bold"), bg=self.COLOR_LIGHT_BEIGE, fg=self.COLOR_DARK)
        self.lbl_moves.pack(side=tk.LEFT, padx=25)
        
        # Puntuación
        self.lbl_score = tk.Label(controls_frame, text="Puntuación: 0", 
                                 font=("Arial", 12, "bold"), bg=self.COLOR_LIGHT_BEIGE, fg=self.COLOR_DARK)
        self.lbl_score.pack(side=tk.LEFT, padx=25)
        
        # Tablero del juego
        board_frame = tk.Frame(self.root, bg=self.COLOR_LIGHT_BEIGE)
        board_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.board_container = tk.Frame(board_frame, bg="#ffffff", relief=tk.SOLID, bd=2)
        self.board_container.pack()
        
        # Grid de cartas (4x6)
        for i in range(4):
            row = []
            for j in range(6):
                btn = tk.Button(self.board_container, 
                              bg=self.COLOR_CARD, 
                              width=10, height=4,
                              relief=tk.RAISED, bd=3, 
                              cursor="hand2",
                              text="?",
                              font=("Arial", 24, "bold"), 
                              fg=self.COLOR_DARK,
                              activebackground="#b8c699")
                btn.grid(row=i, column=j, padx=6, pady=6)
                btn.config(command=lambda idx=i*6+j: self.click_carta(idx))
                
                # Atributos de datos
                btn.is_flipped = False
                btn.is_matched = False
                btn.data_index = i * 6 + j
                btn.data_value = None
                
                row.append(btn)
            self.card_buttons.append(row)
    
    def shuffle(self, lista):
        """Mezcla una lista"""
        random.shuffle(lista)
        return lista
    
    def construir_deck(self):
        """Construye la baraja mezclada (12 pares = 24 cartas)"""
        self.deck = self.shuffle(list(range(len(self.symbols))) * 2)
    
    def renderizar_tablero(self):
        """Renderiza el tablero inicial"""
        for i in range(4):
            for j in range(6):
                idx = i * 6 + j
                btn = self.card_buttons[i][j]
                btn.config(text="?", bg=self.COLOR_CARD, state=tk.NORMAL, relief=tk.RAISED)
                btn.is_flipped = False
                btn.is_matched = False
                btn.data_index = idx
                btn.data_value = self.deck[idx]
    
    def iniciar_juego(self):
        """Inicia el juego"""
        if self.juego_activo:
            return
        
        self.juego_activo = True
        self.construir_deck()
        self.renderizar_tablero()
        self.moves = 0
        self.matches = 0
        self.flipped = []
        self.seconds = 0
        self.score = 0
        self.lbl_moves.config(text="Movimientos: 0")
        self.lbl_timer.config(text="Tiempo: 00:00")
        self.lbl_score.config(text="Puntuación: 0")
        self.iniciar_timer()
    
    def reiniciar_juego(self):
        """Reinicia el juego"""
        if self.timer:
            self.root.after_cancel(self.timer)
        self.juego_activo = False
        self.iniciar_juego()
    
    def iniciar_timer(self):
        """Inicia el contador de tiempo"""
        self.actualizar_timer()
    
    def actualizar_timer(self):
        """Actualiza el contador de tiempo"""
        self.seconds += 1
        minutos = self.seconds // 60
        segundos = self.seconds % 60
        self.lbl_timer.config(text=f"Tiempo: {minutos:02d}:{segundos:02d}")
        self.timer = self.root.after(1000, self.actualizar_timer)
    
    def detener_timer(self):
        """Detiene el contador de tiempo"""
        if self.timer:
            self.root.after_cancel(self.timer)
            self.timer = None
    
    def click_carta(self, idx):
        """Maneja el click en una carta"""
        if not self.juego_activo:
            return
        
        row = idx // 6
        col = idx % 6
        btn = self.card_buttons[row][col]
        
        # No permitir si ya está volteada o emparejada o hay 2 cartas ya volteadas
        if btn.is_flipped or btn.is_matched or len(self.flipped) == 2:
            return
        
        # Voltear carta
        btn.is_flipped = True
        valor_simbolo = btn.data_value
        btn.config(text=self.symbols[valor_simbolo], bg="#ffffff", relief=tk.SUNKEN)
        
        self.flipped.append(btn)
        
        # Si hay dos cartas volteadas, verificar coincidencia
        if len(self.flipped) == 2:
            self.moves += 1
            self.lbl_moves.config(text=f"Movimientos: {self.moves}")
            self.root.after(500, self.verificar_coincidencia)
    
    def verificar_coincidencia(self):
        """Verifica si las dos cartas volteadas coinciden"""
        card_a, card_b = self.flipped[0], self.flipped[1]
        
        if card_a.data_value == card_b.data_value:
            # Coincidencia encontrada
            card_a.is_matched = True
            card_b.is_matched = True
            card_a.config(bg="#e9e5d4", state=tk.DISABLED, relief=tk.FLAT, disabledforeground=self.COLOR_DARK)
            card_b.config(bg="#e9e5d4", state=tk.DISABLED, relief=tk.FLAT, disabledforeground=self.COLOR_DARK)
            self.flipped = []
            self.matches += 1
            
            # Verificar si se ganó
            if self.matches == len(self.symbols):
                self.detener_timer()
                self.juego_activo = False
                self.calcular_puntuacion()
                self.root.after(300, lambda: messagebox.showinfo(
                    "¡GANASTE!", 
                    f"¡Has ganado!\n\nMovimientos: {self.moves}\nTiempo: {self.seconds}s\nPuntuación: {self.score}",
                    parent=self.root
                ))
        else:
            # No hay coincidencia, voltear de nuevo
            self.voltear_cartas()
    
    def calcular_puntuacion(self):
        """Calcula la puntuación final"""
        # Puntuación base menos penalizaciones por movimientos y tiempo
        base_score = 1000
        move_penalty = self.moves * 5
        time_penalty = self.seconds * 2
        self.score = max(0, base_score - move_penalty - time_penalty)
        self.lbl_score.config(text=f"Puntuación: {self.score}")


def main():
    root = tk.Tk()
    app = JuegoParejasSimple(root)
    root.mainloop()


if __name__ == "__main__":
    main()
