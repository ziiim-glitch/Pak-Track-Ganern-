import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from PIL import ImageTk

from FCFS import run_fcfs
from SSTF import run_sstf
from SCAN import run_scan
from diskgui import DiskAnimationPanel


class DiskSimulatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PAK! TRACK, GANERN!")
        self.root.geometry("1280x720")
        self.root.minsize(1020, 620)

        # Optional custom window icon (place logo.png in the same folder)
        logo_path = Path(__file__).resolve().parent / "logo.png"
        if logo_path.exists():
            self.app_logo = ImageTk.PhotoImage(file=logo_path)
            self.root.iconphoto(True, self.app_logo)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TLabelframe.Label", font=("Arial", 10, "bold"), padding=(0, 6, 0, 2))
        style.configure("Treeview", rowheight=24)

        self.create_widgets()

    def create_widgets(self):
        # --- TOP HEADER ---
        header_frame = tk.Frame(self.root, pady=12)
        header_frame.pack(fill=tk.X)

        title_label = tk.Label(header_frame, text="PAK! TRACK, GANERN!", font=("Arial", 16, "bold"))
        title_label.pack()
        subtitle_label = tk.Label(header_frame, text="FCFS, SSTF, and SCAN Algorithms", font=("Arial", 10))
        subtitle_label.pack(pady=(2, 0))

        # --- 3-COLUMN HORIZONTAL CONTAINER ---
        main_container = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=(5, 15))

        # COLUMN 1 (LEFT): DISK PARAMETERS
        input_frame = ttk.LabelFrame(main_container, text=" Disk Parameters ", padding=(15, 15, 15, 15))
        main_container.add(input_frame, weight=1)

        ttk.Label(input_frame, text="Minimum Disk Cylinder:").pack(anchor=tk.W, pady=(5, 2))
        self.entry_min = ttk.Entry(input_frame)
        self.entry_min.insert(0, "0")
        self.entry_min.pack(fill=tk.X, pady=(0, 12))

        ttk.Label(input_frame, text="Maximum Disk Cylinder:").pack(anchor=tk.W, pady=(5, 2))
        self.entry_max = ttk.Entry(input_frame)
        self.entry_max.insert(0, "199")
        self.entry_max.pack(fill=tk.X, pady=(0, 12))

        ttk.Label(input_frame, text="Initial Head Position:").pack(anchor=tk.W, pady=(5, 2))
        self.entry_head = ttk.Entry(input_frame)
        self.entry_head.insert(0, "53")
        self.entry_head.pack(fill=tk.X, pady=(0, 12))

        ttk.Label(input_frame, text="Request Queue (comma-separated):").pack(anchor=tk.W, pady=(5, 2))
        self.entry_requests = ttk.Entry(input_frame)
        self.entry_requests.insert(0, "98, 183, 37, 122, 14, 124, 65, 67")
        self.entry_requests.pack(fill=tk.X, pady=(0, 12))

        ttk.Label(input_frame, text="Select Algorithm:").pack(anchor=tk.W, pady=(5, 2))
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
        algo_combobox.pack(fill=tk.X, pady=(0, 15))
        algo_combobox.bind("<<ComboboxSelected>>", self.on_algo_change)

        self.scan_frame = ttk.LabelFrame(input_frame, text="SCAN Direction", padding=(10, 12, 10, 10))
        self.scan_dir_var = tk.StringVar(value="right")
        ttk.Radiobutton(
            self.scan_frame, text="Right / High (-> Max)", variable=self.scan_dir_var, value="right"
        ).pack(anchor=tk.W, pady=2)
        ttk.Radiobutton(
            self.scan_frame, text="Left / Low (-> Min)", variable=self.scan_dir_var, value="left"
        ).pack(anchor=tk.W, pady=2)
        self.scan_frame.pack_forget()

        self.run_btn = ttk.Button(input_frame, text="Run", command=self.run_process)
        self.run_btn.pack(fill=tk.X, pady=(5, 10))

        # COLUMN 2 (MIDDLE): OUTPUT RESULTS
        output_frame = ttk.LabelFrame(main_container, text=" Output Results ", padding=(12, 12, 12, 12))
        main_container.add(output_frame, weight=2)

        # COLUMN 3 (RIGHT): DISK VISUAL
        visual_frame = ttk.LabelFrame(main_container, text=" Disk Visual ", padding=(10, 10, 10, 10))
        main_container.add(visual_frame, weight=2)

        self.output_status = ttk.Label(
            output_frame, text="Configure parameters and click 'Run'.", font=("Arial", 9, "italic")
        )
        self.output_status.pack(anchor=tk.W, pady=(0, 8))

        columns = ("algorithm", "from", "to", "movement")
        self.output_tree = ttk.Treeview(output_frame, columns=columns, show="headings")

        self.output_tree.heading("algorithm", text="Algorithm")
        self.output_tree.heading("from", text="From")
        self.output_tree.heading("to", text="To")
        self.output_tree.heading("movement", text="Distance (Cylinders)")

        self.output_tree.column("algorithm", width=130, anchor=tk.W)
        self.output_tree.column("from", width=65, anchor=tk.CENTER)
        self.output_tree.column("to", width=65, anchor=tk.CENTER)
        self.output_tree.column("movement", width=115, anchor=tk.CENTER)

        self.output_tree.tag_configure("separator", background="#B8C0CC")
        self.output_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(output_frame, orient=tk.VERTICAL, command=self.output_tree.yview)
        self.output_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.disk_animation = DiskAnimationPanel(visual_frame, treeview=self.output_tree)

    def on_algo_change(self, event):
        selected = self.algo_var.get()
        if "SCAN" in selected or "Run All" in selected:
            self.scan_frame.pack(fill=tk.X, pady=(0, 15), before=self.run_btn)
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
            row_id = self.output_tree.insert("", tk.END, values=(algo_label, frm, to_pos, mov))
            step_ids.append(row_id)

        total_mov = sum(abs(full_sequence[j + 1] - full_sequence[j]) for j in range(len(full_sequence) - 1))
        total_id = self.output_tree.insert("", tk.END, values=(f"[{algo_name} Total]", "", "", f"{total_mov} cylinders"))
        self.output_tree.insert("", tk.END, values=("", "", "", ""), tags=("separator",))

        return step_ids, total_id

    def run_process(self):
        self.disk_animation.stop()

        try:
            disk_min = int(self.entry_min.get().strip())
            disk_max = int(self.entry_max.get().strip())
            initial_head = int(self.entry_head.get().strip())

            req_raw = self.entry_requests.get().strip()
            requests = [int(r.strip()) for r in req_raw.split(",") if r.strip() != ""] if req_raw else []
        except ValueError:
            messagebox.showerror("Input Error", "Please ensure all cylinder numbers and requests are valid integers.")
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
                label = f"SCAN ({direction.capitalize()})"
                step_ids, total_id = self.populate_treeview(label, full_seq)
                runs.append((label, full_seq, step_ids, total_id))

            self.output_status.config(text="Results loaded successfully.")
        except Exception as e:
            messagebox.showerror("Backend Error", f"Error executing algorithm: {str(e)}\nPlease check your backend modules.")
            return

        self.disk_animation.play_runs(runs, disk_min, disk_max)


if __name__ == "__main__":
    root = tk.Tk()
    app = DiskSimulatorGUI(root)
    root.mainloop()
