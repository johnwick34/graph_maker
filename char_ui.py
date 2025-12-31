import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Setup standard plot style
sns.set_theme(style="whitegrid")

class ChartApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Google Forms Chart Generator")
        self.root.geometry("600x700")

        # Variables
        self.df = None
        self.file_path = ""

        # --- UI ELEMENTS ---
        
        # 1. File Selection Section
        self.frame_top = tk.Frame(root, pady=10)
        self.frame_top.pack(fill="x", padx=10)
        
        self.btn_load = tk.Button(self.frame_top, text="1. Select Excel File", command=self.load_file, bg="#dddddd")
        self.btn_load.pack(side="left", padx=5)
        
        self.lbl_file = tk.Label(self.frame_top, text="No file selected", fg="gray")
        self.lbl_file.pack(side="left", padx=5)

        # 2. Column Selection Section
        self.frame_controls = tk.Frame(root, pady=10)
        self.frame_controls.pack(fill="x", padx=10)
        
        tk.Label(self.frame_controls, text="2. Select Question Column:").pack(anchor="w")
        
        self.column_combo = ttk.Combobox(self.frame_controls, state="readonly", width=50)
        self.column_combo.pack(fill="x", pady=5)

        # 3. Chart Type Selection
        tk.Label(self.frame_controls, text="3. Select Chart Type:").pack(anchor="w", pady=(10, 0))
        self.chart_type_var = tk.StringVar(value="bar")
        
        self.radio_frame = tk.Frame(self.frame_controls)
        self.radio_frame.pack(fill="x", pady=5)
        
        tk.Radiobutton(self.radio_frame, text="Bar Chart", variable=self.chart_type_var, value="bar").pack(side="left")
        tk.Radiobutton(self.radio_frame, text="Pie Chart", variable=self.chart_type_var, value="pie").pack(side="left")

        # 4. Generate Button
        self.btn_generate = tk.Button(root, text="GENERATE CHART", command=self.generate_chart, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        self.btn_generate.pack(fill="x", padx=20, pady=10)

        # 5. Area to display the plot
        self.plot_frame = tk.Frame(root)
        self.plot_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx *.xls")])
        if file_path:
            try:
                self.df = pd.read_excel(file_path)
                self.file_path = file_path
                self.lbl_file.config(text=file_path.split("/")[-1], fg="black")
                
                # Update the dropdown with column names
                columns = self.df.columns.tolist()
                self.column_combo['values'] = columns
                if columns:
                    self.column_combo.current(0)
            except Exception as e:
                messagebox.showerror("Error", f"Could not read file: {e}")

    def generate_chart(self):
        if self.df is None:
            messagebox.showwarning("Warning", "Please select an Excel file first.")
            return

        col_name = self.column_combo.get()
        chart_type = self.chart_type_var.get()

        if not col_name:
            messagebox.showwarning("Warning", "Please select a column.")
            return

        # Clear previous plot
        for widget in self.plot_frame.winfo_children():
            widget.destroy()

        # Create Figure
        fig, ax = plt.subplots(figsize=(6, 5))
        
        try:
            data_counts = self.df[col_name].value_counts()
            
            if chart_type == 'bar':
                sns.barplot(x=data_counts.index, y=data_counts.values, ax=ax, palette="viridis")
                ax.set_title(col_name, fontsize=10)
                ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
                # Add labels
                for i in ax.containers:
                    ax.bar_label(i,)
                    
            elif chart_type == 'pie':
                ax.pie(data_counts, labels=data_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette("pastel"))
                ax.set_title(col_name)

            plt.tight_layout()

            # Embed plot in Tkinter window
            canvas = FigureCanvasTkAgg(fig, master=self.plot_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
            
        except Exception as e:
            messagebox.showerror("Error", f"Could not generate chart: {e}")

# Run the Application
if __name__ == "__main__":
    root = tk.Tk()
    app = ChartApp(root)
    root.mainloop()