import math
import os
import random
import struct
import tempfile
import tkinter as tk
import wave

try:
    import winsound

    K_HAS_WINSOUND = True
except ImportError:
    K_HAS_WINSOUND = False


class TorresHanoiPastel3D:
    def __init__(self, v_root):
        self.root = v_root
        self.root.title("Torres de Hanoi 3D - Antartida, Pinguino Bonis y Nueva Musica")
        self.root.geometry("1200x740")
        self.root.minsize(1020, 650)
        self.root.configure(bg="#F2FAFF")

        # Paleta pastel antartica (hielo, rosa polar, lila aurora, menta glacial)
        self.bg_main = "#F2FAFF"
        self.bg_panel = "#DCEEFB"
        self.bg_canvas = "#F7FCFF"
        self.bg_side = "#EEF7FE"
        self.accent_rose = "#F06292"
        self.accent_lilac = "#9575CD"
        self.accent_mint = "#26A69A"
        self.accent_peach = "#FF9E80"
        self.accent_sky = "#5C9CE6"
        self.text_ink = "#243B53"
        self.rod_pastel = "#7EC8E3"
        self.base_pastel = "#B8E1FF"

        # Paleta de discos cilindricos 3D: (cuerpo cilindrico, sombra 3D, tapa superior iluminada)
        self.disk_3d_palette = [
            ("#FF9EBB", "#CC5E80", "#FFE0EA"),
            ("#B3E5FC", "#6BA8C7", "#E6F7FF"),
            ("#FFD180", "#C98D34", "#FFF0CC"),
            ("#A5F3E3", "#58A899", "#E0FCF6"),
            ("#E1BEE7", "#9C6EA6", "#F8ECFA"),
            ("#C5CAE9", "#7E85B5", "#EAEDFF"),
            ("#FFCCBC", "#C48774", "#FFE9E0"),
            ("#F48FB1", "#B35275", "#FFD6E5"),
            ("#80DEEA", "#4397A3", "#D4F8FC"),
            ("#Dcedc8", "#8EA872", "#F3FAEB"),
        ]

        self.confetti_colors = [
            "#FF80AB",
            "#80DEEA",
            "#CE93D8",
            "#FFD180",
            "#A5F3E3",
            "#90CAF9",
            "#F48FB1",
        ]

        self.num_disks = 3
        self.towers = {"A": [], "B": [], "C": []}
        self.disk_items = {}
        self.disk_to_tower = {}
        self.moves_queue = []
        self.trace_steps = []
        self.manual_history = []
        self.trace_cards = []
        self.active_trace_idx = 0
        self.move_count = 0
        self.is_animating = False
        self.auto_mode = False
        self.victory_shown = False
        self.sound_enabled = True
        self.music_enabled = True
        self.music_wav_path = None
        self.job_id = None
        self.ambient_id = None

        self.char_x = 180.0
        self.char_y = 480.0
        self.hop_phase = 0.0
        self.current_hop = 0.0
        self.tail_phase = 0.0
        self.aurora_phase = 0.0
        self.blink_timer = 0
        self.is_blinking = False
        self.celebrate_hop = 0.0
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0
        self.hover_tower = None
        self.confetti_particles = []

        self.clouds = [
            {"x": 120.0, "y": 48.0, "speed": 0.42, "scale": 1.0},
            {"x": 420.0, "y": 38.0, "speed": 0.30, "scale": 0.85},
            {"x": 690.0, "y": 56.0, "speed": 0.48, "scale": 1.1},
        ]
        self.snowflakes = [
            {
                "x": random.uniform(20.0, 760.0),
                "y": random.uniform(10.0, 420.0),
                "r": random.uniform(2.0, 4.3),
                "vy": random.uniform(0.9, 2.2),
                "sway": random.uniform(0.0, math.pi * 2.0),
                "speed_sway": random.uniform(0.04, 0.09),
            }
            for _ in range(36)
        ]

        self._build_ui()
        self._bind_mouse_events()
        self._init_background_music()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.root.after(50, self.prepare_session)
        self._start_ambient_loop()

    def _build_new_music_wav(self, v_filepath):
        """Genera una nueva melodia cristalina antartica en bucle."""
        v_sample_rate = 22050
        v_note_dur = 0.21
        v_samples_per_note = int(v_sample_rate * v_note_dur)

        # Nueva melodia alegre estilo carillon polar (Do mayor / La menor / Fa mayor / Sol mayor)
        v_melody = [
            523.25, 659.25, 783.99, 1046.50, 880.00, 783.99,
            659.25, 880.00, 783.99, 659.25, 587.33, 659.25,
            698.46, 880.00, 1046.50, 987.77, 880.00, 698.46,
            783.99, 987.77, 1174.66, 1046.50, 783.99, 659.25,
        ]

        v_frames = bytearray()
        for v_freq in v_melody:
            for v_i in range(v_samples_per_note):
                v_t = v_i / v_sample_rate
                v_env = math.sin(math.pi * (v_i / v_samples_per_note)) ** 0.85
                v_val = (
                    0.55 * math.sin(2.0 * math.pi * v_freq * v_t)
                    + 0.30 * math.sin(2.0 * math.pi * (v_freq * 2.0) * v_t)
                    + 0.15 * math.sin(2.0 * math.pi * (v_freq * 0.5) * v_t)
                )
                v_sample = int(max(-1.0, min(1.0, v_val * v_env * 0.12)) * 32767)
                v_frames.extend(struct.pack("<h", v_sample))

        with wave.open(v_filepath, "wb") as v_wf:
            v_wf.setnchannels(1)
            v_wf.setsampwidth(2)
            v_wf.setframerate(v_sample_rate)
            v_wf.writeframes(bytes(v_frames))

    def _init_background_music(self):
        if not K_HAS_WINSOUND:
            return
        try:
            v_fd, v_path = tempfile.mkstemp(suffix=".wav", prefix="hanoi_antartida_music_")
            os.close(v_fd)
            self._build_new_music_wav(v_path)
            self.music_wav_path = v_path
            if self.music_enabled:
                self._play_background_music()
        except OSError:
            self.music_wav_path = None

    def _play_background_music(self):
        if not K_HAS_WINSOUND or not self.music_wav_path or not os.path.exists(self.music_wav_path):
            return
        try:
            winsound.PlaySound(
                self.music_wav_path,
                winsound.SND_FILENAME | winsound.SND_LOOP | winsound.SND_ASYNC,
            )
        except RuntimeError:
            pass

    def _stop_background_music(self):
        if not K_HAS_WINSOUND:
            return
        try:
            winsound.PlaySound(None, winsound.SND_PURGE)
        except RuntimeError:
            pass

    def toggle_music(self):
        self.music_enabled = not self.music_enabled
        if self.music_enabled:
            self.music_btn.config(text="Musica: ON", bg="#7E57C2")
            self._play_background_music()
        else:
            self.music_btn.config(text="Musica: OFF", bg="#90A4AE")
            self._stop_background_music()

    def _on_close(self):
        self._stop_background_music()
        if self.music_wav_path and os.path.exists(self.music_wav_path):
            try:
                os.remove(self.music_wav_path)
            except OSError:
                pass
        self.root.destroy()

    def _play_tone(self, v_freq, v_duration_ms):
        if not self.sound_enabled or not K_HAS_WINSOUND:
            return
        if self.auto_mode and self.num_disks >= 8:
            return
        try:
            winsound.Beep(int(v_freq), int(v_duration_ms))
        except RuntimeError:
            pass

    def _play_victory_fanfare(self):
        if not self.sound_enabled or not K_HAS_WINSOUND:
            return
        v_notes = [(523, 105), (659, 105), (784, 105), (1046, 210)]
        for v_idx, (v_freq, v_dur) in enumerate(v_notes):
            self.root.after(v_idx * 120, lambda v_f=v_freq, v_d=v_dur: self._play_tone(v_f, v_d))

    def toggle_sound(self):
        self.sound_enabled = not self.sound_enabled
        if self.sound_enabled:
            self.sound_btn.config(text="Sonido: ON", bg="#26A69A")
            self._play_tone(660, 80)
        else:
            self.sound_btn.config(text="Sonido: OFF", bg="#90A4AE")

    def _build_ui(self):
        v_header = tk.Frame(self.root, bg=self.bg_panel, pady=10, padx=20)
        v_header.pack(fill="x")

        tk.Label(
            v_header,
            text="Torres de Hanoi 3D - Antartida & Pinguino (1 a 20 Discos)",
            font=("TkDefaultFont", 14, "bold"),
            bg=self.bg_panel,
            fg="#1B4965",
        ).pack(side="left")

        v_right_hdr = tk.Frame(v_header, bg=self.bg_panel)
        v_right_hdr.pack(side="right")

        self.counter_lbl = tk.Label(
            v_right_hdr,
            text="Paso: 0 / 7",
            font=("TkDefaultFont", 11, "bold"),
            bg=self.bg_panel,
            fg="#5E35B1",
        )
        self.counter_lbl.pack(side="left", padx=(0, 10))

        self.music_btn = tk.Button(
            v_right_hdr,
            text="Musica: ON",
            font=("TkDefaultFont", 9, "bold"),
            bg="#7E57C2",
            fg="white",
            activebackground="#5E35B1",
            activeforeground="white",
            relief="flat",
            padx=9,
            pady=4,
            command=self.toggle_music,
        )
        self.music_btn.pack(side="left", padx=(0, 6))

        self.sound_btn = tk.Button(
            v_right_hdr,
            text="Sonido: ON",
            font=("TkDefaultFont", 9, "bold"),
            bg="#26A69A",
            fg="white",
            activebackground="#00897B",
            activeforeground="white",
            relief="flat",
            padx=9,
            pady=4,
            command=self.toggle_sound,
        )
        self.sound_btn.pack(side="left", padx=(0, 6))

        tk.Button(
            v_right_hdr,
            text="Manual de Usuario",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.accent_sky,
            fg="white",
            activebackground="#4285D4",
            activeforeground="white",
            relief="flat",
            padx=10,
            pady=4,
            command=self.open_user_manual,
        ).pack(side="left")

        v_controls = tk.Frame(self.root, bg=self.bg_main, pady=8, padx=20)
        v_controls.pack(fill="x")

        tk.Label(
            v_controls,
            text="Discos (1-20):",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_main,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 5))

        self.disk_var = tk.IntVar(value=3)
        self.disk_spin = tk.Spinbox(
            v_controls,
            from_=1,
            to=20,
            width=4,
            textvariable=self.disk_var,
            font=("TkDefaultFont", 10),
            bg="#FFFFFF",
            fg=self.text_ink,
            command=self.on_disk_change,
        )
        self.disk_spin.pack(side="left", padx=(0, 12))

        tk.Label(
            v_controls,
            text="Velocidad:",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_main,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 5))

        self.speed_var = tk.IntVar(value=450)
        self.speed_scale = tk.Scale(
            v_controls,
            from_=50,
            to=1100,
            resolution=50,
            orient="horizontal",
            variable=self.speed_var,
            bg=self.bg_main,
            fg=self.text_ink,
            highlightthickness=0,
            troughcolor="#B8E1FF",
            length=115,
        )
        self.speed_scale.pack(side="left", padx=(0, 12))

        self.auto_btn = tk.Button(
            v_controls,
            text="Auto",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_rose,
            fg="white",
            activebackground=self.accent_lilac,
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.toggle_auto,
        )
        self.auto_btn.pack(side="left", padx=3)

        self.step_btn = tk.Button(
            v_controls,
            text="Siguiente Paso",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_mint,
            fg="white",
            activebackground="#00897B",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.run_single_step,
        )
        self.step_btn.pack(side="left", padx=3)

        self.reset_btn = tk.Button(
            v_controls,
            text="Reiniciar",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_lilac,
            fg="white",
            activebackground=self.accent_rose,
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.prepare_session,
        )
        self.reset_btn.pack(side="left", padx=3)

        v_main_body = tk.Frame(self.root, bg=self.bg_main, padx=20)
        v_main_body.pack(fill="both", expand=True, pady=(0, 8))

        v_left_pane = tk.Frame(v_main_body, bg=self.bg_main)
        v_left_pane.pack(side="left", fill="both", expand=True, padx=(0, 12))

        self.canvas = tk.Canvas(
            v_left_pane,
            bg=self.bg_canvas,
            highlightbackground="#90CAF9",
            highlightthickness=2,
            cursor="hand2",
        )
        self.canvas.pack(fill="both", expand=True)

        v_move_bar = tk.Frame(
            v_left_pane,
            bg=self.bg_side,
            pady=6,
            padx=10,
            highlightbackground="#90CAF9",
            highlightthickness=1,
        )
        v_move_bar.pack(fill="x", pady=(6, 0))

        tk.Label(
            v_move_bar,
            text="Desplazar Pinguino:",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.bg_side,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 6))

        v_btn_style = {
            "font": ("TkDefaultFont", 9, "bold"),
            "fg": "white",
            "relief": "flat",
            "padx": 8,
            "pady": 3,
        }

        tk.Button(
            v_move_bar, text="Izquierda", bg=self.accent_lilac,
            command=lambda: self.nudge_character(-28), **v_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            v_move_bar, text="Derecha", bg=self.accent_lilac,
            command=lambda: self.nudge_character(28), **v_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            v_move_bar, text="Subir", bg=self.accent_peach,
            command=lambda: self.adjust_lift(16), **v_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            v_move_bar, text="Bajar", bg=self.accent_peach,
            command=lambda: self.adjust_lift(-16), **v_btn_style
        ).pack(side="left", padx=(2, 10))

        tk.Button(
            v_move_bar, text="Ir Torre A", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("A"), **v_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            v_move_bar, text="Ir Torre B", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("B"), **v_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            v_move_bar, text="Ir Torre C", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("C"), **v_btn_style
        ).pack(side="left", padx=2)

        v_manual_bar = tk.Frame(
            v_left_pane,
            bg="#E3F2FD",
            pady=6,
            padx=10,
            highlightbackground="#80DEEA",
            highlightthickness=1,
        )
        v_manual_bar.pack(fill="x", pady=(4, 0))

        tk.Label(
            v_manual_bar,
            text="Modo Manual:",
            font=("TkDefaultFont", 9, "bold"),
            bg="#E3F2FD",
            fg="#1565C0",
        ).pack(side="left", padx=(0, 6))

        self.tower_var = tk.StringVar(value="A")
        for v_t_name in ("A", "B", "C"):
            tk.Radiobutton(
                v_manual_bar,
                text=f"Torre {v_t_name}",
                variable=self.tower_var,
                value=v_t_name,
                font=("TkDefaultFont", 9, "bold"),
                bg="#E3F2FD",
                fg=self.text_ink,
                selectcolor="#B3E5FC",
                command=lambda v_name=v_t_name: self.select_and_go_tower(v_name),
            ).pack(side="left", padx=3)

        self.pick_btn = tk.Button(
            v_manual_bar,
            text="Tomar Disco",
            bg="#7E57C2",
            command=self.manual_pick_disk,
            **v_btn_style,
        )
        self.pick_btn.pack(side="left", padx=(8, 3))

        self.drop_btn = tk.Button(
            v_manual_bar,
            text="Soltar en Torre",
            bg="#26A69A",
            command=self.manual_drop_disk,
            **v_btn_style,
        )
        self.drop_btn.pack(side="left", padx=3)

        v_side_pane = tk.Frame(
            v_main_body,
            width=360,
            bg=self.bg_side,
            highlightbackground="#90CAF9",
            highlightthickness=2,
        )
        v_side_pane.pack(side="right", fill="y")
        v_side_pane.pack_propagate(False)

        tk.Label(
            v_side_pane,
            text="Prueba de Escritorio (Traza)",
            font=("TkDefaultFont", 11, "bold"),
            bg=self.bg_panel,
            fg="#1B4965",
            pady=8,
        ).pack(fill="x")

        self.trace_canvas = tk.Canvas(
            v_side_pane,
            bg="#FFFFFF",
            highlightthickness=0,
        )
        self.trace_scrollbar = tk.Scrollbar(
            v_side_pane,
            orient="vertical",
            command=self.trace_canvas.yview,
        )
        self.trace_inner = tk.Frame(self.trace_canvas, bg="#FFFFFF", padx=8, pady=8)

        self.trace_inner.bind(
            "<Configure>",
            lambda v_e: self.trace_canvas.configure(scrollregion=self.trace_canvas.bbox("all")),
        )
        self.trace_canvas.create_window((0, 0), window=self.trace_inner, anchor="nw")
        self.trace_canvas.configure(yscrollcommand=self.trace_scrollbar.set)

        self.trace_scrollbar.pack(side="right", fill="y")
        self.trace_canvas.pack(side="left", fill="both", expand=True)

        v_footer = tk.Frame(self.root, bg=self.bg_panel, pady=8, padx=20)
        v_footer.pack(fill="x")

        self.status_lbl = tk.Label(
            v_footer,
            text="Listo en la Antartida. Arrastra un disco 3D superior o guia al pinguino 3D.",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_panel,
            fg=self.text_ink,
        )
        self.status_lbl.pack(anchor="w")

    def _spawn_confetti(self):
        v_w_can = max(self.canvas.winfo_width(), 760)
        self.confetti_particles = []
        for _ in range(105):
            self.confetti_particles.append(
                {
                    "x": random.uniform(20.0, v_w_can - 20.0),
                    "y": random.uniform(-220.0, 20.0),
                    "vx": random.uniform(-1.8, 1.8),
                    "vy": random.uniform(2.4, 5.5),
                    "size": random.uniform(6.0, 11.5),
                    "angle": random.uniform(0.0, math.pi * 2.0),
                    "v_angle": random.uniform(-0.24, 0.24),
                    "color": random.choice(self.confetti_colors),
                }
            )

    def _update_confetti(self):
        if not self.confetti_particles:
            return
        v_w_can = max(self.canvas.winfo_width(), 760)
        v_h_can = max(self.canvas.winfo_height(), 450)
        for v_p in self.confetti_particles:
            v_p["x"] += v_p["vx"] + math.sin(v_p["angle"]) * 0.8
            v_p["y"] += v_p["vy"]
            v_p["angle"] += v_p["v_angle"]
            if v_p["y"] > v_h_can + 20:
                v_p["x"] = random.uniform(20.0, v_w_can - 20.0)
                v_p["y"] = random.uniform(-50.0, -10.0)

    def _draw_confetti(self):
        self.canvas.delete("confetti")
        for v_p in self.confetti_particles:
            v_cx, v_cy = v_p["x"], v_p["y"]
            v_r = v_p["size"] * 0.5
            v_w_factor = max(0.25, abs(math.cos(v_p["angle"])))
            v_rx = v_r * v_w_factor
            v_ry = v_r * 0.65
            self.canvas.create_rectangle(
                v_cx - v_rx, v_cy - v_ry, v_cx + v_rx, v_cy + v_ry,
                fill=v_p["color"], outline="", tags="confetti"
            )

    def _draw_victory_banner(self):
        self.canvas.delete("victory_banner")
        if not self.victory_shown:
            return

        v_w_can = max(self.canvas.winfo_width(), 760)
        v_h_can = max(self.canvas.winfo_height(), 450)
        v_box_w = min(450.0, v_w_can * 0.62)
        v_box_h = 152.0
        v_x1 = (v_w_can - v_box_w) / 2.0
        v_y1 = max(26.0, v_h_can * 0.16)
        v_x2 = v_x1 + v_box_w
        v_y2 = v_y1 + v_box_h

        self.canvas.create_rectangle(
            v_x1 + 5, v_y1 + 5, v_x2 + 5, v_y2 + 5,
            fill="#B3E5FC", outline="", tags="victory_banner"
        )
        self.canvas.create_rectangle(
            v_x1, v_y1, v_x2, v_y2,
            fill="#F7FCFF", outline="#0288D1", width=2.5, tags="victory_banner"
        )
        self.canvas.create_rectangle(
            v_x1, v_y1, v_x2, v_y1 + 34,
            fill="#E1F5FE", outline="#29B6F6", width=1.5, tags="victory_banner"
        )

        self.canvas.create_text(
            (v_x1 + v_x2) / 2.0,
            v_y1 + 17,
            text="FELICITACIONES - TORRE COMPLETADA",
            font=("TkDefaultFont", 11, "bold"),
            fill="#01579B",
            tags="victory_banner",
        )

        v_min_moves = (2 ** self.num_disks) - 1
        v_detail = f"Movimientos realizados: {self.move_count} (Minimo ideal: {v_min_moves})"
        self.canvas.create_text(
            (v_x1 + v_x2) / 2.0,
            v_y1 + 66,
            text=v_detail,
            font=("TkDefaultFont", 10, "bold"),
            fill=self.text_ink,
            tags="victory_banner",
        )
        self.canvas.create_text(
            (v_x1 + v_x2) / 2.0,
            v_y1 + 92,
            text="El pinguino celebro en la Antartida: todos los discos estan en C.",
            font=("TkDefaultFont", 9),
            fill="#5E35B1",
            tags="victory_banner",
        )

        v_btn_x1 = (v_x1 + v_x2) / 2.0 - 65
        v_btn_y1 = v_y1 + 112
        v_btn_x2 = (v_x1 + v_x2) / 2.0 + 65
        v_btn_y2 = v_y1 + 138
        v_btn_rect = self.canvas.create_rectangle(
            v_btn_x1, v_btn_y1, v_btn_x2, v_btn_y2,
            fill=self.accent_rose, outline="#AD1457", width=1.5, tags="victory_banner"
        )
        v_btn_txt = self.canvas.create_text(
            (v_btn_x1 + v_btn_x2) / 2.0,
            (v_btn_y1 + v_btn_y2) / 2.0,
            text="Jugar de Nuevo",
            font=("TkDefaultFont", 9, "bold"),
            fill="white",
            tags="victory_banner",
        )
        self.canvas.tag_bind(v_btn_rect, "<Button-1>", lambda v_e: self.prepare_session())
        self.canvas.tag_bind(v_btn_txt, "<Button-1>", lambda v_e: self.prepare_session())

    def _trigger_victory_celebration(self):
        if self.victory_shown:
            return
        self.victory_shown = True
        self.celebrate_hop = 22.0
        self._spawn_confetti()
        self._play_victory_fanfare()
        self._redraw_frame()

    def _start_ambient_loop(self):
        def tick():
            v_w_can = max(self.canvas.winfo_width(), 760)
            v_h_can = max(self.canvas.winfo_height(), 450)
            v_base_y = self._get_base_y()

            self.aurora_phase += 0.06
            for v_c in self.clouds:
                v_c["x"] += v_c["speed"]
                if v_c["x"] > v_w_can + 50:
                    v_c["x"] = -45.0

            for v_sf in self.snowflakes:
                v_sf["sway"] += v_sf["speed_sway"]
                v_sf["x"] += math.sin(v_sf["sway"]) * 0.75
                v_sf["y"] += v_sf["vy"]
                if v_sf["x"] < 0:
                    v_sf["x"] = v_w_can - 5.0
                elif v_sf["x"] > v_w_can:
                    v_sf["x"] = 5.0
                if v_sf["y"] > v_base_y + 12:
                    v_sf["x"] = random.uniform(15.0, max(120.0, v_w_can - 15.0))
                    v_sf["y"] = random.uniform(-25.0, -5.0)

            self._update_confetti()

            self.tail_phase += 0.30
            if self.celebrate_hop > 0:
                self.celebrate_hop = max(0.0, self.celebrate_hop - 2.0)

            self.blink_timer += 1
            if not self.is_blinking and self.blink_timer > 70:
                self.is_blinking = True
                self.blink_timer = 0
            elif self.is_blinking and self.blink_timer > 4:
                self.is_blinking = False
                self.blink_timer = 0

            if not self.is_animating and not self.dragging_with_mouse:
                self._redraw_frame()

            self.ambient_id = self.root.after(42, tick)

        self.ambient_id = self.root.after(42, tick)

    def _redraw_frame(self):
        self.char_y = self._get_base_y() - 5
        self.draw_scenery_and_towers()
        v_hop_total = max(self.current_hop, self.celebrate_hop)
        self.draw_character(
            self.char_x,
            self.char_y,
            hop_height=v_hop_total,
            carrying=self.carrying_disk is not None,
        )
        self._draw_confetti()
        self._draw_victory_banner()

    def _bind_mouse_events(self):
        self.canvas.bind("<ButtonPress-1>", self._on_mouse_down)
        self.canvas.bind("<B1-Motion>", self._on_mouse_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_mouse_up)

    def _nearest_tower_to_x(self, v_x):
        v_rod_x = self._get_rod_x()
        return min(v_rod_x.keys(), key=lambda v_name: abs(v_rod_x[v_name] - v_x))

    def _on_mouse_down(self, v_event):
        if self.is_animating or self.auto_mode:
            return

        if self.carrying_disk is not None and not self.dragging_with_mouse:
            dst = self._nearest_tower_to_x(v_event.x)
            self.tower_var.set(dst)
            self.manual_drop_disk()
            return

        v_clicked = self.canvas.find_overlapping(v_event.x - 2, v_event.y - 2, v_event.x + 2, v_event.y + 2)
        v_target_disk = None
        for v_item_id in reversed(v_clicked):
            for v_disk_size, v_parts in self.disk_items.items():
                if v_item_id in v_parts:
                    v_src_tower = self.disk_to_tower.get(v_disk_size)
                    if v_src_tower and self.towers[v_src_tower] and self.towers[v_src_tower][-1] == v_disk_size:
                        v_target_disk = v_disk_size
                        break
            if v_target_disk is not None:
                break

        if v_target_disk is None:
            v_near_tower = self._nearest_tower_to_x(v_event.x)
            self.select_and_go_tower(v_near_tower)
            return

        v_src_tower = self.disk_to_tower[v_target_disk]
        self.tower_var.set(v_src_tower)
        self.carrying_disk = self.towers[v_src_tower].pop()
        self.disk_to_tower.pop(self.carrying_disk, None)
        self.carrying_from = v_src_tower
        self.dragging_with_mouse = True
        self.celebrate_hop = 11.0
        self._play_tone(580, 55)

        self._update_mouse_drag_visuals(v_event.x, v_event.y)
        self.status_lbl.config(
            text=f"Arrastrando disco 3D {self.carrying_disk} desde Torre {v_src_tower}... Suelta sobre otra torre."
        )

    def _on_mouse_drag(self, v_event):
        if not self.dragging_with_mouse or self.carrying_disk is None:
            return
        self._update_mouse_drag_visuals(v_event.x, v_event.y)

    def _update_mouse_drag_visuals(self, v_mx, v_my):
        v_w_canvas = max(self.canvas.winfo_width(), 760)
        v_clamped_x = max(45.0, min(v_w_canvas - 45.0, float(v_mx)))
        v_nearest = self._nearest_tower_to_x(v_clamped_x)
        self.tower_var.set(v_nearest)
        self.hover_tower = v_nearest

        v_dx = (v_clamped_x - 38.0) - self.char_x
        if abs(v_dx) > 1.0:
            self.hop_phase += abs(v_dx) * 0.10
            self.char_x = max(35.0, min(v_w_canvas - 35.0, v_clamped_x - 38.0))
        v_hop = abs(math.sin(self.hop_phase)) * 18.0

        self.draw_scenery_and_towers(floating_x=v_clamped_x, floating_y=float(v_my))
        self.draw_character(self.char_x, self.char_y, hop_height=v_hop, carrying=True)
        self._draw_confetti()
        self._draw_victory_banner()

    def _on_mouse_up(self, v_event):
        if not self.dragging_with_mouse or self.carrying_disk is None:
            return

        dst = self._nearest_tower_to_x(v_event.x)
        self.tower_var.set(dst)
        self.hover_tower = None
        disk = self.carrying_disk
        src = self.carrying_from

        self.dragging_with_mouse = False
        self.carrying_disk = None
        self.carrying_from = None
        self.lifted_height = 0.0

        if self.towers[dst] and self.towers[dst][-1] < disk:
            self.towers[src].append(disk)
            self.current_hop = 0.0
            self.celebrate_hop = 6.0
            self._play_tone(240, 120)
            self._redraw_frame()
            self.status_lbl.config(
                text=f"No permitido: el disco {disk} es mas grande que el disco {self.towers[dst][-1]} en Torre {dst}."
            )
            return

        self.towers[dst].append(disk)
        if src != dst:
            self.move_count += 1
            self._play_tone(740, 65)
            self.manual_history.append(
                {
                    "step": self.move_count,
                    "desc": f"Mouse Disco {disk}: {src} -> {dst}",
                    "A": list(self.towers["A"]),
                    "B": list(self.towers["B"]),
                    "C": list(self.towers["C"]),
                }
            )
            self._append_manual_trace_card(self.manual_history[-1])

        v_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {v_total_moves}")
        self.current_hop = 0.0
        self.celebrate_hop = 13.0
        self._redraw_frame()

        if len(self.towers["C"]) == self.num_disks:
            self._trigger_victory_celebration()
            self.status_lbl.config(
                text=f"Felicitaciones. Completado con el mouse en {self.move_count} movimientos."
            )
        else:
            self.status_lbl.config(
                text=f"Disco 3D {disk} soltado en Torre {dst} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
            )

    def open_user_manual(self):
        v_win = tk.Toplevel(self.root)
        v_win.title("Manual de Usuario - Torres de Hanoi 3D Antartida")
        v_win.geometry("560x540")
        v_win.configure(bg="#F2FAFF")

        tk.Label(
            v_win,
            text="Manual de Usuario - Torres de Hanoi 3D",
            font=("TkDefaultFont", 13, "bold"),
            bg="#DCEEFB",
            fg="#1B4965",
            pady=10,
        ).pack(fill="x")

        v_txt_frame = tk.Frame(v_win, bg="#F2FAFF", padx=14, pady=10)
        v_txt_frame.pack(fill="both", expand=True)

        v_scroll = tk.Scrollbar(v_txt_frame, orient="vertical")
        v_text_box = tk.Text(
            v_txt_frame,
            wrap="word",
            font=("TkDefaultFont", 9),
            bg="#F7FCFF",
            fg=self.text_ink,
            padx=10,
            pady=10,
            yscrollcommand=v_scroll.set,
        )
        v_scroll.config(command=v_text_box.yview)

        v_manual_content = (
            "1. OBJETIVO DEL JUEGO\n"
            "Trasladar todos los discos cilindricos 3D (de 1 hasta 20) desde la Torre A hasta la Torre C:\n"
            "- Solo se puede mover un disco a la vez (el disco superior de cada torre).\n"
            "- Nunca se puede colocar un disco grande encima de uno mas pequeno.\n"
            "- El minimo de movimientos es (2^n) - 1.\n\n"
            "2. TEMATICA ANTARTICA Y PINGUINO 3D\n"
            "- Disfruta de aurora boreal, copos de nieve, icebergs 3D, discos cilindricos y un pinguino 3D animado.\n"
            "- Usa Musica: ON/OFF y Sonido: ON/OFF cuando quieras.\n\n"
            "3. MOVER CON EL MOUSE Y CONTROLES\n"
            "- Arrastra el disco superior de una torre con el clic izquierdo y sueltalo en otra torre.\n"
            "- Usa Auto, Siguiente Paso, Reiniciar o los botones de desplazamiento y modo manual.\n\n"
            "4. CELEBRACION FINAL\n"
            "- Al completar la Torre C aparecen el mensaje de felicitacion, confeti y fanfarria."
        )

        v_text_box.insert("1.0", v_manual_content)
        v_text_box.config(state="disabled")

        v_scroll.pack(side="right", fill="y")
        v_text_box.pack(side="left", fill="both", expand=True)

        tk.Button(
            v_win,
            text="Cerrar",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.accent_rose,
            fg="white",
            relief="flat",
            padx=14,
            pady=5,
            command=v_win.destroy,
        ).pack(pady=(0, 10))

    def _schedule(self, v_delay_ms, v_callback):
        if self.job_id is not None:
            try:
                self.root.after_cancel(self.job_id)
            except tk.TclError:
                pass
        self.job_id = self.root.after(max(1, int(v_delay_ms)), v_callback)

    def on_disk_change(self):
        if not self.is_animating:
            self.prepare_session()

    def _get_rod_x(self):
        v_w = self.canvas.winfo_width()
        if v_w < 200:
            v_w = 760
        return {"A": v_w * 0.22, "B": v_w * 0.50, "C": v_w * 0.78}

    def _get_base_y(self):
        v_h = self.canvas.winfo_height()
        if v_h < 200:
            v_h = 450
        return v_h - 78

    def _get_rod_top_y(self):
        return 92

    def _get_disk_metrics(self):
        v_avail_h = max(140, self._get_base_y() - self._get_rod_top_y() - 18)
        v_slot_h = v_avail_h / max(1, self.num_disks)
        v_disk_h = max(7.0, min(23.0, v_slot_h * 0.78))
        v_gap = max(1.0, min(3.0, v_slot_h * 0.18))
        return v_disk_h, v_gap

    def draw_scenery_and_towers(self, floating_x=None, floating_y=None):
        self.canvas.delete("scenery")
        self.canvas.delete("disk")
        self.disk_items.clear()
        self.disk_to_tower.clear()

        v_w = max(self.canvas.winfo_width(), 760)
        v_h = max(self.canvas.winfo_height(), 450)
        v_base_y = self._get_base_y()
        v_rod_top_y = self._get_rod_top_y()
        v_rod_x = self._get_rod_x()

        # Cielo polar pastel y aurora boreal animada
        v_wave1 = math.sin(self.aurora_phase) * 8.0
        v_wave2 = math.cos(self.aurora_phase * 0.8 + 1.2) * 7.0
        self.canvas.create_polygon(
            0, 18 + v_wave1,
            v_w * 0.35, 34 - v_wave2,
            v_w * 0.70, 16 + v_wave1,
            v_w, 30 - v_wave2,
            v_w, 68 - v_wave1,
            v_w * 0.65, 52 + v_wave2,
            v_w * 0.30, 68 - v_wave1,
            0, 54 + v_wave2,
            fill="#D5F5F0", outline="", tags="scenery"
        )
        self.canvas.create_polygon(
            v_w * 0.12, 26 - v_wave2,
            v_w * 0.48, 12 + v_wave1,
            v_w * 0.85, 28 - v_wave2,
            v_w, 22 + v_wave1,
            v_w, 46 - v_wave2,
            v_w * 0.78, 52 + v_wave1,
            v_w * 0.42, 36 - v_wave2,
            v_w * 0.10, 48 + v_wave1,
            fill="#E8D8FA", outline="", tags="scenery"
        )

        # Icebergs y montanas nevadas 3D al fondo
        v_horizon_y = v_base_y - 4
        v_icebergs = [
            (v_w * 0.08, v_horizon_y, 75, 86, "#CBEAF7", "#99D1EB", "#EBF8FF"),
            (v_w * 0.36, v_horizon_y, 65, 68, "#D4EFFA", "#A3D7F0", "#F2FBFF"),
            (v_w * 0.65, v_horizon_y, 82, 78, "#CBEAF7", "#99D1EB", "#EBF8FF"),
            (v_w * 0.90, v_horizon_y, 70, 92, "#C2E4F5", "#8BC7E6", "#EBF8FF"),
        ]
        for v_ix, v_iy, v_iw, v_ih, v_front_ice, v_side_ice, v_hi_ice in v_icebergs:
            v_peak_x = v_ix + math.sin(self.aurora_phase * 0.5 + v_ix * 0.01) * 2.5
            v_peak_y = v_iy - v_ih
            # Cara derecha sombreada del iceberg 3D
            self.canvas.create_polygon(
                v_peak_x, v_peak_y,
                v_ix + v_iw * 0.58, v_iy,
                v_ix, v_iy,
                fill=v_side_ice, outline="#7FB3D5", width=1.2, tags="scenery"
            )
            # Cara frontal iluminada del iceberg 3D
            self.canvas.create_polygon(
                v_peak_x, v_peak_y,
                v_ix, v_iy,
                v_ix - v_iw * 0.56, v_iy,
                fill=v_front_ice, outline="#7FB3D5", width=1.2, tags="scenery"
            )
            # Reflejo nevado en la cumbre
            self.canvas.create_polygon(
                v_peak_x, v_peak_y + 4,
                v_peak_x + v_iw * 0.12, v_peak_y + v_ih * 0.32,
                v_peak_x - v_iw * 0.14, v_peak_y + v_ih * 0.30,
                fill=v_hi_ice, outline="", tags="scenery"
            )

        # Nubes polares esponjosas flotantes
        for v_c in self.clouds:
            v_cx, v_cy, v_sc = v_c["x"], v_c["y"], v_c["scale"]
            self.canvas.create_oval(v_cx - 26 * v_sc, v_cy - 11 * v_sc, v_cx + 10 * v_sc, v_cy + 13 * v_sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")
            self.canvas.create_oval(v_cx - 8 * v_sc, v_cy - 18 * v_sc, v_cx + 22 * v_sc, v_cy + 11 * v_sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")
            self.canvas.create_oval(v_cx + 10 * v_sc, v_cy - 9 * v_sc, v_cx + 35 * v_sc, v_cy + 13 * v_sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")

        # Copos de nieve animados cayendo
        for v_sf in self.snowflakes:
            v_sx = (v_sf["x"] / 760.0) * v_w if v_w != 760 else v_sf["x"]
            v_sy = v_sf["y"]
            v_r = v_sf["r"]
            self.canvas.create_oval(
                v_sx - v_r, v_sy - v_r, v_sx + v_r, v_sy + v_r,
                fill="#FFFFFF", outline="#B3E5FC", width=0.8, tags="scenery"
            )

        # Banquisa / suelo nevado antartico en perspectiva 3D
        self.canvas.create_rectangle(0, v_base_y + 10, v_w, v_h, fill="#E3F4FC", outline="", tags="scenery")
        self.canvas.create_line(0, v_base_y + 10, v_w, v_base_y + 10, fill="#81D4FA", width=2, tags="scenery")

        # Base principal de hielo 3D (bloque frontal + cara superior nevada)
        v_bx1, v_bx2 = v_w * 0.07, v_w * 0.93
        self.canvas.create_rectangle(
            v_bx1, v_base_y + 6, v_bx2, v_base_y + 18,
            fill="#89C4E1", outline="#1B4965", width=1, tags="scenery"
        )
        self.canvas.create_polygon(
            v_bx1 + 10, v_base_y - 4,
            v_bx2 - 10, v_base_y - 4,
            v_bx2, v_base_y + 6,
            v_bx1, v_base_y + 6,
            fill="#F2FBFF", outline="#4FC3F7", width=1.5, tags="scenery"
        )

        # Varillas cilindricas 3D polares
        for v_name, v_x in v_rod_x.items():
            v_is_sel = v_name == self.tower_var.get()
            v_is_hover = v_name == self.hover_tower
            v_main_col = "#9575CD" if v_is_hover else ("#7E57C2" if v_is_sel else "#81D4FA")
            v_shade_col = "#5E35B1" if v_is_hover else ("#512DA8" if v_is_sel else "#4FC3F7")
            v_hi_col = "#EDE7F6" if (v_is_hover or v_is_sel) else "#E1F5FE"

            # Sombra eliptica en la base para cada torre
            self.canvas.create_oval(
                v_x - 28, v_base_y - 1, v_x + 28, v_base_y + 10,
                fill="#A8D5E8", outline="", tags="scenery"
            )
            # Base cilindrica de la varilla
            self.canvas.create_oval(
                v_x - 6, v_base_y - 1, v_x + 6, v_base_y + 5,
                fill=v_shade_col, outline="#1B4965", width=1.1, tags="scenery"
            )
            # Cuerpo cilindrico de la varilla
            self.canvas.create_rectangle(
                v_x - 6, v_rod_top_y, v_x + 6, v_base_y + 2,
                fill=v_main_col, outline="#1B4965", width=1.2, tags="scenery"
            )
            self.canvas.create_rectangle(
                v_x + 1, v_rod_top_y, v_x + 6, v_base_y + 2,
                fill=v_shade_col, outline="", tags="scenery"
            )
            self.canvas.create_line(
                v_x - 3, v_rod_top_y + 2, v_x - 3, v_base_y,
                fill=v_hi_col, width=2, tags="scenery"
            )
            # Remate superior esferico 3D (cristalito de hielo/rosa pastel)
            self.canvas.create_oval(
                v_x - 8, v_rod_top_y - 9, v_x + 8, v_rod_top_y + 6,
                fill="#F48FB1" if not (v_is_sel or v_is_hover) else "#FF80AB",
                outline="#1B4965", width=1.2, tags="scenery"
            )
            self.canvas.create_oval(
                v_x - 5, v_rod_top_y - 7, v_x - 1, v_rod_top_y - 3,
                fill="#FFFFFF", outline="", tags="scenery"
            )
            self.canvas.create_text(
                v_x,
                v_base_y + 30,
                text=f"Torre {v_name}",
                font=("TkDefaultFont", 10, "bold"),
                fill="#5E35B1" if (v_is_sel or v_is_hover) else self.text_ink,
                tags="scenery",
            )

        v_disk_h, v_gap = self._get_disk_metrics()
        for v_name, v_stack in self.towers.items():
            v_x = v_rod_x[v_name]
            for v_level, v_disk_size in enumerate(v_stack):
                self.disk_to_tower[v_disk_size] = v_name
                self._create_3d_disk(v_disk_size, v_x, v_base_y, v_level, v_disk_h, v_gap)

        if self.carrying_disk is not None:
            v_sel_x = v_rod_x[self.tower_var.get()] if floating_x is None else floating_x
            v_fy = (
                max(22.0, v_rod_top_y - 26 - self.lifted_height * 0.4)
                if floating_y is None
                else max(18.0, min(v_base_y - v_disk_h - 6, floating_y - v_disk_h / 2))
            )
            self._create_floating_3d_disk(self.carrying_disk, v_sel_x, v_fy, v_disk_h)

    def _disk_coords(self, v_disk_size, v_center_x, v_base_y, v_level, v_disk_h=23.0, v_gap=3.0):
        v_max_w = 162
        v_min_w = 48
        if self.num_disks == 1:
            width = 110
        else:
            v_ratio = (v_disk_size - 1) / (self.num_disks - 1)
            width = v_min_w + v_ratio * (v_max_w - v_min_w)

        v_y2 = v_base_y - (v_level * (v_disk_h + v_gap))
        v_y1 = v_y2 - v_disk_h
        v_x1 = v_center_x - width / 2
        v_x2 = v_center_x + width / 2
        return v_x1, v_y1, v_x2, v_y2

    def _paint_3d_disk_box(self, v_x1, v_y1, v_x2, v_y2, v_disk_size, is_floating=False):
        """Dibuja un disco cilindrico 3D en perspectiva isometrica con tapa superior, cuerpo y sombra."""
        v_front_col, v_shade_col, v_top_col = self.disk_3d_palette[(v_disk_size - 1) % len(self.disk_3d_palette)]
        v_h_box = max(5.0, v_y2 - v_y1)
        v_w_box = max(20.0, v_x2 - v_x1)
        v_cx = (v_x1 + v_x2) / 2.0

        v_ry = min(6.5, max(2.2, v_h_box * 0.30))
        v_body_top = v_y1 + v_ry * 0.45
        v_body_bot = v_y2 - v_ry * 0.45
        if v_body_bot <= v_body_top + 1.5:
            v_body_top = v_y1 + 1.0
            v_body_bot = v_y2 - 1.0

        v_outline_col = "#5E35B1" if is_floating else "#1B4965"
        v_outline_w = 1.8 if (is_floating or self.num_disks <= 12) else 1.1

        # 1. Sombra proyectada debajo del cilindro 3D
        v_shadow_offset = 6.0 if is_floating else 2.5
        v_shadow_id = self.canvas.create_oval(
            v_x1 + 3, v_body_bot + v_shadow_offset - v_ry * 0.4,
            v_x2 + 4, v_body_bot + v_shadow_offset + v_ry * 1.1,
            fill="#B7DDF0", outline="", tags="disk"
        )

        # 2. Base curva inferior del cilindro (elipse)
        v_bot_oval_id = self.canvas.create_oval(
            v_x1, v_body_bot - v_ry,
            v_x2, v_body_bot + v_ry,
            fill=v_shade_col, outline=v_outline_col, width=v_outline_w, tags="disk"
        )

        # 3. Cuerpo lateral del cilindro 3D
        v_body_rect_id = self.canvas.create_rectangle(
            v_x1, v_body_top,
            v_x2, v_body_bot,
            fill=v_front_col, outline="", tags="disk"
        )
        v_shade_rect_id = self.canvas.create_rectangle(
            v_cx + v_w_box * 0.14, v_body_top,
            v_x2, v_body_bot,
            fill=v_shade_col, outline="", tags="disk"
        )
        v_spec_rect_id = self.canvas.create_rectangle(
            v_x1 + v_w_box * 0.14, v_body_top,
            v_x1 + v_w_box * 0.25, v_body_bot,
            fill=v_top_col, outline="", tags="disk"
        )
        v_left_edge = self.canvas.create_line(
            v_x1, v_body_top, v_x1, v_body_bot,
            fill=v_outline_col, width=v_outline_w, tags="disk"
        )
        v_right_edge = self.canvas.create_line(
            v_x2, v_body_top, v_x2, v_body_bot,
            fill=v_outline_col, width=v_outline_w, tags="disk"
        )

        # 4. Cara superior eliptica iluminada (tapa 3D del disco)
        v_top_oval_id = self.canvas.create_oval(
            v_x1, v_body_top - v_ry,
            v_x2, v_body_top + v_ry,
            fill=v_top_col, outline=v_outline_col, width=v_outline_w, tags="disk"
        )

        # 5. Orificio central 3D por donde pasa la varilla
        v_hole_rx = min(10.0, v_w_box * 0.14)
        v_hole_ry = max(1.2, v_ry * 0.42)
        v_hole_id = self.canvas.create_oval(
            v_cx - v_hole_rx, v_body_top - v_hole_ry,
            v_cx + v_hole_rx, v_body_top + v_hole_ry,
            fill=v_shade_col, outline=v_outline_col, width=1.0, tags="disk"
        )

        v_txt_id = None
        if v_h_box >= 11:
            v_font_sz = 8 if v_h_box >= 16 else 7
            v_txt_y = max(v_body_top + v_ry * 0.55, (v_body_top + v_body_bot) / 2.0 + 1.0)
            v_txt_id = self.canvas.create_text(
                v_cx,
                v_txt_y,
                text=str(v_disk_size),
                font=("TkDefaultFont", v_font_sz, "bold"),
                fill="#243B53",
                tags="disk",
            )
        return (
            v_body_rect_id,
            v_bot_oval_id,
            v_shade_rect_id,
            v_spec_rect_id,
            v_left_edge,
            v_right_edge,
            v_top_oval_id,
            v_hole_id,
            v_shadow_id,
            v_txt_id,
        )

    def _create_3d_disk(self, v_disk_size, v_center_x, v_base_y, v_level, v_disk_h, v_gap):
        v_x1, v_y1, v_x2, v_y2 = self._disk_coords(v_disk_size, v_center_x, v_base_y, v_level, v_disk_h, v_gap)
        self.disk_items[v_disk_size] = self._paint_3d_disk_box(v_x1, v_y1, v_x2, v_y2, v_disk_size, is_floating=False)

    def _create_floating_3d_disk(self, v_disk_size, v_center_x, v_y1, v_disk_h):
        v_max_w = 162
        v_min_w = 48
        if self.num_disks == 1:
            width = 110
        else:
            v_ratio = (v_disk_size - 1) / (self.num_disks - 1)
            width = v_min_w + v_ratio * (v_max_w - v_min_w)
        v_x1 = v_center_x - width / 2
        v_x2 = v_center_x + width / 2
        v_y2 = v_y1 + v_disk_h
        self.disk_items[v_disk_size] = self._paint_3d_disk_box(v_x1, v_y1, v_x2, v_y2, v_disk_size, is_floating=True)

    def draw_character(self, v_x, v_y, hop_height=0.0, carrying=False):
        """Dibuja un pinguino 3D bien bonis y animado con gorrito pastel, bufanda y aletas."""
        self.canvas.delete("character")
        v_py = v_y - hop_height - self.lifted_height
        v_squash = max(0.0, 1.0 - hop_height / 24.0) * 2.2
        v_waddle = math.sin(self.hop_phase * 2.2) * 3.5
        v_flap = math.sin(self.tail_phase * 1.4) * (10.0 if carrying else 5.5)

        # 1. Sombra eliptica en la nieve
        v_shadow_rx = max(12.0, 21.0 - hop_height * 0.35)
        self.canvas.create_oval(
            v_x - v_shadow_rx, v_y + 14, v_x + v_shadow_rx, v_y + 22,
            fill="#A8D5E8", outline="", tags="character"
        )

        # 2. Patitas anaranjadas 3D animadas
        v_foot_lift = min(5.0, hop_height * 0.28)
        self.canvas.create_oval(
            v_x - 14 - v_waddle, v_py + 11 - v_foot_lift,
            v_x - 2 - v_waddle, v_py + 19 - v_foot_lift,
            fill="#FFA726", outline="#E65100", width=1.3, tags="character"
        )
        self.canvas.create_oval(
            v_x + 3 + v_waddle, v_py + 11 - v_foot_lift,
            v_x + 15 + v_waddle, v_py + 19 - v_foot_lift,
            fill="#FFB74D", outline="#E65100", width=1.3, tags="character"
        )

        # 3. Cuerpo 3D redondeado del pinguino (sombra azul noche + cuerpo + barriguita crema/blanca)
        v_bx1 = v_x - 16 - v_squash * 0.4
        v_by1 = v_py - 14 + v_squash * 0.5
        v_bx2 = v_x + 16 + v_squash * 0.4
        v_by2 = v_py + 13

        # Profundidad 3D lateral
        self.canvas.create_oval(
            v_bx1 + 2, v_by1 + 1, v_bx2 + 3, v_by2 + 1,
            fill="#1A2B42", outline="", tags="character"
        )
        self.canvas.create_oval(
            v_bx1, v_by1, v_bx2, v_by2,
            fill="#2C3E50", outline="#102030", width=1.5, tags="character"
        )
        # Barriguita 3D suave
        self.canvas.create_oval(
            v_x - 10, v_py - 8, v_x + 11, v_py + 11,
            fill="#F7FCFF", outline="#B0BEC5", width=1.0, tags="character"
        )
        # Brillo lateral en el lomo del pinguino
        self.canvas.create_oval(
            v_bx1 + 2, v_by1 + 3, v_bx1 + 8, v_by2 - 4,
            fill="#4A6572", outline="", tags="character"
        )

        # 4. Bufanda pastel bonis con colita que ondea
        self.canvas.create_oval(
            v_x - 14, v_py - 15, v_x + 14, v_py - 8,
            fill="#FF80AB", outline="#AD1457", width=1.3, tags="character"
        )
        self.canvas.create_polygon(
            v_x - 9, v_py - 11,
            v_x - 19, v_py - 4 + v_flap * 0.35,
            v_x - 11, v_py - 2 + v_flap * 0.35,
            fill="#FF80AB", outline="#AD1457", width=1.2, tags="character"
        )

        # 5. Cabeza 3D tierna del pinguino
        v_head_bob = math.sin(self.tail_phase * 0.9) * 1.4
        v_hx = v_x + 2
        v_hy = v_py - 24 + v_head_bob

        self.canvas.create_oval(
            v_hx - 14, v_hy - 12, v_hx + 15, v_hy + 11,
            fill="#2C3E50", outline="#102030", width=1.5, tags="character"
        )
        # Carita clara en forma de corazon/ovalada
        self.canvas.create_oval(
            v_hx - 9, v_hy - 7, v_hx + 12, v_hy + 9,
            fill="#FFFFFF", outline="", tags="character"
        )

        # Gorrito pastel con pompón
        self.canvas.create_polygon(
            v_hx - 13, v_hy - 7,
            v_hx + 1, v_hy - 23,
            v_hx + 13, v_hy - 7,
            fill="#BA68C8", outline="#6A1B9A", width=1.3, tags="character"
        )
        self.canvas.create_oval(
            v_hx - 14, v_hy - 10, v_hx + 14, v_hy - 5,
            fill="#F8BBD0", outline="#AD1457", width=1.1, tags="character"
        )
        self.canvas.create_oval(
            v_hx - 3, v_hy - 27, v_hx + 5, v_hy - 19,
            fill="#FF80AB", outline="#AD1457", width=1.2, tags="character"
        )

        # Mejillas rosadas bien bonis
        self.canvas.create_oval(
            v_hx - 8, v_hy + 0, v_hx - 3, v_hy + 4,
            fill="#FF80AB", outline="", tags="character"
        )
        self.canvas.create_oval(
            v_hx + 7, v_hy + 0, v_hx + 12, v_hy + 4,
            fill="#FF80AB", outline="", tags="character"
        )

        # Ojos brillantes con parpadeo
        if self.is_blinking:
            self.canvas.create_line(v_hx - 6, v_hy - 2, v_hx - 1, v_hy - 2, fill="#102030", width=1.6, tags="character")
            self.canvas.create_line(v_hx + 4, v_hy - 2, v_hx + 9, v_hy - 2, fill="#102030", width=1.6, tags="character")
        else:
            self.canvas.create_oval(v_hx - 6, v_hy - 5, v_hx - 1, v_hy + 1, fill="#102030", outline="", tags="character")
            self.canvas.create_oval(v_hx - 5, v_hy - 4, v_hx - 3, v_hy - 2, fill="#FFFFFF", outline="", tags="character")
            self.canvas.create_oval(v_hx + 4, v_hy - 5, v_hx + 9, v_hy + 1, fill="#102030", outline="", tags="character")
            self.canvas.create_oval(v_hx + 5, v_hy - 4, v_hx + 7, v_hy - 2, fill="#FFFFFF", outline="", tags="character")

        # Piquito anaranjado 3D
        self.canvas.create_polygon(
            v_hx - 2, v_hy + 1,
            v_hx + 6, v_hy + 1,
            v_hx + 2, v_hy + 6,
            fill="#FF9800", outline="#E65100", width=1.1, tags="character"
        )

        # 6. Aletas 3D animadas (se levantan mas si lleva un disco o celebra)
        if carrying or self.celebrate_hop > 2.0:
            v_left_tip_y = v_py - 22 - v_flap * 0.4
            v_right_tip_y = v_py - 24 + v_flap * 0.4
        else:
            v_left_tip_y = v_py + 5 + v_flap * 0.6
            v_right_tip_y = v_py + 5 - v_flap * 0.6

        # Aleta izquierda
        self.canvas.create_polygon(
            v_x - 14, v_py - 7,
            v_x - 25, v_left_tip_y,
            v_x - 13, v_py + 4,
            fill="#2C3E50", outline="#102030", width=1.3, tags="character"
        )
        # Aleta derecha
        self.canvas.create_polygon(
            v_x + 14, v_py - 7,
            v_x + 25, v_right_tip_y,
            v_x + 13, v_py + 4,
            fill="#37474F", outline="#102030", width=1.3, tags="character"
        )

    def nudge_character(self, v_dx):
        if self.is_animating:
            return
        v_w = max(self.canvas.winfo_width(), 760)
        self.char_x = max(35.0, min(v_w - 35.0, self.char_x + v_dx))
        self.current_hop = 12.0
        self.celebrate_hop = 9.0
        self._play_tone(520, 40)
        self._redraw_frame()
        self._schedule(140, lambda: setattr(self, "current_hop", 0.0))

    def adjust_lift(self, v_dy):
        if self.is_animating:
            return
        self.lifted_height = max(0.0, min(90.0, self.lifted_height + v_dy))
        self.current_hop = 7.0
        self._play_tone(600, 40)
        self._redraw_frame()
        self._schedule(120, lambda: setattr(self, "current_hop", 0.0))

    def select_and_go_tower(self, v_tower_name):
        if self.is_animating:
            return
        self.tower_var.set(v_tower_name)
        v_rod_x = self._get_rod_x()
        self.char_x = v_rod_x[v_tower_name] - 38
        self.current_hop = 15.0
        self.celebrate_hop = 11.0
        self._play_tone(560, 45)
        self._redraw_frame()
        self._schedule(160, lambda: setattr(self, "current_hop", 0.0))

    def manual_pick_disk(self):
        if self.is_animating or self.auto_mode:
            return
        if self.carrying_disk is not None:
            self.status_lbl.config(text="Ya tienes un disco levantado. Usa 'Soltar en Torre' o suelta el mouse.")
            return
        v_t_name = self.tower_var.get()
        if not self.towers[v_t_name]:
            self.status_lbl.config(text=f"La Torre {v_t_name} no tiene discos para tomar.")
            self._play_tone(260, 90)
            return

        self.carrying_disk = self.towers[v_t_name].pop()
        self.carrying_from = v_t_name
        self.celebrate_hop = 11.0
        self._play_tone(620, 60)
        self._redraw_frame()
        self.status_lbl.config(
            text=f"Disco {self.carrying_disk} tomado de Torre {v_t_name}. Elige torre destino y pulsa 'Soltar en Torre'."
        )

    def manual_drop_disk(self):
        if self.is_animating or self.auto_mode or self.carrying_disk is None:
            return
        dst = self.tower_var.get()
        disk = self.carrying_disk
        src = self.carrying_from

        if self.towers[dst] and self.towers[dst][-1] < disk:
            self._play_tone(240, 120)
            self.status_lbl.config(
                text=f"Movimiento no valido: no puedes poner el disco {disk} sobre el disco {self.towers[dst][-1]}."
            )
            return

        self.towers[dst].append(disk)
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0

        if src != dst:
            self.move_count += 1
            self._play_tone(760, 65)
            self.manual_history.append(
                {
                    "step": self.move_count,
                    "desc": f"Manual Disco {disk}: {src} -> {dst}",
                    "A": list(self.towers["A"]),
                    "B": list(self.towers["B"]),
                    "C": list(self.towers["C"]),
                }
            )
            self._append_manual_trace_card(self.manual_history[-1])

        v_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {v_total_moves}")
        self.current_hop = 0.0
        self.celebrate_hop = 13.0
        self._redraw_frame()

        if len(self.towers["C"]) == self.num_disks:
            self._trigger_victory_celebration()
            self.status_lbl.config(
                text=f"Felicitaciones. Completado manualmente en {self.move_count} movimientos."
            )
        else:
            self.status_lbl.config(
                text=f"Disco 3D {disk} colocado en Torre {dst} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
            )

    def hanoi_recursivo(self, v_n, v_origen, v_auxiliar, v_destino):
        if v_n == 1:
            self.moves_queue.append((1, v_origen, v_destino))
            return
        self.hanoi_recursivo(v_n - 1, v_origen, v_destino, v_auxiliar)
        self.moves_queue.append((v_n, v_origen, v_destino))
        self.hanoi_recursivo(v_n - 1, v_auxiliar, v_origen, v_destino)

    def _clear_trace_inner(self):
        for v_widget in self.trace_inner.winfo_children():
            v_widget.destroy()
        self.trace_cards.clear()

    def _add_trace_card(self, v_step_num, v_desc, v_a_txt, v_b_txt, v_c_txt, highlight=False):
        v_card_bg = "#B3E5FC" if highlight else ("#F0F9FF" if v_step_num % 2 == 1 else "#FFFFFF")
        v_border_fg = "#0288D1" if highlight else "#90CAF9"

        v_card = tk.Frame(
            self.trace_inner,
            bg=v_card_bg,
            padx=8,
            pady=5,
            highlightbackground=v_border_fg,
            highlightthickness=1,
        )
        v_card.pack(fill="x", pady=2)

        v_title_lbl = tk.Label(
            v_card,
            text=f"Paso {v_step_num}: {v_desc}" if v_step_num > 0 else f"Inicio: {v_desc}",
            font=("TkDefaultFont", 9, "bold"),
            bg=v_card_bg,
            fg=self.text_ink,
            anchor="w",
        )
        v_title_lbl.pack(fill="x")

        v_towers_lbl = tk.Label(
            v_card,
            text=f"A:{v_a_txt} | B:{v_b_txt} | C:{v_c_txt}",
            font=("TkFixedFont", 8),
            bg=v_card_bg,
            fg="#334E68",
            anchor="w",
            wraplength=310,
            justify="left",
        )
        v_towers_lbl.pack(fill="x")
        self.trace_cards.append((v_card, v_title_lbl, v_towers_lbl))
        return v_card

    def _fmt_stack(self, v_stack):
        if len(v_stack) <= 8:
            return str(v_stack)
        return f"[{v_stack[0]}..{v_stack[-1]} ({len(v_stack)}d)]"

    def _init_trace_view(self):
        self._clear_trace_inner()
        self.active_trace_idx = 0

        if self.num_disks <= 7:
            v_sim = {
                "A": list(range(self.num_disks, 0, -1)),
                "B": [],
                "C": [],
            }
            self.trace_steps = [
                {
                    "step": 0,
                    "desc": "Estado inicial",
                    "A": self._fmt_stack(v_sim["A"]),
                    "B": self._fmt_stack(v_sim["B"]),
                    "C": self._fmt_stack(v_sim["C"]),
                }
            ]
            for v_idx, (disk, src, dst) in enumerate(self.moves_queue, start=1):
                v_sim[dst].append(v_sim[src].pop())
                self.trace_steps.append(
                    {
                        "step": v_idx,
                        "desc": f"Disco {disk}: {src} -> {dst}",
                        "A": self._fmt_stack(v_sim["A"]),
                        "B": self._fmt_stack(v_sim["B"]),
                        "C": self._fmt_stack(v_sim["C"]),
                    }
                )
            for v_idx, v_item in enumerate(self.trace_steps):
                self._add_trace_card(
                    v_item["step"], v_item["desc"], v_item["A"], v_item["B"], v_item["C"], highlight=(v_idx == 0)
                )
        else:
            v_total_moves = (2 ** self.num_disks) - 1
            self.trace_steps = []
            self._add_trace_card(
                0,
                f"Inicio ({self.num_disks} discos, min {v_total_moves} pasos)",
                self._fmt_stack(self.towers["A"]),
                "[]",
                "[]",
                highlight=True,
            )

    def _highlight_trace_step(self, v_step_num, disk=None, src=None, dst=None):
        if self.num_disks <= 7 and 0 <= v_step_num < len(self.trace_cards):
            v_prev_idx = self.active_trace_idx
            if 0 <= v_prev_idx < len(self.trace_cards):
                v_p_card, v_p_t, v_p_w = self.trace_cards[v_prev_idx]
                v_p_bg = "#F0F9FF" if v_prev_idx % 2 == 1 else "#FFFFFF"
                v_p_card.config(bg=v_p_bg, highlightbackground="#90CAF9")
                v_p_t.config(bg=v_p_bg)
                v_p_w.config(bg=v_p_bg)

            v_card, v_t_lbl, v_w_lbl = self.trace_cards[v_step_num]
            v_card.config(bg="#B3E5FC", highlightbackground="#0288D1")
            v_t_lbl.config(bg="#B3E5FC")
            v_w_lbl.config(bg="#B3E5FC")
            self.active_trace_idx = v_step_num

            self.trace_inner.update_idletasks()
            v_frac = min(1.0, max(0.0, (v_step_num / max(1, len(self.trace_cards))) - 0.15))
            self.trace_canvas.yview_moveto(v_frac)
        elif disk is not None:
            if len(self.trace_cards) > 40:
                self._clear_trace_inner()
            self._add_trace_card(
                v_step_num,
                f"Disco {disk}: {src} -> {dst}",
                self._fmt_stack(self.towers["A"]),
                self._fmt_stack(self.towers["B"]),
                self._fmt_stack(self.towers["C"]),
                highlight=True,
            )
            self.trace_inner.update_idletasks()
            self.trace_canvas.yview_moveto(1.0)

    def _append_manual_trace_card(self, v_item):
        self._add_trace_card(
            v_item["step"],
            v_item["desc"],
            self._fmt_stack(v_item["A"]),
            self._fmt_stack(v_item["B"]),
            self._fmt_stack(v_item["C"]),
            highlight=True,
        )
        self.trace_inner.update_idletasks()
        self.trace_canvas.yview_moveto(1.0)

    def prepare_session(self):
        if self.job_id is not None:
            try:
                self.root.after_cancel(self.job_id)
            except tk.TclError:
                pass
            self.job_id = None

        self.auto_mode = False
        self.is_animating = False
        self.victory_shown = False
        self.confetti_particles.clear()
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0
        self.current_hop = 0.0
        self.celebrate_hop = 10.0
        self.hover_tower = None
        self.manual_history.clear()
        self.auto_btn.config(text="Auto", bg=self.accent_rose)

        try:
            v_n = int(self.disk_var.get())
            v_n = max(1, min(20, v_n))
        except ValueError:
            v_n = 3
        self.disk_var.set(v_n)
        self.num_disks = v_n

        self.towers = {
            "A": list(range(self.num_disks, 0, -1)),
            "B": [],
            "C": [],
        }
        self.moves_queue.clear()
        self.hanoi_recursivo(self.num_disks, "A", "B", "C")
        self.move_count = 0

        v_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: 0 / {v_total_moves}")
        self.status_lbl.config(
            text=f"Listo en la Antartida con {self.num_disks} discos 3D (minimo {v_total_moves} pasos)."
        )
        self.step_btn.config(state="normal")
        self.disk_spin.config(state="normal")

        self._init_trace_view()

        self.root.update_idletasks()
        v_rod_x = self._get_rod_x()
        self.char_x = v_rod_x[self.tower_var.get()] - 38
        self._redraw_frame()

    def toggle_auto(self):
        if self.carrying_disk is not None:
            self.status_lbl.config(text="Primero suelta el disco que llevas.")
            return

        if self.auto_mode:
            self.auto_mode = False
            self.auto_btn.config(text="Auto", bg=self.accent_rose)
            if not self.is_animating and self.moves_queue:
                self.step_btn.config(state="normal")
            return

        if not self.moves_queue and self.move_count > 0:
            self.prepare_session()

        self.auto_mode = True
        self.auto_btn.config(text="Pausar", bg="#D81B60")
        self.step_btn.config(state="disabled")
        self.disk_spin.config(state="disabled")

        if not self.is_animating:
            self.run_single_step()

    def run_single_step(self):
        if self.is_animating or not self.moves_queue or self.carrying_disk is not None:
            return

        self.is_animating = True
        self.victory_shown = False
        self.lifted_height = 0.0
        self.step_btn.config(state="disabled")
        self.disk_spin.config(state="disabled")

        disk, src, dst = self.moves_queue.pop(0)
        self.move_count += 1
        v_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {v_total_moves}")
        self.status_lbl.config(
            text=f"Paso {self.move_count}: El pinguino 3D lleva el disco {disk} de {src} a {dst}..."
        )
        self._highlight_trace_step(self.move_count, disk=disk, src=src, dst=dst)

        self._hop_to_tower(src, lambda: self._hop_carry_to_tower(disk, src, dst))

    def _anim_steps_and_delay(self):
        if self.auto_mode and self.num_disks >= 9:
            return 3, max(1, int(self.speed_var.get() / 80))
        if self.auto_mode and self.num_disks >= 6:
            return 6, max(4, int(self.speed_var.get() / 45))
        return 14, max(12, int(self.speed_var.get() / 30))

    def _hop_to_tower(self, v_tower_name, v_on_arrived):
        self.hover_tower = v_tower_name
        v_rod_x = self._get_rod_x()
        v_target_x = v_rod_x[v_tower_name] - 38
        v_start_x = self.char_x
        v_steps, v_delay = self._anim_steps_and_delay()

        def frame(v_i):
            if v_i <= v_steps:
                v_t = v_i / v_steps
                self.char_x = v_start_x + (v_target_x - v_start_x) * v_t
                self.hop_phase += 0.42
                v_hop = abs(math.sin(v_t * math.pi * 3.0)) * 21.0
                self.current_hop = v_hop
                self.draw_scenery_and_towers()
                self.draw_character(self.char_x, self.char_y, hop_height=v_hop, carrying=False)
                self._draw_confetti()
                self._schedule(v_delay, lambda: frame(v_i + 1))
            else:
                self.char_x = v_target_x
                self.current_hop = 0.0
                self.draw_scenery_and_towers()
                self.draw_character(self.char_x, self.char_y, hop_height=0.0, carrying=False)
                self._draw_confetti()
                v_on_arrived()

        frame(0)

    def _hop_carry_to_tower(self, disk, src, dst):
        self.hover_tower = dst
        v_disk_h, v_gap = self._get_disk_metrics()
        v_rod_x = self._get_rod_x()
        v_base_y = self._get_base_y()

        v_src_level = len(self.towers[src]) - 1
        v_x1, v_y1, v_x2, _ = self._disk_coords(disk, v_rod_x[src], v_base_y, v_src_level, v_disk_h, v_gap)
        v_w = v_x2 - v_x1

        v_moved_disk = self.towers[src].pop()

        v_dest_cx = v_rod_x[dst]
        v_dest_level = len(self.towers[dst])
        _, v_dest_y1, _, _ = self._disk_coords(v_moved_disk, v_dest_cx, v_base_y, v_dest_level, v_disk_h, v_gap)

        v_carry_y = max(24.0, self._get_rod_top_y() - 24.0)
        v_steps, v_delay = self._anim_steps_and_delay()

        v_target_char_x = v_dest_cx - 38
        v_start_char_x = self.char_x
        v_start_cx = v_rod_x[src]

        def frame(v_i):
            if v_i <= v_steps:
                v_t = v_i / v_steps
                self.char_x = v_start_char_x + (v_target_char_x - v_start_char_x) * v_t
                self.hop_phase += 0.42
                v_hop = abs(math.sin(v_t * math.pi * 3.0)) * 22.0
                self.current_hop = v_hop

                if v_t < 0.35:
                    v_sub_t = v_t / 0.35
                    v_ncx = v_start_cx
                    v_ny1 = v_y1 + (v_carry_y - v_y1) * v_sub_t
                elif v_t < 0.75:
                    v_sub_t = (v_t - 0.35) / 0.40
                    v_ncx = v_start_cx + (v_dest_cx - v_start_cx) * v_sub_t
                    v_ny1 = v_carry_y
                else:
                    v_sub_t = (v_t - 0.75) / 0.25
                    v_ncx = v_dest_cx
                    v_ny1 = v_carry_y + (v_dest_y1 - v_carry_y) * v_sub_t

                self.draw_scenery_and_towers()
                self._paint_3d_disk_box(
                    v_ncx - v_w / 2, v_ny1, v_ncx + v_w / 2, v_ny1 + v_disk_h, v_moved_disk, is_floating=True
                )
                self.draw_character(self.char_x, self.char_y, hop_height=v_hop, carrying=True)
                self._draw_confetti()
                self._schedule(v_delay, lambda: frame(v_i + 1))
            else:
                self.towers[dst].append(v_moved_disk)
                self.hover_tower = None
                self.current_hop = 0.0
                self.celebrate_hop = 13.0
                self._play_tone(720, 50)
                self._redraw_frame()
                self.is_animating = False

                self.status_lbl.config(
                    text=f"Paso {self.move_count} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
                )

                if not self.moves_queue:
                    self.auto_mode = False
                    self.auto_btn.config(text="Auto", bg=self.accent_rose)
                    self.step_btn.config(state="disabled")
                    self.disk_spin.config(state="normal")
                    self._trigger_victory_celebration()
                    self.status_lbl.config(
                        text=f"Felicitaciones. Completado en {self.move_count} pasos."
                    )
                elif self.auto_mode:
                    v_pause_ms = 1 if self.num_disks >= 9 else max(60, int(self.speed_var.get() * 0.25))
                    self._schedule(v_pause_ms, self.run_single_step)
                else:
                    self.step_btn.config(state="normal")

        frame(0)


if __name__ == "__main__":
    v_root = tk.Tk()
    v_app = TorresHanoiPastel3D(v_root)
    v_root.mainloop()