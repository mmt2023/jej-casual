import tkinter as tk
from tkinter import messagebox
import random
import time
from PIL import Image, ImageTk
import os

class JuegoParejs:
    def __init__(self, root):
        self.root = root
        self.root.title("JUYEGO PYTHON - Juego de Parejas")
        self.root.geometry("900x700")
        self.root.configure(bg="#e9e5d4")
        
        # Colores
        self.COLOR_DARK = "#1f1f1f"
        self.COLOR_LIGHT_BEIGE = "#e9e5d4"
        self.COLOR_HEADER = "#f5f4ed"
        self.COLOR_BUTTON_MATCH = "#5b7a3a"
        self.COLOR_BUTTON_START = "#404060"
        self.COLOR_CARD = "#ccd5ae"
        
        # Imágenes (rutas)
        self.symbols = [
            'img/descarga2.jpg',
            'img/deni1.jpg',
            'img/descarga3.jpg',
            'img/polo1.jpg',
            'img/descarga4.jpg',
            'img/chino1.jpg',
            'img/mujer2.jpg',
            'img/mujer3.jpg'
        ]
        
        # Variables del juego
        self.deck = []
        self.flipped = []
        self.matches = 0
        self.moves = 0
        self.timer = None
        self.seconds = 0
        self.card_images = {}  # Cache de imágenes
        self.button_refs = []  # Referencia a botones de cartas
        
        # Crear interfaz
        self.crear_interfaz()
        
    def crear_interfaz(self):
        """Crea la interfaz gráfica del juego"""
        
        # Encabezado
        header = tk.Frame(self.root, bg=self.COLOR_HEADER, height=80)
        header.pack(fill=tk.X, padx=0, pady=0)
        
        title = tk.Label(header, text="JUYEGO PYTHON — JUEGO DE PAREJAS", 
                        font=("Arial", 16, "bold"), bg=self.COLOR_HEADER, fg=self.COLOR_DARK)
        title.pack(pady=10)
        
        subtitle = tk.Label(header, text="Encuentra todas las parejas. Haz clic en dos cartas para comprobar si coinciden.", 
                           font=("Arial", 10), bg=self.COLOR_HEADER, fg=self.COLOR_DARK)
        subtitle.pack(pady=5)
        
        # Controles
        controls_frame = tk.Frame(self.root, bg=self.COLOR_LIGHT_BEIGE)
        controls_frame.pack(fill=tk.X, padx=20, pady=15)
        
        self.btn_start = tk.Button(controls_frame, text="Iniciar", command=self.iniciar_juego,
                                  bg=self.COLOR_BUTTON_START, fg="white", font=("Arial", 10, "bold"),
                                  padx=12, pady=8, relief=tk.FLAT, cursor="hand2")
        self.btn_start.pack(side=tk.LEFT, padx=5)
        
        self.btn_restart = tk.Button(controls_frame, text="Reiniciar", command=self.reiniciar_juego,
                                    bg=self.COLOR_BUTTON_MATCH, fg="white", font=("Arial", 10, "bold"),
                                    padx=12, pady=8, relief=tk.FLAT, cursor="hand2")
        self.btn_restart.pack(side=tk.LEFT, padx=5)
        
        # Movimientos
        self.lbl_moves = tk.Label(controls_frame, text="Movimientos: 0", 
                                 font=("Arial", 11, "bold"), bg=self.COLOR_LIGHT_BEIGE, fg=self.COLOR_DARK)
        self.lbl_moves.pack(side=tk.LEFT, padx=20)
        
        # Tiempo
        self.lbl_timer = tk.Label(controls_frame, text="Tiempo: 0s", 
                                 font=("Arial", 11, "bold"), bg=self.COLOR_LIGHT_BEIGE, fg=self.COLOR_DARK)
        self.lbl_timer.pack(side=tk.LEFT, padx=20)
        
        # Tablero del juego
        board_frame = tk.Frame(self.root, bg=self.COLOR_LIGHT_BEIGE)
        board_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.board_container = tk.Frame(board_frame, bg="#ffffff", relief=tk.SOLID, bd=2)
        self.board_container.pack(side=tk.LEFT, padx=10, pady=10)
        
        # Grid de cartas (4x4)
        self.card_buttons = []
        for i in range(4):
            row = []
            for j in range(4):
                btn = tk.Button(self.board_container, bg=self.COLOR_CARD, width=12, height=6,
                              relief=tk.RAISED, bd=2, cursor="hand2", image="", text="?",
                              font=("Arial", 24, "bold"), fg=self.COLOR_DARK)
                btn.grid(row=i, column=j, padx=6, pady=6)
                btn.config(command=lambda idx=i*4+j: self.click_carta(idx))
                row.append(btn)
            self.card_buttons.append(row)
    
    def cargar_imagen(self, ruta, size=(80, 80)):
        """Carga una imagen de forma segura con caché"""
        if ruta in self.card_images:
            return self.card_images[ruta]
        
        try:
            if os.path.exists(ruta):
                img = Image.open(ruta).resize(size, Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                self.card_images[ruta] = photo
                return photo
        except Exception:
            pass
        
        # Si no puede cargar, retorna None
        return None
    
    def shuffle(self, lista):
        """Mezcla una lista"""
        random.shuffle(lista)
        return lista
    
    def construir_deck(self):
        """Construye la baraja mezclada"""
        self.deck = self.shuffle(self.symbols + self.symbols)
    
    def renderizar_tablero(self):
        """Renderiza el tablero inicial"""
        for i in range(4):
            for j in range(4):
                idx = i * 4 + j
                btn = self.card_buttons[i][j]
                btn.config(text="?", image="", bg=self.COLOR_CARD, state=tk.NORMAL, relief=tk.RAISED)
                btn.data_index = idx
                btn.data_value = self.deck[idx]
                btn.is_flipped = False
                btn.is_matched = False
    
    def iniciar_juego(self):
        """Inicia el juego"""
        self.construir_deck()
        self.renderizar_tablero()
        self.moves = 0
        self.matches = 0
        self.flipped = []
        self.seconds = 0
        self.lbl_moves.config(text="Movimientos: 0")
        self.lbl_timer.config(text="Tiempo: 0s")
        self.iniciar_timer()
    
    def reiniciar_juego(self):
        """Reinicia el juego"""
        if self.timer:
            self.root.after_cancel(self.timer)
        self.iniciar_juego()
    
    def iniciar_timer(self):
        """Inicia el contador de tiempo"""
        self.actualizar_timer()
    
    def actualizar_timer(self):
        """Actualiza el contador de tiempo"""
        self.seconds += 1
        self.lbl_timer.config(text=f"Tiempo: {self.seconds}s")
        self.timer = self.root.after(1000, self.actualizar_timer)
    
    def detener_timer(self):
        """Detiene el contador de tiempo"""
        if self.timer:
            self.root.after_cancel(self.timer)
            self.timer = None
    
    def click_carta(self, idx):
        """Maneja el click en una carta"""
        row = idx // 4
        col = idx % 4
        btn = self.card_buttons[row][col]
        
        # No permitir si ya está volteada o emparejada
        if btn.is_flipped or btn.is_matched or len(self.flipped) == 2:
            return
        
        # Voltear carta
        btn.is_flipped = True
        btn.config(bg="#ffffff", relief=tk.SUNKEN)
        
        # Cargar imagen
        img_path = btn.data_value
        photo = self.cargar_imagen(img_path)
        if photo:
            btn.config(image=photo, text="", compound="center")
            btn.image = photo
        else:
            btn.config(text=img_path[-20:], font=("Arial", 8))
        
        self.flipped.append(btn)
        
        # Si hay dos cartas volteadas, verificar coincidencia
        if len(self.flipped) == 2:
            self.moves += 1
            self.lbl_moves.config(text=f"Movimientos: {self.moves}")
            
            card_a, card_b = self.flipped[0], self.flipped[1]
            
            if card_a.data_value == card_b.data_value:
                # Coincidencia encontrada
                card_a.is_matched = True
                card_b.is_matched = True
                card_a.config(bg="#e9e5d4", state=tk.DISABLED, opacity=0.6)
                card_b.config(bg="#e9e5d4", state=tk.DISABLED, opacity=0.6)
                self.flipped = []
                self.matches += 1
                
                # Verificar si se ganó
                if self.matches == len(self.symbols):
                    self.detener_timer()
                    self.root.after(200, lambda: messagebox.showinfo(
                        "¡Ganaste!", 
                        f"¡Has ganado!\nMovimientos: {self.moves}\nTiempo: {self.seconds}s"
                    ))
            else:
                # No hay coincidencia, voltear de nuevo
                self.root.after(700, self.voltear_cartas_noMatcheo)
    
    def voltear_cartas_noMatcheo(self):
        """Voltea las cartas que no coincidieron"""
        for btn in self.flipped:
            btn.is_flipped = False
            btn.config(text="?", image="", bg=self.COLOR_CARD, relief=tk.RAISED)
            btn.image = None
        self.flipped = []

def main():
    root = tk.Tk()
    app = JuegoParejs(root)
    root.mainloop()

if __name__ == "__main__":
    main()
