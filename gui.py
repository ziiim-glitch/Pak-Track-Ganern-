import math
from pathlib import Path
import tkinter as tk
from tkinter import font as tkfont, messagebox, ttk
from PIL import Image, ImageDraw, ImageTk

from FCFS import run_fcfs
from SCAN import run_scan
from SSTF import run_sstf

HERE = Path(__file__).resolve().parent
BASE_FILE = HERE / "IMG_4743.png"
if not BASE_FILE.exists() and (HERE / "IMG_4743.jpg").exists():
    BASE_FILE = HERE / "IMG_4743.jpg"
ARM_FILE = HERE / "IMG_4744.png"

ORIG_W, ORIG_H = 971, 1410
ARM_PIVOT = (400, 1160)
BODY_PIVOT = (140, 1180)

OUTER_ANGLE = 17.0
INNER_ANGLE = -17.0
ANIMATION_STEPS = 24
FRAME_DELAY_MS = 16

PALETTE = {
    "bg_app": "#0F141C",
    "bg_header_top": "#182232",
    "bg_header_bot": "#0E1520",
    "bg_panel": "#161E2B",
    "bg_card": "#1E293B",
    "bg_input": "#0B1018",
    "border": "#2D3B52",
    "border_subtle": "#222E42",
    "accent": "#0EA5E9",
    "accent_hover": "#0284C7",
    "accent_pressed": "#0369A1",
    "accent_text": "#F8FAFC",
    "amber": "#F59E0B",
    "emerald": "#10B981",
    "text_primary": "#F1F5F9",
    "text_secondary": "#94A3B8",
    "text_muted": "#64748B",
    "row_even": "#131B27",
    "row_odd": "#192332",
    "row_total": "#1E2E44",
    "row_select": "#0284C7",
    "hud_bg": "#0B0F17",
    "canvas_bg": "#090D14",
}


def pick_font(candidates, size, weight="normal", slant="roman"):
    available = set(tkfont.families())
    for name in candidates:
        if name in available:
            return (name, size, weight, slant) if slant != "roman" else (name, size, weight)
    return ("Helvetica", size, weight)


def make_vertical_gradient(width, height, top_hex, bottom_hex):
    width = max(1, width)
    height = max(1, height)
    img = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(img)

    r1, g1, b1 = tuple(int(top_hex.lstrip("#")[i : i + 2], 16) for i in (0, 2, 4))
    r2, g2, b2 = tuple(int(bottom_hex.lstrip("#")[i : i + 2], 16) for i in (0, 2, 4))

    for y in range(height):
        t = y / max(1, height - 1)
        sheen = 0.5 - 0.5 * math.cos(t * math.pi)
        r = int(r1 + (r2 - r1) * sheen)
        g = int(g1 + (g2 - g1) * sheen)
        b = int(b1 + (b2 - b1) * sheen)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    return img


def apply_modern_theme(root):
    root.configure(bg=PALETTE["bg_app"])

    ui_font = pick_font(["Segoe UI", "SF Pro Text", "Inter", "DejaVu Sans", "Arial"], 9)
    ui_bold = pick_font(["Segoe UI", "SF Pro Text", "Inter", "DejaVu Sans", "Arial"], 9, "bold")
    label_bold = pick_font(["Segoe UI", "SF Pro Text", "Inter", "DejaVu Sans", "Arial"], 10, "bold")
    btn_font = pick_font(["Segoe UI", "SF Pro Text", "Inter", "DejaVu Sans", "Arial"], 10, "bold")
    mono_font = pick_font(["Cascadia Code", "Fira Code", "JetBrains Mono", "Consolas", "Courier New"], 9)

    style = ttk.Style(root)
    style.theme_use("clam")

    style.configure("TFrame", background=PALETTE["bg_panel"])
    style.configure("Card.TFrame", background=PALETTE["bg_card"])

    style.configure(
        "TLabelframe",
        background=PALETTE["bg_panel"],
        bordercolor=PALETTE["border"],
        relief="solid",
        borderwidth=1,
    )
    style.configure(
        "TLabelframe.Label",
        background=PALETTE["bg_panel"],
        foreground=PALETTE["accent"],
        font=label_bold,
        padding=(8, 3, 8, 2),
    )

    style.configure("TLabel", background=PALETTE["bg_panel"], foreground=PALETTE["text_primary"], font=ui_font)
    style.configure("Muted.TLabel", background=PALETTE["bg_panel"], foreground=PALETTE["text_secondary"], font=ui_font)
    style.configure("Field.TLabel", background=PALETTE["bg_panel"], foreground=PALETTE["text_secondary"], font=ui_bold)

    style.configure(
        "TRadiobutton",
        background=PALETTE["bg_panel"],
        foreground=PALETTE["text_primary"],
        font=ui_font,
        indicatorcolor=PALETTE["bg_input"],
        indicatorrelief="solid",
    )
    style.map(
        "TRadiobutton",
        background=[("active", PALETTE["bg_card"])],
        indicatorcolor=[("selected", PALETTE["accent"])],
    )

    style.configure(
        "TEntry",
        fieldbackground=PALETTE["bg_input"],
        foreground=PALETTE["text_primary"],
        bordercolor=PALETTE["border"],
        lightcolor=PALETTE["border"],
        darkcolor=PALETTE["border"],
        insertcolor=PALETTE["accent"],
        padding=(8, 6),
        font=mono_font,
    )
    style.map(
        "TEntry",
        bordercolor=[("focus", PALETTE["accent"])],
        lightcolor=[("focus", PALETTE["accent"])],
    )

    style.configure(
        "TCombobox",
        fieldbackground=PALETTE["bg_input"],
        background=PALETTE["bg_card"],
        foreground=PALETTE["text_primary"],
        arrowcolor=PALETTE["accent"],
        bordercolor=PALETTE["border"],
        lightcolor=PALETTE["border"],
        darkcolor=PALETTE["border"],
        padding=(8, 6),
        font=ui_bold,
    )
    style.map(
        "TCombobox",
        fieldbackground=[("readonly", PALETTE["bg_input"])],
        selectbackground=[("readonly", PALETTE["row_select"])],
        selectforeground=[("readonly", "#FFFFFF")],
        bordercolor=[("focus", PALETTE["accent"])],
    )

    style.configure(
        "Accent.TButton",
        background=PALETTE["accent"],
        foreground=PALETTE["accent_text"],
        bordercolor=PALETTE["accent"],
        lightcolor=PALETTE["accent"],
        darkcolor=PALETTE["accent_pressed"],
        font=btn_font,
        padding=(12, 9),
    )
    style.map(
        "Accent.TButton",
        background=[
            ("active", PALETTE["accent_hover"]),
            ("pressed", PALETTE["accent_pressed"]),
        ],
        foreground=[("active", "#FFFFFF")],
    )

    style.configure("TPanedwindow", background=PALETTE["bg_app"])
    style.configure("Sash", sashthickness=6, background=PALETTE["border_subtle"])

    style.configure(
        "Vertical.TScrollbar",
        background=PALETTE["bg_card"],
        troughcolor=PALETTE["bg_input"],
        bordercolor=PALETTE["border_subtle"],
        arrowcolor=PALETTE["text_secondary"],
        relief="flat",
    )
    style.map("Vertical.TScrollbar", background=[("active", PALETTE["border"])])

    style.configure(
        "Treeview",
        background=PALETTE["row_even"],
        fieldbackground=PALETTE["row_even"],
        foreground=PALETTE["text_primary"],
        bordercolor=PALETTE["border_subtle"],
        rowheight=28,
        font=mono_font,
    )
    style.configure(
        "Treeview.Heading",
        background=PALETTE["bg_card"],
        foreground=PALETTE["text_primary"],
        bordercolor=PALETTE["border"],
        font=ui_bold,
        padding=(6, 7),
    )
    style.map("Treeview.Heading", background=[("active", PALETTE["border"])])
    style.map(
        "Treeview",
        background=[("selected", PALETTE["row_select"])],
        foreground=[("selected", "#FFFFFF")],
    )


class DiskAnimationPanel:
    """Embeds the HDD platter, cylinder scale bar, HUD readout, and animated arm."""

    def __init__(self, parent_frame, treeview=None, on_complete=None):
        self.parent = parent_frame
        self.root = parent_frame.winfo_toplevel()
        self.treeview = treeview
        self.on_complete = on_complete

        self.raw_base = None
        self.raw_arm = None
        self.arm_bbox = None
        self.base_photo = None
        self.arm_photo = None
        self.arm_canvas_img = None
        self.rotation_center = (0, 0)
        self.body_pivot_screen = (0, 0)
        self.last_canvas_size = (0, 0)

        self.current_angle = 0.0
        self.start_angle = 0.0
        self.target_angle = 0.0
        self.frame = 0
        self.animation_id = None
        self.seek_queue = []
        self.active_step = None

        self.load_images()
        self.build_ui()

    def load_images(self):
        if not BASE_FILE.exists() or not ARM_FILE.exists():
            messagebox.showerror(
                "Missing Image Files",
                "Place IMG_4743.png (or .jpg) and IMG_4744.png in the script folder.",
            )
            return

        self.raw_base = Image.open(BASE_FILE).convert("RGBA")
        original_arm = Image.open(ARM_FILE).convert("RGBA")
        self.arm_bbox = original_arm.getbbox()
        self.raw_arm = original_arm.crop(self.arm_bbox)

    def build_ui(self):
        mono_bold = pick_font(["Cascadia Code", "Fira Code", "Consolas", "Courier New"], 9, "bold")
        hud_frame = tk.Frame(
            self.parent,
            bg=PALETTE["hud_bg"],
            padx=12,
            pady=9,
            highlightbackground=PALETTE["border"],
            highlightthickness=1,
        )
        hud_frame.pack(fill=tk.X, side=tk.TOP, pady=(0, 8))

        top_row = tk.Frame(hud_frame, bg=PALETTE["hud_bg"])
        top_row.pack(fill=tk.X)

        self.status_dot = tk.Canvas(top_row, width=10, height=10, bg=PALETTE["hud_bg"], highlightthickness=0)
        self.status_dot.pack(side=tk.LEFT, padx=(0, 7), pady=(1, 0))
        self.dot_id = self.status_dot.create_oval(1, 1, 9, 9, fill=PALETTE["emerald"], outline="")

        self.hud_algo = tk.Label(
            top_row,
            text="READY — Awaiting simulation",
            bg=PALETTE["hud_bg"],
            fg=PALETTE["text_primary"],
            font=mono_bold,
        )
        self.hud_algo.pack(side=tk.LEFT, anchor=tk.W)

        self.hud_cylinder = tk.Label(
            hud_frame,
            text="HEAD CYLINDER: —",
            bg=PALETTE["hud_bg"],
            fg=PALETTE["amber"],
            font=mono_bold,
        )
        self.hud_cylinder.pack(anchor=tk.W, pady=(4, 0))

        self.canvas = tk.Canvas(
            self.parent,
            bg=PALETTE["canvas_bg"],
            highlightthickness=1,
            highlightbackground=PALETTE["border"],
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.base_item = self.canvas.create_image(0, 0, anchor="nw")
        self.arm_item = self.canvas.create_image(0, 0, anchor="center")
        self.canvas.bind("<Configure>", self.on_canvas_resize)

    def _set_status_dot(self, color):
        self.status_dot.itemconfigure(self.dot_id, fill=color)

    def on_canvas_resize(self, event):
        if self.raw_base is None or self.raw_arm is None:
            return
        if event.width < 20 or event.height < 20:
            return
        if (event.width, event.height) == self.last_canvas_size:
            return
        self.last_canvas_size = (event.width, event.height)

        aspect = ORIG_W / ORIG_H
        target_h = event.height - 14
        target_w = int(target_h * aspect)
        if target_w > event.width - 14:
            target_w = event.width - 14
            target_h = int(target_w / aspect)

        target_w = max(40, target_w)
        target_h = max(40, target_h)

        scale_x = target_w / ORIG_W
        scale_y = target_h / ORIG_H
        offset_x = (event.width - target_w) // 2
        offset_y = (event.height - target_h) // 2

        resized_base = self.raw_base.resize((target_w, target_h), Image.Resampling.LANCZOS)
        self.base_photo = ImageTk.PhotoImage(resized_base)
        self.canvas.itemconfigure(self.base_item, image=self.base_photo)
        self.canvas.coords(self.base_item, offset_x, offset_y)

        bbox = self.arm_bbox
        scaled_arm_w = max(1, int(self.raw_arm.width * scale_x))
        scaled_arm_h = max(1, int(self.raw_arm.height * scale_y))
        resized_arm = self.raw_arm.resize((scaled_arm_w, scaled_arm_h), Image.Resampling.LANCZOS)

        pivot_x = int((ARM_PIVOT[0] - bbox[0]) * scale_x)
        pivot_y = int((ARM_PIVOT[1] - bbox[1]) * scale_y)

        side = max(target_w, target_h) * 2
        self.arm_canvas_img = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        self.rotation_center = (side // 2, side // 2)
        paste_at = (self.rotation_center[0] - pivot_x, self.rotation_center[1] - pivot_y)
        self.arm_canvas_img.alpha_composite(resized_arm, paste_at)

        self.body_pivot_screen = (
            offset_x + int(BODY_PIVOT[0] * scale_x),
            offset_y + int(BODY_PIVOT[1] * scale_y),
        )
        self.draw_arm(self.current_angle)

    def draw_arm(self, angle):
        if self.arm_canvas_img is None:
            return
        rotated = self.arm_canvas_img.rotate(angle, resample=Image.Resampling.BICUBIC, center=self.rotation_center)
        self.arm_photo = ImageTk.PhotoImage(rotated)
        self.canvas.itemconfigure(self.arm_item, image=self.arm_photo)
        self.canvas.coords(self.arm_item, self.body_pivot_screen[0], self.body_pivot_screen[1])

    def cylinder_to_angle(self, cylinder, disk_min, disk_max):
        if disk_max == disk_min:
            return 0.0
        ratio = max(0.0, min(1.0, (cylinder - disk_min) / (disk_max - disk_min)))
        return OUTER_ANGLE + ratio * (INNER_ANGLE - OUTER_ANGLE)

    def _highlight_row(self, row_id):
        if self.treeview is None or not row_id:
            return
        if self.treeview.exists(row_id):
            self.treeview.selection_set(row_id)
            self.treeview.focus(row_id)
            self.treeview.see(row_id)

    def stop(self):
        if self.animation_id is not None:
            self.root.after_cancel(self.animation_id)
            self.animation_id = None
        self.seek_queue.clear()
        self._set_status_dot(PALETTE["text_muted"])

    def play_runs(self, runs, disk_min, disk_max):
        self.stop()
        self._set_status_dot(PALETTE["amber"])
        for entry in runs:
            algo_label = entry[0]
            full_seq = entry[1]
            step_ids = entry[2] if len(entry) > 2 else []
            total_id = entry[3] if len(entry) > 3 else None

            if not full_seq:
                continue

            first_row = step_ids[0] if step_ids else None
            self.seek_queue.append(("init", algo_label, None, full_seq[0], disk_min, disk_max, first_row))

            for i in range(len(full_seq) - 1):
                row_id = step_ids[i] if i < len(step_ids) else None
                self.seek_queue.append(("seek", algo_label, full_seq[i], full_seq[i + 1], disk_min, disk_max, row_id))

            if total_id:
                self.seek_queue.append(("total", algo_label, None, full_seq[-1], disk_min, disk_max, total_id))

        self._start_next_seek()

    def _start_next_seek(self):
        if not self.seek_queue:
            self._set_status_dot(PALETTE["emerald"])
            self.hud_algo.config(text="SIMULATION COMPLETE", fg=PALETTE["emerald"])
            if callable(self.on_complete):
                self.on_complete()
            return

        kind, algo_label, frm_cyl, to_cyl, disk_min, disk_max, row_id = self.seek_queue.pop(0)
        target = self.cylinder_to_angle(to_cyl, disk_min, disk_max)

        if kind == "init":
            self.current_angle = target
            self.draw_arm(self.current_angle)
            self._highlight_row(row_id)
            self._set_status_dot(PALETTE["accent"])
            self.hud_algo.config(text=f"ALGO: {algo_label}", fg=PALETTE["text_primary"])
            self.hud_cylinder.config(text=f"INITIAL HEAD: {to_cyl}", fg=PALETTE["amber"])
            self.animation_id = self.root.after(300, self._start_next_seek)
            return

        if kind == "total":
            self._highlight_row(row_id)
            self._set_status_dot(PALETTE["emerald"])
            self.hud_algo.config(text=f"{algo_label} — DONE", fg=PALETTE["emerald"])
            pause_ms = 650 if self.seek_queue else 0
            if pause_ms:
                self.animation_id = self.root.after(pause_ms, self._start_next_seek)
            else:
                self._start_next_seek()
            return

        self._highlight_row(row_id)
        self.start_angle = self.current_angle
        self.target_angle = target
        self.frame = 0
        self.active_step = (algo_label, frm_cyl, to_cyl)
        self._set_status_dot(PALETTE["amber"])
        self.hud_algo.config(text=f"{algo_label}: {frm_cyl} → {to_cyl}", fg=PALETTE["text_primary"])
        self._animate_step()

    def _animate_step(self):
        self.frame += 1
        t = self.frame / ANIMATION_STEPS
        eased = t * t * (3 - 2 * t)

        self.current_angle = self.start_angle + (self.target_angle - self.start_angle) * eased
        self.draw_arm(self.current_angle)

        algo_label, frm_cyl, to_cyl = self.active_step
        interp_cyl = int(round(frm_cyl + (to_cyl - frm_cyl) * eased))
        self.hud_cylinder.config(text=f"HEAD CYLINDER: {interp_cyl}", fg=PALETTE["amber"])

        if self.frame < ANIMATION_STEPS:
            self.animation_id = self.root.after(FRAME_DELAY_MS, self._animate_step)
        else:
            self.current_angle = self.target_angle
            self.draw_arm(self.current_angle)
            self.hud_cylinder.config(text=f"SERVICED CYLINDER: {to_cyl}", fg=PALETTE["emerald"])
            self.animation_id = self.root.after(220, self._start_next_seek)


class DiskSimulatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PAK! TRACK, GANERN! — Disk Scheduling Studio")
        self.root.geometry("1320x740")
        self.root.minsize(1040, 640)
        self.pending_seq_text = "FINAL SEQUENCE: —"

        logo_path = HERE / "logo.png"
        if logo_path.exists():
            self.app_logo = ImageTk.PhotoImage(file=logo_path)
            self.root.iconphoto(True, self.app_logo)

        apply_modern_theme(self.root)
        self.create_widgets()

    def create_widgets(self):
        title_font = pick_font(["Segoe UI", "SF Pro Display", "Inter", "DejaVu Sans", "Arial"], 18, "bold")
        sub_font = pick_font(["Segoe UI", "SF Pro Text", "Inter", "DejaVu Sans", "Arial"], 10)
        badge_font = pick_font(["Cascadia Code", "Fira Code", "Consolas", "Courier New"], 8, "bold")

        header_frame = tk.Frame(
            self.root,
            height=74,
            bg=PALETTE["bg_header_bot"],
            highlightbackground=PALETTE["border"],
            highlightthickness=1,
        )
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)

        grad_canvas = tk.Canvas(header_frame, highlightthickness=0, bd=0)
        grad_canvas.place(x=0, y=0, relwidth=1.0, relheight=1.0)

        def _draw_banner(event):
            if event.width < 10 or event.height < 10:
                return
            grad = make_vertical_gradient(
                event.width, event.height, PALETTE["bg_header_top"], PALETTE["bg_header_bot"]
            )
            grad_canvas.bg_photo = ImageTk.PhotoImage(grad)
            grad_canvas.delete("all")
            grad_canvas.create_image(0, 0, anchor="nw", image=grad_canvas.bg_photo)
            grad_canvas.create_line(0, event.height - 2, event.width, event.height - 2, fill=PALETTE["accent"], width=2)

        header_frame.bind("<Configure>", _draw_banner)

        banner_inner = tk.Frame(header_frame, bg=PALETTE["bg_header_top"])
        banner_inner.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            banner_inner,
            text="PAK! TRACK, GANERN!",
            font=title_font,
            bg=PALETTE["bg_header_top"],
            fg=PALETTE["text_primary"],
        ).pack()

        tk.Label(
            banner_inner,
            text="FCFS  •  SSTF  •  SCAN (ELEVATOR) — Interactive Head Seek Visualizer",
            font=sub_font,
            bg=PALETTE["bg_header_top"],
            fg=PALETTE["accent"],
        ).pack(pady=(2, 0))

        main_container = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_container.pack(fill=tk.BOTH, expand=True, padx=16, pady=(12, 16))

        input_frame = ttk.LabelFrame(main_container, text="  Disk Parameters  ", padding=(16, 14, 16, 14))
        main_container.add(input_frame, weight=1)

        range_row = ttk.Frame(input_frame)
        range_row.pack(fill=tk.X, pady=(2, 12))

        min_col = ttk.Frame(range_row)
        min_col.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 6))
        ttk.Label(min_col, text="MIN CYLINDER", style="Field.TLabel").pack(anchor=tk.W, pady=(0, 4))
        self.entry_min = ttk.Entry(min_col)
        self.entry_min.insert(0, "0")
        self.entry_min.pack(fill=tk.X)

        max_col = ttk.Frame(range_row)
        max_col.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(6, 0))
        ttk.Label(max_col, text="MAX CYLINDER", style="Field.TLabel").pack(anchor=tk.W, pady=(0, 4))
        self.entry_max = ttk.Entry(max_col)
        self.entry_max.insert(0, "199")
        self.entry_max.pack(fill=tk.X)

        ttk.Label(input_frame, text="INITIAL HEAD POSITION", style="Field.TLabel").pack(anchor=tk.W, pady=(2, 4))
        self.entry_head = ttk.Entry(input_frame)
        self.entry_head.insert(0, "53")
        self.entry_head.pack(fill=tk.X, pady=(0, 12))

        ttk.Label(input_frame, text="REQUEST QUEUE (COMMA-SEPARATED)", style="Field.TLabel").pack(anchor=tk.W, pady=(2, 4))
        self.entry_requests = ttk.Entry(input_frame)
        self.entry_requests.insert(0, "98, 183, 37, 122, 14, 124, 65, 67")
        self.entry_requests.pack(fill=tk.X, pady=(0, 12))

        ttk.Label(input_frame, text="SCHEDULING ALGORITHM", style="Field.TLabel").pack(anchor=tk.W, pady=(2, 4))
        self.algo_var = tk.StringVar(value="First-Come, First-Served (FCFS)")
        algo_combobox = ttk.Combobox(
            input_frame,
            textvariable=self.algo_var,
            state="readonly",
            values=[
                "First-Come, First-Served (FCFS)",
                "Shortest Seek Time First (SSTF)",
                "SCAN (Elevator)",
                "Run All Algorithms",
            ],
        )
        algo_combobox.pack(fill=tk.X, pady=(0, 14))
        algo_combobox.bind("<<ComboboxSelected>>", self.on_algo_change)

        self.scan_frame = ttk.LabelFrame(input_frame, text="  SCAN Sweep Direction  ", padding=(12, 8, 12, 10))
        self.scan_dir_var = tk.StringVar(value="right")
        ttk.Radiobutton(
            self.scan_frame, text="Moving Upward (→ High)", variable=self.scan_dir_var, value="right"
        ).pack(anchor=tk.W, pady=3)
        ttk.Radiobutton(
            self.scan_frame, text="Moving Downward (← Low)", variable=self.scan_dir_var, value="left"
        ).pack(anchor=tk.W, pady=3)
        self.scan_frame.pack_forget()

        self.run_btn = ttk.Button(input_frame, text="▶  Run Simulation", style="Accent.TButton", command=self.run_process)
        self.run_btn.pack(fill=tk.X, pady=(6, 8))

        tk.Label(
            input_frame,
            text="TIP: Drag column dividers to resize panels",
            font=badge_font,
            bg=PALETTE["bg_panel"],
            fg=PALETTE["text_muted"],
        ).pack(anchor=tk.W, pady=(4, 0))

        output_frame = ttk.LabelFrame(main_container, text="  Movement Log  ", padding=(14, 12, 14, 12))
        main_container.add(output_frame, weight=2)

        self.output_status = ttk.Label(
            output_frame,
            text="Configure parameters on the left and click Run Simulation.",
            style="Muted.TLabel",
        )
        self.output_status.pack(side=tk.TOP, anchor=tk.W, pady=(0, 8))

        seq_box = tk.Frame(
            output_frame,
            bg=PALETTE["hud_bg"],
            padx=10,
            pady=7,
            highlightbackground=PALETTE["border"],
            highlightthickness=1,
        )
        seq_box.pack(side=tk.BOTTOM, fill=tk.X, pady=(8, 0))

        self.final_seq_label = tk.Label(
            seq_box,
            text="FINAL SEQUENCE: —",
            bg=PALETTE["hud_bg"],
            fg=PALETTE["accent"],
            font=pick_font(["Cascadia Code", "Fira Code", "Consolas", "Courier New"], 9, "bold"),
            justify=tk.LEFT,
            anchor=tk.W,
            wraplength=460,
        )
        self.final_seq_label.pack(fill=tk.X)

        tree_container = ttk.Frame(output_frame)
        tree_container.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        columns = ("algorithm", "from", "to", "movement")
        self.output_tree = ttk.Treeview(tree_container, columns=columns, show="headings")

        self.output_tree.heading("algorithm", text="Algorithm")
        self.output_tree.heading("from", text="From")
        self.output_tree.heading("to", text="To")
        self.output_tree.heading("movement", text="Distance")

        self.output_tree.column("algorithm", width=145, anchor=tk.W)
        self.output_tree.column("from", width=65, anchor=tk.CENTER)
        self.output_tree.column("to", width=65, anchor=tk.CENTER)
        self.output_tree.column("movement", width=115, anchor=tk.CENTER)

        self.output_tree.tag_configure("even", background=PALETTE["row_even"])
        self.output_tree.tag_configure("odd", background=PALETTE["row_odd"])
        self.output_tree.tag_configure(
            "total",
            background=PALETTE["row_total"],
            foreground=PALETTE["amber"],
            font=pick_font(["Cascadia Code", "Fira Code", "Consolas", "Courier New"], 9, "bold"),
        )
        self.output_tree.tag_configure("separator", background=PALETTE["border_subtle"])

        self.output_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.output_tree.yview)
        self.output_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        visual_frame = ttk.LabelFrame(main_container, text="  Actuator & Platter Visual  ", padding=(12, 12, 12, 12))
        main_container.add(visual_frame, weight=2)

        self.disk_animation = DiskAnimationPanel(
            visual_frame,
            treeview=self.output_tree,
            on_complete=self._reveal_final_sequence,
        )

    def _reveal_final_sequence(self):
        self.final_seq_label.config(text=self.pending_seq_text)

    def on_algo_change(self, event):
        selected = self.algo_var.get()
        if "SCAN" in selected or "Run All" in selected:
            self.scan_frame.pack(fill=tk.X, pady=(0, 14), before=self.run_btn)
        else:
            self.scan_frame.pack_forget()

    def populate_treeview(self, algo_name, full_sequence):
        if not full_sequence or len(full_sequence) < 2:
            return [], None

        step_ids = []
        for i in range(len(full_sequence) - 1):
            frm = full_sequence[i]
            to_pos = full_sequence[i + 1]
            mov = abs(to_pos - frm)
            algo_label = algo_name if i == 0 else ""
            row_tag = "even" if i % 2 == 0 else "odd"
            row_id = self.output_tree.insert("", tk.END, values=(algo_label, frm, to_pos, mov), tags=(row_tag,))
            step_ids.append(row_id)

        total_mov = sum(abs(full_sequence[j + 1] - full_sequence[j]) for j in range(len(full_sequence) - 1))
        total_id = self.output_tree.insert(
            "",
            tk.END,
            values=(f"TOTAL DISTANCE ({algo_name})", "", "", total_mov),
            tags=("total",),
        )
        self.output_tree.insert("", tk.END, values=("", "", "", ""), tags=("separator",))

        return step_ids, total_id

    def run_process(self):
        self.disk_animation.stop()
        self.final_seq_label.config(text="FINAL SEQUENCE: —")
        self.pending_seq_text = "FINAL SEQUENCE: —"

        try:
            disk_min = int(self.entry_min.get().strip())
            disk_max = int(self.entry_max.get().strip())
            initial_head = int(self.entry_head.get().strip())

            req_raw = self.entry_requests.get().strip()
            requests = [int(r.strip()) for r in req_raw.split(",") if r.strip() != ""] if req_raw else []
        except ValueError:
            messagebox.showerror("Input Error", "Please ensure all cylinder numbers and requests are valid integers.")
            return

        if disk_min < 0 or disk_max < 0 or initial_head < 0 or any(r < 0 for r in requests):
            messagebox.showerror("Validation Error", "Negative cylinder numbers are not allowed.")
            return
        if disk_min >= disk_max:
            messagebox.showerror("Validation Error", "Minimum cylinder must be less than maximum cylinder.")
            return
        if not (disk_min <= initial_head <= disk_max):
            messagebox.showerror("Validation Error", f"Initial head ({initial_head}) must be between {disk_min} and {disk_max}.")
            return
        for r in requests:
            if not (disk_min <= r <= disk_max):
                messagebox.showerror("Validation Error", f"Request ({r}) falls outside disk bounds ({disk_min}-{disk_max}).")
                return

        selected_algo = self.algo_var.get()

        for item in self.output_tree.get_children():
            self.output_tree.delete(item)

        runs = []

        try:
            if "First-Come" in selected_algo or "Run All" in selected_algo:
                res = run_fcfs(initial_head, requests)
                seq = res[0] if isinstance(res, tuple) else res
                full_seq = [initial_head] + list(seq)
                step_ids, total_id = self.populate_treeview("FCFS", full_seq)
                runs.append(("FCFS", full_seq, step_ids, total_id))

            if "Shortest Seek" in selected_algo or "Run All" in selected_algo:
                res = run_sstf(initial_head, requests)
                seq = res[0] if isinstance(res, tuple) else res
                full_seq = [initial_head] + list(seq)
                step_ids, total_id = self.populate_treeview("SSTF", full_seq)
                runs.append(("SSTF", full_seq, step_ids, total_id))

            if "SCAN" in selected_algo or "Run All" in selected_algo:
                direction = self.scan_dir_var.get()
                res = run_scan(initial_head, requests, disk_min, disk_max, direction=direction)
                seq = res[0] if isinstance(res, tuple) else res
                full_seq = [initial_head] + list(seq)
                label = "SCAN (→ High)" if direction == "right" else "SCAN (← Low)"
                step_ids, total_id = self.populate_treeview(label, full_seq)
                runs.append((label, full_seq, step_ids, total_id))

            seq_lines = [
                f"{label}: {' -> '.join(str(cyl) for cyl in full_seq)}"
                for label, full_seq, _, _ in runs
            ]
            self.pending_seq_text = (
                "FINAL SEQUENCE:\n" + "\n".join(seq_lines) if seq_lines else "FINAL SEQUENCE: —"
            )
            self.output_status.config(text=f"Loaded {len(runs)} run(s) • Range [{disk_min}..{disk_max}] • Head {initial_head}")
        except Exception as e:
            messagebox.showerror("Backend Error", f"Error executing algorithm: {str(e)}\nPlease check your backend modules.")
            return

        self.disk_animation.play_runs(runs, disk_min, disk_max)


if __name__ == "__main__":
    root = tk.Tk()
    app = DiskSimulatorGUI(root)
    root.mainloop()
