# requirements.txt:
# streamlit
# matplotlib
# numpy

import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Tytuł aplikacji w Streamlit
st.title("Świąteczny Generator z Mikołajem")

# Panel boczny (Sidebar) do interaktywnych opcji
st.sidebar.header("Ustawienia postaci i sceny")

# 1. Wybór koloru skóry Mikołaja
skin_color = st.sidebar.color_picker("Kolor skóry Mikołaja", "#FFD0A1")

# 2. Wybór liczby prezentów obok Mikołaja
num_presents = st.sidebar.slider("Liczba prezentów", min_value=0, max_value=5, value=2, step=1)

# Ustawienia płótna
fig, ax = plt.subplots(figsize=(12, 7.5))
ax.set_xlim(0, 100)
ax.set_ylim(0, 65)
ax.set_aspect('equal')
ax.axis('off')

# 1. NIEBO I ŚNIEG NA ZEWNĄTRZ
ax.add_patch(patches.Rectangle((0, 0), 100, 65, facecolor='#0F2537', zorder=0)) # nocne niebo

# Gwiazdy
rng = np.random.default_rng(42)
stars_x = rng.uniform(2, 98, 45)
stars_y = rng.uniform(35, 63, 45)
ax.scatter(stars_x, stars_y, s=rng.uniform(8, 35, 45), color='#FFF8C6', alpha=0.85, zorder=1)

# Zaspy śnieżne w tle i na pierwszym planie
ax.add_patch(patches.Ellipse((25, 14), 75, 16, facecolor='#D8ECF8', zorder=1))
ax.add_patch(patches.Ellipse((78, 13), 70, 14, facecolor='#CBE4F5', zorder=1))
ax.add_patch(patches.Rectangle((0, 0), 100, 13, facecolor='#EBF6FC', zorder=2))

# Płatki śniegu
snow_x = rng.uniform(1, 99, 90)
snow_y = rng.uniform(14, 63, 90)
ax.scatter(snow_x, snow_y, s=rng.uniform(10, 45, 90), color='white', alpha=0.8, zorder=10)

# 2. BAŁWAN Z LEWEJ STRONY (x ~ 16)
# Tułów i głowa
ax.add_patch(patches.Circle((16, 15.5), 6.2, facecolor='white', edgecolor='#B8D4E8', lw=1.5, zorder=3))
ax.add_patch(patches.Circle((16, 24.5), 4.5, facecolor='white', edgecolor='#B8D4E8', lw=1.5, zorder=4))
ax.add_patch(patches.Circle((16, 31.2), 3.2, facecolor='white', edgecolor='#B8D4E8', lw=1.5, zorder=5))

# Kapelusz bałwana
ax.add_patch(patches.Rectangle((12.2, 33.8), 7.6, 1.0, facecolor='#222831', zorder=6))
ax.add_patch(patches.Rectangle((13.6, 34.8), 4.8, 3.6, facecolor='#222831', zorder=6))
ax.add_patch(patches.Rectangle((13.6, 34.8), 4.8, 0.9, facecolor='#E63946', zorder=6))

# Oczy, marchewkowy nos i uśmiech bałwana
ax.add_patch(patches.Circle((14.9, 31.8), 0.35, facecolor='#111111', zorder=6))
ax.add_patch(patches.Circle((17.1, 31.8), 0.35, facecolor='#111111', zorder=6))
ax.add_patch(patches.Polygon([[16.0, 31.2], [20.2, 30.3], [16.0, 29.8]], closed=True, facecolor='#FF7B00', zorder=6))
ax.add_patch(patches.Arc((16.0, 30.3), 2.4, 1.4, angle=0, theta1=200, theta2=340, color='#111111', lw=1.6, zorder=6))

# Guziki i szalik bałwana
for y_btn in [25.5, 23.5, 17.5, 15.0]:
    ax.add_patch(patches.Circle((16, y_btn), 0.45, facecolor='#111111', zorder=6))
ax.add_patch(patches.Rectangle((13.3, 27.6), 5.4, 1.2, facecolor='#E63946', zorder=6))
ax.add_patch(patches.Rectangle((17.0, 23.5), 1.3, 4.5, facecolor='#E63946', zorder=6))

# Ręce z gałązek
ax.plot([11.5, 6.5], [24.5, 28.5], color='#5C3A21', lw=2.5, zorder=3)
ax.plot([20.5, 25.5], [24.5, 28.0], color='#5C3A21', lw=2.5, zorder=3)

# 3. PRZYSTROJONA CHOINKA ZA MIKOŁAJEM (x ~ 76)
# Pień i stojak
ax.add_patch(patches.Rectangle((73.5, 10), 5.0, 6.5, facecolor='#5C3A21', zorder=2))
ax.add_patch(patches.Rectangle((70.5, 9.5), 11.0, 1.5, facecolor='#3E2716', zorder=2))

# Trzy piętra gałęzi (trójkąty)
tree_tiers = [
    ([[61, 16], [91, 16], [76, 30]], '#1B5E20'),
    ([[63.5, 25], [88.5, 25], [76, 39]], '#237027'),
    ([[66.5, 34], [85.5, 34], [76, 47.5]], '#2E8532'),
]
for verts, col in tree_tiers:
    ax.add_patch(patches.Polygon(verts, closed=True, facecolor=col, edgecolor='#144718', lw=1.2, zorder=3))

# Gwiazda na czubku choinki
star_pts = []
cx, cy, r_out, r_in = 76.0, 49.0, 3.2, 1.3
for i in range(10):
    angle = np.deg2rad(90 + i * 36)
    r = r_out if i % 2 == 0 else r_in
    star_pts.append([cx + r * np.cos(angle), cy + r * np.sin(angle)])
ax.add_patch(patches.Polygon(star_pts, closed=True, facecolor='#FFD166', edgecolor='#F4A261', lw=1, zorder=5))

# Bombki i łańcuch świetlny na choince
ornaments = [
    (68, 18.5, '#E63946'), (75, 17.5, '#FFD166'), (83, 18.0, '#4CC9F0'),
    (71, 22.5, '#FFBE0B'), (79, 22.0, '#E63946'), (85, 21.5, '#A8DADC'),
    (69, 27.5, '#4CC9F0'), (76, 28.0, '#E63946'), (82, 27.0, '#FFD166'),
    (72, 36.5, '#E63946'), (79, 36.0, '#4CC9F0'), (76, 41.5, '#FFD166'),
]
for ox, oy, ocol in ornaments:
    ax.add_patch(patches.Circle((ox, oy), 1.15, facecolor=ocol, edgecolor='white', lw=0.6, zorder=4))

# Girlanda
ax.plot([64, 76, 88], [24.5, 20.0, 24.5], color='#FFD166', ls='--', lw=1.8, zorder=4)
ax.plot([67, 76, 85], [33.5, 29.0, 33.5], color='#FFD166', ls='--', lw=1.8, zorder=4)

# 4. ŚWIĘTY MIKOŁAJ (x ~ 44)
sx = 44.0

# Buty
ax.add_patch(patches.Ellipse((sx - 5.2, 12.2), 6.2, 3.0, facecolor='#1D1E22', zorder=5))
ax.add_patch(patches.Ellipse((sx + 5.2, 12.2), 6.2, 3.0, facecolor='#1D1E22', zorder=5))
ax.add_patch(patches.Rectangle((sx - 7.3, 12.5), 4.2, 3.0, facecolor='#1D1E22', zorder=5))
ax.add_patch(patches.Rectangle((sx + 3.1, 12.5), 4.2, 3.0, facecolor='#1D1E22', zorder=5))

# Czerwony strój (płaszcz / tułów)
ax.add_patch(patches.Polygon(
    [[sx - 11.5, 15.0], [sx + 11.5, 15.0], [sx + 8.5, 34.0], [sx - 8.5, 34.0]],
    closed=True, facecolor='#D62828', edgecolor='#9E1B1B', lw=1.5, zorder=5
))

# Białe obszycie futrzane płaszcza
ax.add_patch(patches.Rectangle((sx - 11.8, 14.5), 23.6, 2.2, facecolor='#F8F9FA', edgecolor='#CED4DA', lw=0.8, zorder=6))
ax.add_patch(patches.Rectangle((sx - 1.5, 16.7), 3.0, 17.3, facecolor='#F8F9FA', edgecolor='#CED4DA', lw=0.8, zorder=6))

# Czarny pas ze złotą klamrą
ax.add_patch(patches.Rectangle((sx - 9.3, 22.0), 18.6, 2.8, facecolor='#1D1E22', zorder=6))
ax.add_patch(patches.Rectangle((sx - 2.3, 21.5), 4.6, 3.8, fill=False, edgecolor='#FFB703', lw=2.2, zorder=7))

# Guziki na płaszczu
for gy in [27.5, 31.0]:
    ax.add_patch(patches.Circle((sx, gy), 0.75, facecolor='#1D1E22', zorder=7))

# Ręce i białe rękawiczki
ax.add_patch(patches.Polygon([[sx - 8.5, 30.0], [sx - 14.0, 24.0], [sx - 11.0, 22.0], [sx - 6.5, 27.0]], closed=True, facecolor='#D62828', edgecolor='#9E1B1B', lw=1.2, zorder=5))
ax.add_patch(patches.Polygon([[sx + 8.5, 30.0], [sx + 14.0, 24.0], [sx + 11.0, 22.0], [sx + 6.5, 27.0]], closed=True, facecolor='#D62828', edgecolor='#9E1B1B', lw=1.2, zorder=5))
ax.add_patch(patches.Circle((sx - 13.5, 23.0), 1.8, facecolor='#F8F9FA', zorder=6))
ax.add_patch(patches.Circle((sx + 13.5, 23.0), 1.8, facecolor='#F8F9FA', zorder=6))

# Głowa i broda (Dynamiczna zmiana koloru skóry)
ax.add_patch(patches.Circle((sx, 39.0), 4.5, facecolor=skin_color, zorder=5)) # twarz
ax.add_patch(patches.Polygon([[sx - 4.8, 38.0], [sx + 4.8, 38.0], [sx, 30.0]], closed=True, facecolor='#F8F9FA', zorder=6)) # broda
ax.add_patch(patches.Rectangle((sx - 4.5, 37.0), 9.0, 1.5, facecolor='#F8F9FA', zorder=6)) # wąsy

# Oczy i nos Mikołaja
ax.add_patch(patches.Circle((sx - 1.5, 39.5), 0.4, facecolor='#1D1E22', zorder=7))
ax.add_patch(patches.Circle((sx + 1.5, 39.5), 0.4, facecolor='#1D1E22', zorder=7))
ax.add_patch(patches.Circle((sx, 38.5), 0.7, facecolor='#FF8A8A', zorder=7))

# Czapka Mikołaja
ax.add_patch(patches.Polygon([[sx - 4.7, 42.0], [sx + 4.7, 42.0], [sx, 49.0]], closed=True, facecolor='#D62828', zorder=6))
ax.add_patch(patches.Rectangle((sx - 5.0, 41.2), 10.0, 1.6, facecolor='#F8F9FA', zorder=7)) # usunięto rx/ry dla kompatybilności
ax.add_patch(patches.Circle((sx, 49.5), 1.3, facecolor='#F8F9FA', zorder=7)) # pompon

# 5. GENEROWANIE PREZENTÓW DLA MIKOŁAJA
# Współrzędne i kolory paczek prezentów
present_presets = [
    {"x": 30.0, "y": 11.5, "width": 3.5, "height": 3.5, "color": "#D62828", "ribbon": "#FFB703"},
    {"x": 34.5, "y": 11.0, "width": 4.5, "height": 4.5, "color": "#003049", "ribbon": "#FDF0D5"},
    {"x": 27.0, "y": 11.0, "width": 4.0, "height": 3.0, "color": "#F77F00", "ribbon": "#003049"},
    {"x": 55.0, "y": 11.0, "width": 5.0, "height": 4.0, "color": "#2A9D8F", "ribbon": "#E76F51"},
    {"x": 61.0, "y": 11.2, "width": 3.5, "height": 3.5, "color": "#9B5DE5", "ribbon": "#F15BB5"}
]

for idx in range(min(num_presents, len(present_presets))):
    p = present_presets[idx]
    # Paczka
    ax.add_patch(patches.Rectangle((p["x"], p["y"]), p["width"], p["height"], facecolor=p["color"], edgecolor='#1D1E22', lw=0.8, zorder=6))
    # Wstążka pionowa
    ax.add_patch(patches.Rectangle((p["x"] + p["width"]/2 - 0.3, p["y"]), 0.6, p["height"], facecolor=p["ribbon"], zorder=7))
    # Wstążka pozioma
    ax.add_patch(patches.Rectangle((p["x"], p["y"] + p["height"]/2 - 0.3), p["width"], 0.6, facecolor=p["ribbon"], zorder=7))

# Wyświetlanie wykresu w aplikacji Streamlit
st.pyplot(fig)
