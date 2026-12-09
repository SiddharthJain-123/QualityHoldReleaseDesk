import tkinter as tk

class QualityHoldReleaseDesk(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Quality Hold-Release Desk [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        self.items = [
            {"id": "Item #101", "spec": "Length: 10.2mm (Pass)", "passed": True},
            {"id": "Item #102", "spec": "Length: 11.5mm (Fail / Crack)", "passed": False},
            {"id": "Item #103", "spec": "Length: 10.1mm (Pass)", "passed": True}
        ]
        self.current_idx = 0

        self._build_ui()
        self._refresh_card()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Quality Hold-Release Desk Lab", font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header, text="Review inspection criteria and approve or hold manufactured items.", font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        self.panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, padx=20, pady=20)
        self.panel.pack(fill=tk.BOTH, expand=True)

        self.item_lbl = tk.Label(self.panel, text="", font=("Segoe UI", 12, "bold"), fg="#1E293B", bg="white")
        self.item_lbl.pack(anchor="w", pady=(0, 10))

        self.spec_lbl = tk.Label(self.panel, text="", font=("Segoe UI", 11), fg="#475569", bg="white")
        self.spec_lbl.pack(anchor="w", pady=(0, 20))

        btn_row = tk.Frame(self.panel, bg="white")
        btn_row.pack(anchor="w", pady=10)

        tk.Button(btn_row, text="Approve Release", command=lambda: self._make_decision(True), bg="#10B981", fg="white", font=("Segoe UI", 9, "bold"), relief=tk.FLAT, padx=12, pady=8, cursor="hand2").pack(side=tk.LEFT, padx=(0, 10))
        tk.Button(btn_row, text="Place on Quality Hold", command=lambda: self._make_decision(False), bg="#EF4444", fg="white", font=("Segoe UI", 9, "bold"), relief=tk.FLAT, padx=12, pady=8, cursor="hand2").pack(side=tk.LEFT)

        self.status_lbl = tk.Label(self.panel, text="Status: Review item specifications.", font=("Segoe UI", 10, "bold"), fg="#3B82F6", bg="white")
        self.status_lbl.pack(anchor="w", pady=(30, 0))

    def _refresh_card(self):
        if self.current_idx < len(self.items):
            item = self.items[self.current_idx]
            self.item_lbl.config(text=f"Inspecting: {item['id']}")
            self.spec_lbl.config(text=f"Specification Data: {item['spec']}")
        else:
            self.item_lbl.config(text="Inspection Batch Complete!")
            self.spec_lbl.config(text="All items processed successfully.")

    def _make_decision(self, approved):
        if self.current_idx < len(self.items):
            item = self.items[self.current_idx]
            correct = (approved == item['passed'])
            if correct:
                self.status_lbl.config(text="Correct quality decision recorded!", fg="#10B981")
            else:
                self.status_lbl.config(text="Incorrect decision according to spec rules.", fg="#EF4444")
            self.current_idx += 1
            self.after(1200, lambda: [self._refresh_card(), self.status_lbl.config(text="Status: Next item ready.", fg="#3B82F6")])

if __name__ == "__main__":
    QualityHoldReleaseDesk().mainloop()
