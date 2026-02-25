import tkinter as tk
from tkinter import ttk, messagebox

class PettyCashApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Petty Cash Record")
        self.root.geometry("500x600")

        # --- Top Section: Inputs ---
        top_frame = tk.Frame(self.root, pady=10)
        top_frame.pack(fill="x")

        tk.Label(top_frame, text="🆕 New Record", font=("Arial", 12, "bold")).grid(row=0, columnspan=2, pady=5)

        tk.Label(top_frame, text="Date (DD/MM/YY):").grid(row=1, column=0, padx=5, sticky="e")
        self.ent_date = tk.Entry(top_frame)
        self.ent_date.grid(row=1, column=1, pady=2)

        tk.Label(top_frame, text="Item:").grid(row=2, column=0, padx=5, sticky="e")
        self.ent_item = tk.Entry(top_frame)
        self.ent_item.grid(row=2, column=1, pady=2)

        tk.Label(top_frame, text="Amount ($):").grid(row=3, column=0, padx=5, sticky="e")
        self.ent_amount = tk.Entry(top_frame)
        self.ent_amount.grid(row=3, column=1, pady=2)

        btn_frame = tk.Frame(top_frame)
        btn_frame.grid(row=4, columnspan=2, pady=10)

        tk.Button(btn_frame, text="Add Record", command=self.add_record, bg="#d1ffcf").pack(side="left", padx=5)
        tk.Button(btn_frame, text="Delete Selected", command=self.delete_record, bg="#ffcfcf").pack(side="left", padx=5)

        # --- Middle Section: List View ---
        list_frame = tk.Frame(self.root)
        list_frame.pack(fill="both", expand=True, padx=10)

        columns = ("date", "item", "amount")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")
        self.tree.heading("date", text="Date")
        self.tree.heading("item", text="Item Description")
        self.tree.heading("amount", text="Amount")
        self.tree.column("amount", width=100)
        self.tree.pack(fill="both", expand=True)

        # --- Total Display Section ---
        self.total_label = tk.Label(self.root, text="Total Use: $0.00", font=("Arial", 11, "bold"), fg="blue")
        self.total_label.pack(anchor="e", padx=20, pady=5)

        # --- Bottom Section: Actions ---
        bottom_frame = tk.Frame(self.root, pady=10)
        bottom_frame.pack(fill="x")

        tk.Button(bottom_frame, text="📄 Export Record to .txt", command=self.export_to_txt).pack(side="left", padx=20)
        tk.Button(bottom_frame, text="🗑️ Clean All Records", command=self.clear_all, fg="red").pack(side="right", padx=20)

    def calculate_total(self):
        """Calculates the sum of all values in the Amount column."""
        total = 0.0
        for item_id in self.tree.get_children():
            try:
                # Retrieve the value from the 3rd column (index 2)
                value = float(self.tree.item(item_id)['values'][2])
                total += value
            except (ValueError, IndexError):
                continue
        self.total_label.config(text=f"Total Use: ${total:.2f}")

    def add_record(self):
        date = self.ent_date.get()
        item = self.ent_item.get()
        amount = self.ent_amount.get()

        if date and item and amount:
            try:
                # Validate that amount is a number
                float(amount)
                self.tree.insert("", "end", values=(date, item, amount))
                self.calculate_total() # Update total
                self.ent_date.delete(0, tk.END)
                self.ent_item.delete(0, tk.END)
                self.ent_amount.delete(0, tk.END)
            except ValueError:
                messagebox.showerror("Input Error", "Amount must be a number.")
        else:
            messagebox.showwarning("Input Error", "Please fill in all fields.")

    def delete_record(self):
        selected_item = self.tree.selection()
        if selected_item:
            self.tree.delete(selected_item)
            self.calculate_total() # Update total
        else:
            messagebox.showwarning("Selection Error", "Please select a record to delete.")

    def clear_all(self):
        if messagebox.askyesno("Confirm", "Are you sure you want to delete ALL records?"):
            for item in self.tree.get_children():
                self.tree.delete(item)
            self.calculate_total() # Reset total

    def export_to_txt(self):
        records = self.tree.get_children()
        if not records:
            messagebox.showwarning("Export Error", "No data to export.")
            return

        with open("petty_cash_report.txt", "w") as f:
            f.write("PETTY CASH RECORD REPORT\n")
            f.write("-" * 40 + "\n")
            f.write(f"{'Date':<15} {'Item':<20} {'Amount':<10}\n")
            for item_id in records:
                val = self.tree.item(item_id)['values']
                f.write(f"{val[0]:<15} {val[1]:<20} ${val[2]:<10}\n")
            f.write("-" * 40 + "\n")
            f.write(f"{'TOTAL USE:':<36} {self.total_label.cget('text')}\n")
        
        messagebox.showinfo("Success", "Records exported to 'petty_cash_report.txt'")

if __name__ == "__main__":
    root = tk.Tk()
    app = PettyCashApp(root)
    root.mainloop()