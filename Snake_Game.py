"""
Snake Game - Versão Gráfica com Tkinter (built-in, sem dependências extras)
Bonita, suave, sem travamentos, com efeitos visuais
"""
import tkinter as tk
from tkinter import font as tkfont
import random
import json
import sys
import math
from pathlib import Path

# ──────────────────────────────────────────────
# Configurações
# ──────────────────────────────────────────────
CELL_SIZE = 24
GRID_W, GRID_H = 32, 24          # 32x24 células = 768x576
WIDTH, HEIGHT = GRID_W * CELL_SIZE, GRID_H * CELL_SIZE
FPS = 60
INITIAL_SPEED = 8                # ticks por segundo
SPEED_INCREMENT = 0.4

# Cores (tema escuro neon)
BG_COLOR = "#121218"
GRID_COLOR = "#1e1e28"
SNAKE_HEAD = "#00ff8c"
SNAKE_BODY = "#00dc78"
SNAKE_TAIL = "#00b464"
FOOD_COLOR = "#ff3c5a"
FOOD_GLOW = "#ff6482"
TEXT_COLOR = "#dcdce6"
TEXT_DIM = "#78788c"
ACCENT = "#00ff8c"

HIGHSCORE_FILE = Path(__file__).with_name("highscore.json")

# ──────────────────────────────────────────────
# Utilitários
# ──────────────────────────────────────────────
def load_highscore():
    try:
        return json.loads(HIGHSCORE_FILE.read_text()).get("highscore", 0)
    except:
        return 0

def save_highscore(score):
    try:
        HIGHSCORE_FILE.write_text(json.dumps({"highscore": score}))
    except:
        pass

def lerp_color(c1, c2, t):
    r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
    r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
    r = int(r1 + (r2 - r1) * t)
    g = int(g1 + (g2 - g1) * t)
    b = int(b1 + (b2 - b1) * t)
    return f"#{r:02x}{g:02x}{b:02x}"

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hex(r, g, b):
    return f"#{r:02x}{g:02x}{b:02x}"

# ──────────────────────────────────────────────
# Classe Principal
# ──────────────────────────────────────────────
class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🐍 Snake Game")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_COLOR)

        self.center_window()

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                                bg=BG_COLOR, highlightthickness=0)
        self.canvas.pack(padx=10, pady=10)

        self.font_lg = tkfont.Font(family="Segoe UI", size=32, weight="bold")
        self.font_md = tkfont.Font(family="Segoe UI", size=20, weight="bold")
        self.font_sm = tkfont.Font(family="Consolas", size=14)
        self.font_hud = tkfont.Font(family="Consolas", size=12)

        self.highscore = load_highscore()
        self.reset()

        self.food_pulse = 0
        self.screen_shake = 0
        self.particles = []
        self.shake_offset = (0, 0)

        self.root.bind("<KeyPress>", self.on_key_press)
        self.root.focus_set()

        self.last_time = 0
        self.running = True
        self.game_loop()

    def center_window(self):
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (WIDTH + 20) // 2
        y = (self.root.winfo_screenheight() // 2) - (HEIGHT + 50) // 2
        self.root.geometry(f"{WIDTH + 20}x{HEIGHT + 60}+{x}+{y}")

    def reset(self):
        cx, cy = GRID_W // 2, GRID_H // 2
        self.snake = [(cx, cy), (cx-1, cy), (cx-2, cy)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.score = 0
        self.game_over = False
        self.won = False
        self.speed = INITIAL_SPEED
        self.tick_timer = 0
        self.spawn_food()

    def spawn_food(self):
        empty = [(x, y) for x in range(GRID_W) for y in range(GRID_H)
                 if (x, y) not in self.snake]
        if not empty:
            self.won = True
            return
        self.food = random.choice(empty)
        self.food_pulse = 0

    def on_key_press(self, event):
        key = event.keysym.lower()

        if key in ("q", "escape"):
            self.root.quit()
            return

        if key == "r" and (self.game_over or self.won):
            self.reset()
            return

        if self.game_over or self.won:
            return

        dir_map = {
            "w": (0, -1), "up": (0, -1),
            "s": (0, 1), "down": (0, 1),
            "a": (-1, 0), "left": (-1, 0),
            "d": (1, 0), "right": (1, 0),
        }

        if key in dir_map:
            new_dir = dir_map[key]
            if new_dir != (-self.direction[0], -self.direction[1]):
                self.next_direction = new_dir

    def game_loop(self):
        if not self.running:
            return

        current_time = self.root.tk.call('clock', 'milliseconds') / 1000.0
        dt = current_time - self.last_time if self.last_time > 0 else 1/60
        self.last_time = current_time

        dt = min(dt, 0.1)

        self.update(dt)
        self.render()

        self.root.after(int(1000 / FPS), self.game_loop)

    def update(self, dt):
        if self.game_over or self.won:
            self.food_pulse += dt * 3
            for p in self.particles[:]:
                p["life"] -= dt
                p["pos"] = (p["pos"][0] + p["vel"][0] * dt,
                           p["pos"][1] + p["vel"][1] * dt)
                p["vel"] = (p["vel"][0] * 0.98, p["vel"][1] * 0.98 + 200 * dt)
                if p["life"] <= 0:
                    self.particles.remove(p)

            if self.screen_shake > 0:
                self.screen_shake = max(0, self.screen_shake - dt * 15)
            return

        self.food_pulse += dt * 4
        self.tick_timer += dt
        tick_interval = 1.0 / self.speed

        if self.tick_timer >= tick_interval:
            self.tick_timer -= tick_interval
            self.tick()

        for p in self.particles[:]:
            p["life"] -= dt
            p["pos"] = (p["pos"][0] + p["vel"][0] * dt,
                       p["pos"][1] + p["vel"][1] * dt)
            p["vel"] = (p["vel"][0] * 0.95, p["vel"][1] * 0.95 + 150 * dt)
            if p["life"] <= 0:
                self.particles.remove(p)

        if self.screen_shake > 0:
            self.screen_shake = max(0, self.screen_shake - dt * 15)
            self.shake_offset = (
                random.uniform(-self.screen_shake, self.screen_shake),
                random.uniform(-self.screen_shake, self.screen_shake)
            )
        else:
            self.shake_offset = (0, 0)

    def tick(self):
        self.direction = self.next_direction
        dx, dy = self.direction
        hx, hy = self.snake[0]
        new_head = (hx + dx, hy + dy)

        if not (0 <= new_head[0] < GRID_W and 0 <= new_head[1] < GRID_H):
            self.die()
            return

        if new_head in self.snake:
            self.die()
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 10
            if self.score > self.highscore:
                self.highscore = self.score
                save_highscore(self.highscore)
            self.spawn_food()
            self.speed = min(25, self.speed + SPEED_INCREMENT)
            self.create_food_particles()
            self.screen_shake = 3
        else:
            self.snake.pop()

    def die(self):
        self.game_over = True
        self.screen_shake = 12
        self.create_death_particles()

    def create_food_particles(self):
        fx, fy = self.food
        cx = fx * CELL_SIZE + CELL_SIZE // 2
        cy = fy * CELL_SIZE + CELL_SIZE // 2
        for _ in range(12):
            angle = random.uniform(0, 6.28)
            speed = random.uniform(80, 200)
            self.particles.append({
                "pos": (cx, cy),
                "vel": (speed * math.cos(angle), speed * math.sin(angle)),
                "life": random.uniform(0.4, 0.8),
                "color": FOOD_COLOR,
                "size": random.uniform(3, 6)
            })

    def create_death_particles(self):
        hx, hy = self.snake[0]
        cx = hx * CELL_SIZE + CELL_SIZE // 2
        cy = hy * CELL_SIZE + CELL_SIZE // 2
        for _ in range(30):
            angle = random.uniform(0, 6.28)
            speed = random.uniform(100, 300)
            self.particles.append({
                "pos": (cx, cy),
                "vel": (speed * math.cos(angle), speed * math.sin(angle)),
                "life": random.uniform(0.6, 1.2),
                "color": SNAKE_HEAD,
                "size": random.uniform(4, 8)
            })

    # ──────────────────────────────────────────────
    # Renderização
    # ──────────────────────────────────────────────
    def render(self):
        self.canvas.delete("all")

        sx, sy = self.shake_offset

        self.draw_grid(sx, sy)
        self.draw_food(sx, sy)
        self.draw_snake(sx, sy)
        self.draw_particles(sx, sy)
        self.draw_hud()

        if self.game_over or self.won:
            self.draw_overlay()

    def draw_grid(self, sx, sy):
        for x in range(0, WIDTH, CELL_SIZE):
            self.canvas.create_line(x + sx, sy, x + sx, HEIGHT + sy,
                                   fill=GRID_COLOR, width=1)
        for y in range(0, HEIGHT, CELL_SIZE):
            self.canvas.create_line(sx, y + sy, WIDTH + sx, y + sy,
                                   fill=GRID_COLOR, width=1)

    def draw_food(self, sx, sy):
        fx, fy = self.food
        cx = fx * CELL_SIZE + CELL_SIZE // 2 + sx
        cy = fy * CELL_SIZE + CELL_SIZE // 2 + sy

        pulse = math.sin(self.food_pulse) * 0.15 + 1.0
        radius = int(CELL_SIZE // 2 * 0.7 * pulse)

        glow_colors = ["#ff4d6a", "#ff5a75", "#ff6b82"]
        for i, glow_color in enumerate(glow_colors):
            r = radius + i * 4
            self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r,
                                   outline=glow_color, width=2)

        self.canvas.create_oval(cx - radius, cy - radius, cx + radius, cy + radius,
                               fill=FOOD_COLOR, outline="#ffb4ba", width=2)
        self.canvas.create_oval(cx - radius//2, cy - radius//2,
                               cx + radius//2, cy + radius//2,
                               fill="#ffb4ba", outline="")

    def draw_snake(self, sx, sy):
        for i, (seg_x, seg_y) in enumerate(self.snake):
            x = seg_x * CELL_SIZE + sx
            y = seg_y * CELL_SIZE + sy

            margin = 1
            rect_coords = (x + margin, y + margin,
                          x + CELL_SIZE - margin, y + CELL_SIZE - margin)

            t = i / max(1, len(self.snake) - 1)
            color = lerp_color(SNAKE_HEAD, SNAKE_TAIL, t)

            if i == 0:
                self.canvas.create_rectangle(*rect_coords,
                                           fill=color, outline="", width=0)
                eye_color = "#0a0a0a"
                if self.direction == (1, 0):      # Direita
                    self.canvas.create_oval(x + CELL_SIZE - 10, y + 7,
                                           x + CELL_SIZE - 4, y + 13,
                                           fill=eye_color, outline="")
                    self.canvas.create_oval(x + CELL_SIZE - 10, y + CELL_SIZE - 13,
                                           x + CELL_SIZE - 4, y + CELL_SIZE - 7,
                                           fill=eye_color, outline="")
                elif self.direction == (-1, 0):   # Esquerda
                    self.canvas.create_oval(x + 4, y + 7, x + 10, y + 13,
                                           fill=eye_color, outline="")
                    self.canvas.create_oval(x + 4, y + CELL_SIZE - 13,
                                           x + 10, y + CELL_SIZE - 7,
                                           fill=eye_color, outline="")
                elif self.direction == (0, -1):   # Cima
                    self.canvas.create_oval(x + 7, y + 4, x + 13, y + 10,
                                           fill=eye_color, outline="")
                    self.canvas.create_oval(x + CELL_SIZE - 13, y + 4,
                                           x + CELL_SIZE - 7, y + 10,
                                           fill=eye_color, outline="")
                else:                             # Baixo
                    self.canvas.create_oval(x + 7, y + CELL_SIZE - 10,
                                           x + 13, y + CELL_SIZE - 4,
                                           fill=eye_color, outline="")
                    self.canvas.create_oval(x + CELL_SIZE - 13, y + CELL_SIZE - 10,
                                           x + CELL_SIZE - 7, y + CELL_SIZE - 4,
                                           fill=eye_color, outline="")
            else:
                self.canvas.create_rectangle(*rect_coords,
                                           fill=color, outline="", width=0)

    def draw_particles(self, sx, sy):
        for p in self.particles:
            alpha_ratio = max(0, min(1, p["life"] / 1.0))
            r, g, b = hex_to_rgb(p["color"])
            brightness = 0.3 + 0.7 * alpha_ratio
            r = max(0, min(255, int(r * brightness + 255 * (1 - brightness))))
            g = max(0, min(255, int(g * brightness + 255 * (1 - brightness))))
            b = max(0, min(255, int(b * brightness + 255 * (1 - brightness))))
            color = rgb_to_hex(r, g, b)

            size = max(1, p["size"] * alpha_ratio)
            px, py = p["pos"][0] + sx, p["pos"][1] + sy
            self.canvas.create_oval(px - size, py - size, px + size, py + size,
                                   fill=color, outline="")

    def draw_hud(self):
        self.canvas.create_text(20, 20, anchor="nw",
                               text=f"SCORE: {self.score}",
                               fill=TEXT_COLOR, font=self.font_md)

        self.canvas.create_text(20, 50, anchor="nw",
                               text=f"BEST: {self.highscore}",
                               fill=TEXT_DIM, font=self.font_sm)

        speed_pct = (self.speed - INITIAL_SPEED) / (25 - INITIAL_SPEED)
        bar_w = 120
        bar_x = WIDTH - 20 - bar_w
        bar_y = 20
        self.canvas.create_rectangle(bar_x, bar_y, bar_x + bar_w, bar_y + 10,
                                   fill=GRID_COLOR, outline="", width=0)
        self.canvas.create_rectangle(bar_x, bar_y, bar_x + int(bar_w * speed_pct), bar_y + 10,
                                   fill=ACCENT, outline="", width=0)
        self.canvas.create_text(bar_x, bar_y + 14, anchor="nw",
                               text="SPEED", fill=TEXT_DIM, font=self.font_sm)

    def draw_overlay(self):
        self.canvas.create_rectangle(0, 0, WIDTH, HEIGHT,
                                   fill="#121218", outline="",
                                   stipple="gray50")

        if self.won:
            title = "🎉  VITÓRIA!  🎉"
            subtitle = "Tabuleiro completado!"
            color = ACCENT
        else:
            title = "☠️  GAME OVER  ☠️"
            subtitle = f"Pontuação final: {self.score}"
            color = FOOD_COLOR

        cx = WIDTH // 2
        cy = HEIGHT // 2 - 30

        self.canvas.create_text(cx, cy,
                               text=title, fill=color, font=self.font_lg)
        self.canvas.create_text(cx, cy + 50,
                               text=subtitle, fill=TEXT_COLOR, font=self.font_md)
        self.canvas.create_text(cx, cy + 100,
                               text="R = Reiniciar    Q/ESC = Sair",
                               fill=TEXT_DIM, font=self.font_sm)


# ──────────────────────────────────────────────
# Entry Point
# ──────────────────────────────────────────────
def main():
    root = tk.Tk()
    game = SnakeGame(root)
    root.mainloop()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Erro: {e}")
        import traceback
        traceback.print_exc()
        input("Pressione Enter para sair...")