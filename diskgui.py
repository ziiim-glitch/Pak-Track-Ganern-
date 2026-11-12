import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from PIL import Image, ImageTk, ImageDraw
import math

HERE = Path(__file__).resolve().parent
BASE_FILE = HERE / "IMG_4743.png"
ARM_FILE = HERE / "IMG_4744.png"

ORIG_W, ORIG_H = 971, 1410
ARM_PIVOT = (400, 1160)
BODY_PIVOT = (140, 1180)

OUTER_ANGLE = 17.0
INNER_ANGLE = -17.0
ANIMATION_STEPS = 24
FRAME_DELAY_MS = 16

# colorss
PALETTE = {
    "bg_main": "#CFD4DC",        
    "bg_panel": "#DDE1E7",     
    "bg_card": "#EAEDF1",       
    "bg_header_top": "#F4F6F9",  
    "bg_header_bot": "#F4F6F9",
    "border": "#8D96A5",         
    "accent": "#4A5568",        
    "accent_hover": "#2D3748",   
    "accent_text": "#F8FAFC",    
    "text_dark": "#1A202C",     
    "text_muted": "#4A5568",     
    "row_even": "#F1F3F6",       
    "row_odd": "#E2E6EC",        
    "row_select": "#4A5568",     
    "hud_bg": "#1F242D",         
    "hud_text": "#CBD5E1",       
    "hud_accent": "#E2E8F0",     
    "hud_active": "#FFFFFF",     
}


def make_vertical_gradient(width, height, top_hex, bottom_hex):
    """Generates a smooth vertical metallic gradient image using Pillow."""
    width = max(1, width)
    height = max(1, height)
    img = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(img)

    r1, g1, b1 = tuple(int(top_hex.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
    r2, g2, b2 = tuple(int(bottom_hex.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))

    for y in range(height):
        t = y / max(1, height - 1)
        sheen = 0.5 - 0.5 * math.cos(t * math.pi)
        r = int(r1 + (r2 - r1) * sheen)
        g = int(g1 + (g2 - g1) * sheen)
        b = int(b1 + (b2 - b1) * sheen)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    return img


def apply_metallic_theme(root):
    """Applies the metallic silver theme globally across gui.py and diskgui.py."""
    root.configure(bg=PALETTE["bg_main"])

    style = ttk.Style(root)
    style.theme_use("clam")

    style.configure("TFrame", background=PALETTE["bg_panel"])
    style.configure(
        "TLabelframe",
        background=PALETTE["bg_panel"],
        bordercolor=PALETTE["border"],
        relief="groove",
        borderwidth=2,
    )
    style.configure(
        "TLabelframe.Label",
        background=PALETTE["bg_panel"],
        foreground=PALETTE["text_dark"],
        font=("Arial", 10, "bold"),
        padding=(6, 4, 6, 2),
    )

    style.configure(
        "TLabel",
        background=PALETTE["bg_panel"],
        foreground=PALETTE["text_dark"],
        font=("Arial", 9),
    )
    style.configure(
        "TRadiobutton",
        background=PALETTE["bg_panel"],
        foreground=PALETTE["text_dark"],
        font=("Arial", 9),
    )
    style.map("TRadiobutton", background=[("active", PALETTE["bg_card"])])

    style.configure(
        "TEntry",
        fieldbackground=PALETTE["bg_card"],
        foreground=PALETTE["text_dark"],
        bordercolor=PALETTE["border"],
        insertcolor=PALETTE["text_dark"],
        padding=4,
    )
    style.configure(
        "TCombobox",
        fieldbackground=PALETTE["bg_card"],
        background=PALETTE["bg_header_bot"],
        foreground=PALETTE["text_dark"],
        arrowcolor=PALETTE["text_dark"],
        bordercolor=PALETTE["border"],
        padding=4,
    )
    style.map(
        "TCombobox",
        fieldbackground=[("readonly", PALETTE["bg_card"])],
        selectbackground=[("readonly", PALETTE["row_select"])],
        selectforeground=[("readonly", PALETTE["accent_text"])],
    )

    style.configure(
        "TButton",
        background=PALETTE["accent"],
        foreground=PALETTE["accent_text"],
        bordercolor=PALETTE["text_dark"],
        font=("Arial", 10, "bold"),
        padding=(10, 6),
    )
    style.map(
        "TButton",
        background=[("active", PALETTE["accent_hover"]), ("pressed", "#1A202C")],
        foreground=[("active", "#FFFFFF")],
    )

    style.configure("TPanedwindow", background=PALETTE["bg_main"])
    style.configure("Sash", sashthickness=5, background=PALETTE["border"])
    style.configure(
        "Vertical.TScrollbar",
        background=PALETTE["bg_header_bot"],
        troughcolor=PALETTE["bg_panel"],
        bordercolor=PALETTE["border"],
        arrowcolor=PALETTE["text_dark"],
    )

    style.configure(
        "Treeview",
        background=PALETTE["row_even"],
        fieldbackground=PALETTE["row_even"],
        foreground=PALETTE["text_dark"],
        bordercolor=PALETTE["border"],
        rowheight=25,
        font=("Arial", 9),
    )
    style.configure(
        "Treeview.Heading",
        background=PALETTE["bg_header_bot"],
        foreground=PALETTE["text_dark"],
        bordercolor=PALETTE["border"],
        font=("Arial", 9, "bold"),
        padding=(4, 5),
    )
    style.map("Treeview.Heading", background=[("active", PALETTE["bg_header_top"])])
    style.map(
        "Treeview",
        background=[("selected", PALETTE["row_select"])],
        foreground=[("selected", "#FFFFFF")],
    )

    _style_legacy_tk_widgets(root)


def _style_legacy_tk_widgets(widget):
    """Automatically upgrades standard tk.Frame and tk.Label widgets in gui.py to metallic silver."""
    for child in widget.winfo_children():
        if isinstance(child, tk.Frame) and not isinstance(child, ttk.Frame):
            child.configure(bg=PALETTE["bg_header_bot"], highlightbackground=PALETTE["border"], highlightthickness=1)
            grad_canvas = tk.Canvas(child, height=64, highlightthickness=0, bd=0)
            grad_canvas.place(x=0, y=0, relwidth=1.0, relheight=1.0)
            tk.Misc.lower(grad_canvas)

            labels = [w for w in child.winfo_children() if isinstance(w, tk.Label)]
            for idx, lbl in enumerate(labels):
                lbl.configure(
                    bg=PALETTE["bg_header_top"],
                    fg=PALETTE["text_dark"] if idx == 0 else PALETTE["text_muted"],
                )

            def _redraw_header(event, c=grad_canvas):
                if event.width < 10 or event.height < 10:
                    return
                grad = make_vertical_gradient(
                    event.width, event.height, PALETTE["bg_header_top"], PALETTE["bg_header_bot"]
                )
                c.grad_photo = ImageTk.PhotoImage(grad)
                c.delete("all")
                c.create_image(0, 0, anchor="nw", image=c.grad_photo)
                c.create_line(0, event.height - 1, event.width, event.height - 1, fill=PALETTE["border"])

            child.bind("<Configure>", _redraw_header)


class DiskAnimationPanel:
    """Embeds the portrait HDD platter and animated actuator arm inside a parent frame."""

    def __init__(self, parent_frame, treeview=None):
        self.parent = parent_frame
        self.root = parent_frame.winfo_toplevel()
        self.treeview = treeview

        apply_metallic_theme(self.root)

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
                "Place IMG_4743.png and IMG_4744.png in the same folder as diskgui.py."
            )
            return

        self.raw_base = Image.open(BASE_FILE).convert("RGBA")
        original_arm = Image.open(ARM_FILE).convert("RGBA")
        self.arm_bbox = original_arm.getbbox()
        self.raw_arm = original_arm.crop(self.arm_bbox)

    def build_ui(self):
        hud_frame = tk.Frame(
            self.parent,
            bg=PALETTE["hud_bg"],
            padx=10,
            pady=7,
            highlightbackground=PALETTE["border"],
            highlightthickness=1,
        )
        hud_frame.pack(fill=tk.X, side=tk.TOP)

        self.hud_algo = tk.Label(
            hud_frame,
            text="Algorithm: Ready",
            bg=PALETTE["hud_bg"],
            fg=PALETTE["hud_text"],
            font=("Arial", 9, "bold"),
        )
        self.hud_algo.pack(anchor=tk.W)

        self.hud_cylinder = tk.Label(
            hud_frame,
            text="Head Cylinder: —",
            bg=PALETTE["hud_bg"],
            fg=PALETTE["hud_accent"],
            font=("Arial", 9, "bold"),
        )
        self.hud_cylinder.pack(anchor=tk.W, pady=(2, 0))

        self.canvas = tk.Canvas(
            self.parent,
            bg="#12151B",
            highlightthickness=1,
            highlightbackground=PALETTE["border"],
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.base_item = self.canvas.create_image(0, 0, anchor="nw")
        self.arm_item = self.canvas.create_image(0, 0, anchor="center")
        self.canvas.bind("<Configure>", self.on_canvas_resize)

    def on_canvas_resize(self, event):
        if self.raw_base is None or self.raw_arm is None:
            return
        if event.width < 20 or event.height < 20:
            return
        if (event.width, event.height) == self.last_canvas_size:
            return
        self.last_canvas_size = (event.width, event.height)

        aspect = ORIG_W / ORIG_H
        target_h = event.height - 10
        target_w = int(target_h * aspect)
        if target_w > event.width - 10:
            target_w = event.width - 10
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
        paste_at = (
            self.rotation_center[0] - pivot_x,
            self.rotation_center[1] - pivot_y,
        )
        self.arm_canvas_img.alpha_composite(resized_arm, paste_at)

        self.body_pivot_screen = (
            offset_x + int(BODY_PIVOT[0] * scale_x),
            offset_y + int(BODY_PIVOT[1] * scale_y),
        )

        self.draw_arm(self.current_angle)

    def draw_arm(self, angle):
        if self.arm_canvas_img is None:
            return
        rotated = self.arm_canvas_img.rotate(
            angle, resample=Image.Resampling.BICUBIC, center=self.rotation_center
        )
        self.arm_photo = ImageTk.PhotoImage(rotated)
        self.canvas.itemconfigure(self.arm_item, image=self.arm_photo)
        self.canvas.coords(
            self.arm_item, self.body_pivot_screen[0], self.body_pivot_screen[1]
        )

    def cylinder_to_angle(self, cylinder, disk_min, disk_max):
        if disk_max == disk_min:
            return 0.0
        ratio = (cylinder - disk_min) / (disk_max - disk_min)
        ratio = max(0.0, min(1.0, ratio))
        return OUTER_ANGLE + ratio * (INNER_ANGLE - OUTER_ANGLE)

    def _highlight_row(self, row_id):
        """Highlights the given row in the Treeview and scrolls it into view."""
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

    def play_runs(self, runs, disk_min, disk_max):
        """
        runs: list of (algo_label, full_sequence, step_row_ids, total_row_id)
        """
        self.stop()
        for entry in runs:
            algo_label = entry[0]
            full_seq = entry[1]
            step_ids = entry[2] if len(entry) > 2 else []
            total_id = entry[3] if len(entry) > 3 else None

            if not full_seq:
                continue

            # Initial head snap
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
            self.hud_algo.config(text="Simulation Complete", fg=PALETTE["hud_accent"])
            return

        kind, algo_label, frm_cyl, to_cyl, disk_min, disk_max, row_id = self.seek_queue.pop(0)
        target = self.cylinder_to_angle(to_cyl, disk_min, disk_max)

        if kind == "init":
            self.current_angle = target
            self.draw_arm(self.current_angle)
            self._highlight_row(row_id)
            self.hud_algo.config(text=f"Algorithm: {algo_label}", fg=PALETTE["hud_active"])
            self.hud_cylinder.config(text=f"Initial Head: {to_cyl}")
            self.animation_id = self.root.after(300, self._start_next_seek)
            return

        if kind == "total":
            self._highlight_row(row_id)
            self.hud_algo.config(text=f"{algo_label} — Complete", fg=PALETTE["hud_accent"])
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

        self.hud_algo.config(text=f"Algorithm: {algo_label} ({frm_cyl} -> {to_cyl})", fg=PALETTE["hud_active"])
        self._animate_step()

    def _animate_step(self):
        self.frame += 1
        t = self.frame / ANIMATION_STEPS
        eased = t * t * (3 - 2 * t)

        self.current_angle = self.start_angle + (self.target_angle - self.start_angle) * eased
        self.draw_arm(self.current_angle)

        algo_label, frm_cyl, to_cyl = self.active_step
        interp_cyl = int(round(frm_cyl + (to_cyl - frm_cyl) * eased))
        self.hud_cylinder.config(text=f"Head Cylinder: {interp_cyl}")

        if self.frame < ANIMATION_STEPS:
            self.animation_id = self.root.after(FRAME_DELAY_MS, self._animate_step)
        else:
            self.current_angle = self.target_angle
            self.draw_arm(self.current_angle)
            self.hud_cylinder.config(text=f"Serviced Cylinder: {to_cyl}")
            self.animation_id = self.root.after(220, self._start_next_seek)