
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import csv
from pathlib import Path
from datetime import date, datetime
from collections import defaultdict

# ================= CONFIGURATION =================

DB_PATH = Path(__file__).parent / "expenses.db"

BG = "#0B1120"
SIDEBAR = "#111827"
CARD = "#172235"
CARD_LIGHT = "#1E293B"
BORDER = "#29364A"
WHITE = "#F8FAFC"
MUTED = "#94A3B8"
BLUE = "#3B82F6"
GREEN = "#10B981"
RED = "#F43F5E"
PURPLE = "#A78BFA"

CATEGORIES = [
    "Salary", "Business", "Investment",
    "Food", "Transport", "Shopping",
    "Bills", "Health", "Education",
    "Entertainment", "Travel", "Other"
]


# ================= DATABASE =================

def db_connect():
    return sqlite3.connect(DB_PATH)


def create_database():
    with db_connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                transaction_type TEXT NOT NULL,
                transaction_date TEXT NOT NULL
            )
        """)


# ================= APPLICATION =================

class ExpenseTracker:

    def __init__(self, root):
        self.root = root
        self.root.title("NOVA | Expense Tracker")
        self.root.geometry("1250x820")
        self.root.minsize(1050, 700)
        self.root.configure(bg=BG)

        create_database()

        self.setup_styles()
        self.create_layout()
        self.refresh_data()

    # ================= STYLES =================

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=CARD,
            foreground=WHITE,
            fieldbackground=CARD,
            rowheight=42,
            borderwidth=0,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background=CARD_LIGHT,
            foreground=MUTED,
            font=("Segoe UI", 10, "bold"),
            borderwidth=0,
            relief="flat"
        )

        style.map(
            "Treeview",
            background=[("selected", "#294B80")],
            foreground=[("selected", WHITE)]
        )

        style.configure(
            "TCombobox",
            fieldbackground=CARD_LIGHT,
            background=CARD_LIGHT,
            foreground=WHITE,
            arrowcolor=WHITE
        )

    # ================= HELPERS =================

    def make_label(self, parent, text, size=10,
                   color=WHITE, bold=False):
        return tk.Label(
            parent,
            text=text,
            bg=parent.cget("bg"),
            fg=color,
            font=(
                "Segoe UI",
                size,
                "bold" if bold else "normal"
            )
        )

    def make_button(self, parent, text, command,
                    color=BLUE, width=None):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg=WHITE,
            activebackground=color,
            activeforeground=WHITE,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            bd=0,
            padx=15,
            pady=10,
            cursor="hand2",
            width=width
        )

    def make_entry(self, parent, width=None):
        return tk.Entry(
            parent,
            bg=CARD_LIGHT,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            font=("Segoe UI", 11),
            width=width,
            highlightthickness=1,
            highlightbackground=BORDER,
            highlightcolor=BLUE
        )

    # ================= MAIN LAYOUT =================

    def create_layout(self):
        self.create_sidebar()

        self.main = tk.Frame(self.root, bg=BG)
        self.main.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.create_header()

        self.content = tk.Frame(self.main, bg=BG)
        self.content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        self.create_summary()
        self.create_transactions()
        self.create_bottom_section()

    # ================= SIDEBAR =================

    def create_sidebar(self):
        sidebar = tk.Frame(
            self.root,
            bg=SIDEBAR,
            width=210
        )
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="NOVA",
            bg=SIDEBAR,
            fg=BLUE,
            font=("Segoe UI", 25, "bold")
        ).pack(anchor="w", padx=25, pady=(30, 3))

        tk.Label(
            sidebar,
            text="FINANCE MANAGER",
            bg=SIDEBAR,
            fg=MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=27, pady=(0, 40))

        self.sidebar_item(sidebar, "▦   Dashboard", True)
        self.sidebar_item(sidebar, "↗   Income & Expenses")
        self.sidebar_item(sidebar, "▤   Transactions")
        self.sidebar_item(sidebar, "◷   Reports")

        tk.Frame(
            sidebar,
            bg=BORDER,
            height=1
        ).pack(fill="x", padx=20, pady=25)

        tk.Label(
            sidebar,
            text="PERSONAL FINANCE",
            bg=SIDEBAR,
            fg=MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=25)

        tk.Label(
            sidebar,
            text="Your money.\nYour control.",
            bg=SIDEBAR,
            fg="#64748B",
            font=("Segoe UI", 11),
            justify="left"
        ).pack(anchor="w", padx=25, pady=20)

        tk.Label(
            sidebar,
            text="PYTHON PROJECT v2.0",
            bg=SIDEBAR,
            fg="#64748B",
            font=("Segoe UI", 8)
        ).pack(side="bottom", pady=20)

    def sidebar_item(self, parent, text, active=False):
        tk.Label(
            parent,
            text=text,
            bg="#1E3A5F" if active else SIDEBAR,
            fg=WHITE if active else MUTED,
            font=("Segoe UI", 10, "bold" if active else "normal"),
            padx=18,
            pady=13,
            anchor="w"
        ).pack(fill="x", padx=12, pady=3)

    # ================= HEADER =================

    def create_header(self):
        header = tk.Frame(self.main, bg=BG, height=95)
        header.pack(fill="x", padx=30, pady=(20, 0))

        left = tk.Frame(header, bg=BG)
        left.pack(side="left", anchor="w")

        tk.Label(
            left,
            text="Dashboard",
            bg=BG,
            fg=WHITE,
            font=("Segoe UI", 23, "bold")
        ).pack(anchor="w")

        tk.Label(
            left,
            text="Manage your personal finances",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=3)

        self.make_button(
            header,
            "+ Add Transaction",
            self.open_add_window,
            BLUE
        ).pack(side="right", pady=10)

    # ================= SUMMARY CARDS =================

    def create_summary(self):
        section = tk.Frame(self.content, bg=BG)
        section.pack(fill="x", pady=(0, 20))

        self.income_label = self.create_summary_card(
            section, "TOTAL INCOME", "$0.00", GREEN, "↗"
        )

        self.expense_label = self.create_summary_card(
            section, "TOTAL EXPENSES", "$0.00", RED, "↘"
        )

        self.balance_label = self.create_summary_card(
            section, "TOTAL BALANCE", "$0.00", BLUE, "$"
        )

    def create_summary_card(self, parent, title,
                            value, color, symbol):
        card = tk.Frame(
            parent,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 12)
        )

        tk.Label(
            card,
            text=symbol,
            bg=CARD,
            fg=color,
            font=("Segoe UI", 20, "bold")
        ).pack(anchor="w", padx=20, pady=(15, 0))

        tk.Label(
            card,
            text=title,
            bg=CARD,
            fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", padx=20, pady=(8, 4))

        label = tk.Label(
            card,
            text=value,
            bg=CARD,
            fg=color,
            font=("Segoe UI", 23, "bold")
        )

        label.pack(anchor="w", padx=20, pady=(0, 18))

        return label

    # ================= TRANSACTIONS TABLE =================

    def create_transactions(self):
        container = tk.Frame(
            self.content,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1
        )
        container.pack(fill="both", expand=True)

        top = tk.Frame(container, bg=CARD)
        top.pack(fill="x", padx=20, pady=18)

        tk.Label(
            top,
            text="Recent Transactions",
            bg=CARD,
            fg=WHITE,
            font=("Segoe UI", 15, "bold")
        ).pack(side="left")

        self.search_var = tk.StringVar()
        self.search_var.trace_add(
            "write",
            lambda *_: self.refresh_table()
        )

        search = self.make_entry(top, 22)
        search.configure(textvariable=self.search_var)
        search.pack(side="right", padx=5)

        search.insert(0, "")

        self.filter_var = tk.StringVar(value="All")

        filter_box = ttk.Combobox(
            top,
            textvariable=self.filter_var,
            values=["All", "Income", "Expense"],
            state="readonly",
            width=12
        )
        filter_box.pack(side="right", padx=8)
        filter_box.bind(
            "<<ComboboxSelected>>",
            lambda event: self.refresh_table()
        )

        table_frame = tk.Frame(container, bg=CARD)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=18,
            pady=(0, 10)
        )

        columns = (
            "id", "title", "category",
            "type", "amount", "date"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=8
        )

        headings = {
            "id": "ID",
            "title": "DESCRIPTION",
            "category": "CATEGORY",
            "type": "TYPE",
            "amount": "AMOUNT",
            "date": "DATE"
        }

        widths = {
            "id": 45,
            "title": 220,
            "category": 125,
            "type": 100,
            "amount": 130,
            "date": 125
        }

        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(
                col,
                width=widths[col],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tree.tag_configure(
            "Income",
            foreground=GREEN
        )

        self.tree.tag_configure(
            "Expense",
            foreground="#FB7185"
        )

        self.tree.bind(
            "<Double-1>",
            lambda event: self.edit_transaction()
        )

        actions = tk.Frame(container, bg=CARD)
        actions.pack(fill="x", padx=20, pady=(5, 18))

        self.make_button(
            actions,
            "Edit Selected",
            self.edit_transaction,
            "#334155"
        ).pack(side="left", padx=(0, 8))

        self.make_button(
            actions,
            "Delete Selected",
            self.delete_transaction,
            "#9F2942"
        ).pack(side="left", padx=8)

        self.make_button(
            actions,
            "Export CSV",
            self.export_csv,
            "#176B52"
        ).pack(side="right")

    # ================= CHART =================

    def create_bottom_section(self):
        container = tk.Frame(
            self.content,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        container.pack(fill="x", pady=(15, 0))

        tk.Label(
            container,
            text="Monthly Expense Overview",
            bg=CARD,
            fg=WHITE,
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=20, pady=(15, 5))

        self.chart = tk.Canvas(
            container,
            height=135,
            bg=CARD,
            highlightthickness=0
        )
        self.chart.pack(fill="x", padx=15, pady=(0, 12))

        self.chart.bind(
            "<Configure>",
            lambda event: self.draw_chart()
        )

    def draw_chart(self):
        if not hasattr(self, "chart"):
            return

        canvas = self.chart
        canvas.delete("all")

        width = canvas.winfo_width()
        height = canvas.winfo_height()

        if width < 100:
            return

        with db_connect() as conn:
            rows = conn.execute("""
                SELECT transaction_date, amount
                FROM transactions
                WHERE transaction_type = 'Expense'
            """).fetchall()

        monthly = defaultdict(float)

        for transaction_date, amount in rows:
            try:
                month = datetime.strptime(
                    transaction_date, "%Y-%m-%d"
                ).strftime("%b %Y")
                monthly[month] += amount
            except ValueError:
                continue

        current = date.today()
        months = []

        for i in range(5, -1, -1):
            month_number = current.month - i
            year = current.year

            while month_number <= 0:
                month_number += 12
                year -= 1

            month_date = date(year, month_number, 1)
            label = month_date.strftime("%b %Y")
            months.append((label, monthly.get(label, 0)))

        maximum = max((value for _, value in months), default=0)
        maximum = max(maximum, 1)

        bar_width = min(45, max(20, width // 18))
        gap = width / 6
        base_y = height - 28
        max_bar_height = height - 55

        for index, (label, amount) in enumerate(months):
            x = gap * index + gap / 2

            bar_height = (
                amount / maximum
            ) * max_bar_height

            canvas.create_rectangle(
                x - bar_width / 2,
                base_y - bar_height,
                x + bar_width / 2,
                base_y,
                fill=BLUE if amount else CARD_LIGHT,
                outline=""
            )

            canvas.create_text(
                x,
                base_y + 12,
                text=label.split()[0],
                fill=MUTED,
                font=("Segoe UI", 8)
            )

            if amount:
                canvas.create_text(
                    x,
                    base_y - bar_height - 10,
                    text=f"{amount:,.0f}",
                    fill=WHITE,
                    font=("Segoe UI", 8)
                )

    # ================= DATA =================

    def get_transactions(self):
        with db_connect() as conn:
            return conn.execute("""
                SELECT id, title, amount, category,
                       transaction_type, transaction_date
                FROM transactions
                ORDER BY transaction_date DESC, id DESC
            """).fetchall()

    def refresh_data(self):
        rows = self.get_transactions()

        income = sum(
            row[2] for row in rows
            if row[4] == "Income"
        )

        expenses = sum(
            row[2] for row in rows
            if row[4] == "Expense"
        )

        self.income_label.config(
            text=f"${income:,.2f}"
        )

        self.expense_label.config(
            text=f"${expenses:,.2f}"
        )

        self.balance_label.config(
            text=f"${income - expenses:,.2f}"
        )

        self.refresh_table()
        self.draw_chart()

    def refresh_table(self):
        if not hasattr(self, "tree"):
            return

        for item in self.tree.get_children():
            self.tree.delete(item)

        search = self.search_var.get().strip().lower()
        filter_type = self.filter_var.get()

        for row in self.get_transactions():
            transaction_id, title, amount, category, kind, trans_date = row

            if filter_type != "All" and kind != filter_type:
                continue

            if search and search not in (
                title + " " + category
            ).lower():
                continue

            self.tree.insert(
                "",
                "end",
                iid=str(transaction_id),
                values=(
                    transaction_id,
                    title,
                    category,
                    kind,
                    f"${amount:,.2f}",
                    trans_date
                ),
                tags=(kind,)
            )

    # ================= ADD / EDIT =================

    def open_add_window(self):
        self.transaction_window()

    def edit_transaction(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a transaction first."
            )
            return

        transaction_id = int(selected[0])

        with db_connect() as conn:
            row = conn.execute("""
                SELECT title, amount, category,
                       transaction_type, transaction_date
                FROM transactions WHERE id = ?
            """, (transaction_id,)).fetchone()

        if row:
            self.transaction_window(
                transaction_id,
                row
            )

    def transaction_window(self, transaction_id=None, existing=None):
        window = tk.Toplevel(self.root)
        window.title(
            "Edit Transaction" if existing else "Add Transaction"
        )
        window.geometry("440x560")
        window.resizable(False, False)
        window.configure(bg=BG)
        window.transient(self.root)
        window.grab_set()

        heading = "Edit Transaction" if existing else "New Transaction"

        tk.Label(
            window,
            text=heading,
            bg=BG,
            fg=WHITE,
            font=("Segoe UI", 19, "bold")
        ).pack(pady=(25, 5))

        tk.Label(
            window,
            text="Enter your transaction details",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(pady=(0, 20))

        form = tk.Frame(window, bg=BG)
        form.pack(fill="x", padx=35)

        def add_field(label):
            tk.Label(
                form,
                text=label,
                bg=BG,
                fg=MUTED,
                font=("Segoe UI", 10, "bold")
            ).pack(anchor="w", pady=(8, 5))

        add_field("Description")
        title_entry = self.make_entry(form)
        title_entry.pack(fill="x", ipady=9)

        add_field("Amount")
        amount_entry = self.make_entry(form)
        amount_entry.pack(fill="x", ipady=9)

        add_field("Transaction Type")
        type_var = tk.StringVar(value="Expense")

        type_combo = ttk.Combobox(
            form,
            textvariable=type_var,
            values=["Income", "Expense"],
            state="readonly",
            font=("Segoe UI", 11)
        )
        type_combo.pack(fill="x", ipady=5)

        add_field("Category")
        category_var = tk.StringVar(value="Other")

        category_combo = ttk.Combobox(
            form,
            textvariable=category_var,
            values=CATEGORIES,
            state="readonly",
            font=("Segoe UI", 11)
        )
        category_combo.pack(fill="x", ipady=5)

        add_field("Date (YYYY-MM-DD)")
        date_entry = self.make_entry(form)
        date_entry.pack(fill="x", ipady=9)

        if existing:
            title_entry.insert(0, existing[0])
            amount_entry.insert(0, str(existing[1]))
            category_var.set(existing[2])
            type_var.set(existing[3])
            date_entry.insert(0, existing[4])
        else:
            date_entry.insert(0, date.today().isoformat())

        def save():
            title = title_entry.get().strip()
            amount_text = amount_entry.get().strip()
            kind = type_var.get()
            category = category_var.get()
            trans_date = date_entry.get().strip()

            if not title:
                messagebox.showwarning(
                    "Validation",
                    "Enter a description.",
                    parent=window
                )
                return

            try:
                amount = float(amount_text)

                if amount <= 0 or amount != amount or amount == float("inf"):
                    raise ValueError

            except ValueError:
                messagebox.showwarning(
                    "Validation",
                    "Enter a valid amount greater than zero.",
                    parent=window
                )
                return

            try:
                datetime.strptime(trans_date, "%Y-%m-%d")
            except ValueError:
                messagebox.showwarning(
                    "Validation",
                    "Date must be in YYYY-MM-DD format.",
                    parent=window
                )
                return

            if kind not in ("Income", "Expense"):
                return

            if category not in CATEGORIES:
                return

            try:
                with db_connect() as conn:
                    if transaction_id is None:
                        conn.execute("""
                            INSERT INTO transactions
                            (title, amount, category,
                             transaction_type, transaction_date)
                            VALUES (?, ?, ?, ?, ?)
                        """, (
                            title, amount, category,
                            kind, trans_date
                        ))
                    else:
                        conn.execute("""
                            UPDATE transactions
                            SET title = ?,
                                amount = ?,
                                category = ?,
                                transaction_type = ?,
                                transaction_date = ?
                            WHERE id = ?
                        """, (
                            title, amount, category,
                            kind, trans_date, transaction_id
                        ))

                window.destroy()
                self.refresh_data()

                messagebox.showinfo(
                    "Success",
                    "Transaction saved successfully!",
                    parent=self.root
                )

            except sqlite3.Error as error:
                messagebox.showerror(
                    "Database Error",
                    str(error),
                    parent=window
                )

        self.make_button(
            window,
            "Save Transaction",
            save,
            BLUE
        ).pack(fill="x", padx=35, pady=25)

        title_entry.focus_set()

    # ================= DELETE =================

    def delete_transaction(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Select a transaction first."
            )
            return

        transaction_id = int(selected[0])

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this transaction?"
        )

        if not confirm:
            return

        try:
            with db_connect() as conn:
                conn.execute(
                    "DELETE FROM transactions WHERE id = ?",
                    (transaction_id,)
                )

            self.refresh_data()

            messagebox.showinfo(
                "Success",
                "Transaction deleted successfully!"
            )

        except sqlite3.Error as error:
            messagebox.showerror(
                "Database Error",
                str(error)
            )

    # ================= EXPORT =================

    def export_csv(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile="expense_report.csv"
        )

        if not filename:
            return

        try:
            rows = self.get_transactions()

            with open(
                filename,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as file:
                writer = csv.writer(file)

                writer.writerow([
                    "ID",
                    "Description",
                    "Amount",
                    "Category",
                    "Type",
                    "Date"
                ])

                for row in rows:
                    writer.writerow(row)

            messagebox.showinfo(
                "Export Successful",
                f"Report saved successfully:\n{filename}"
            )

        except (OSError, csv.Error) as error:
            messagebox.showerror(
                "Export Error",
                str(error)
            )


# ================= RUN =================

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTracker(root)
    root.mainloop()
