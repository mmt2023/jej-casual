#!/usr/bin/env python3
import os

# Lista de prendas y sus emojis
prendas = {
    'camisa': '👔',
    'sudadera': '🧥',
    'vaquero': '👖',
    'jersey': '🧶',
    'zapatos': '👞',
    'abrigo': '🌧️'
}

nombres_completos = {
    'camisa': 'Camisa Oxford',
    'sudadera': 'Sudadera Hoodie',
    'vaquero': 'Pantalón Vaquero',
    'jersey': 'Jersey Punto',
    'zapatos': 'Zapatos Derbies',
    'abrigo': 'Abrigo Trench'
}

# Crear directorio img si no existe
os.makedirs('img', exist_ok=True)

# Generar SVG para cada prenda (del 1 al 5)
for prenda, emoji in prendas.items():
    nombre_completo = nombres_completos[prenda]

    for i in range(1, 6):
        # Variaciones de gradiente para cada imagen
        if i % 2 == 0:
            grad1 = "#764ba2"
            grad2 = "#667eea"
        else:
            grad1 = "#667eea"
            grad2 = "#764ba2"

        # Variaciones de texto
        variantes = ["", "Premium", "Slim Fit", "Clásico", "Lujo"]
        variante = variantes[i-1] if i <= len(variantes) else ""

        svg_content = f'''<svg width="250" height="300" xmlns="http://www.w3.org/2000/svg">
    <defs>
        <linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:{grad1};stop-opacity:1" />
            <stop offset="100%" style="stop-color:{grad2};stop-opacity:1" />
        </linearGradient>
    </defs>
    <rect width="250" height="300" fill="url(#grad)" rx="10"/>
    <text x="125" y="140" font-family="Arial, sans-serif" font-size="48" fill="white" text-anchor="middle">{emoji}</text>
    <text x="125" y="170" font-family="Arial, sans-serif" font-size="16" font-weight="bold" fill="white" text-anchor="middle">{nombre_completo}</text>
    <text x="125" y="190" font-family="Arial, sans-serif" font-size="12" fill="white" text-anchor="middle">{variante}</text>
    <text x="125" y="210" font-family="Arial, sans-serif" font-size="14" fill="white" text-anchor="middle">JJ-E Fashion</text>
</svg>'''

        filename = f'img/{prenda}{i}.svg'
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(svg_content)

        print(f'Creado: {filename}')

print("¡Todos los placeholders SVG han sido generados!")