import math
import tkinter as tk
from tkinter import ttk


class ToolTip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tipwindow = None
        widget.bind("<Enter>", self.show_tip)
        widget.bind("<Leave>", self.hide_tip)

    def show_tip(self, event=None):
        if self.tipwindow or not self.text:
            return
        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + 20
        self.tipwindow = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")
        label = tk.Label(
            tw, text=self.text, background="#ffffe0",
            relief="solid", borderwidth=1, font=("tahoma", "8", "normal")
        )
        label.pack(ipadx=1)

    def hide_tip(self, event=None):
        if self.tipwindow:
            self.tipwindow.destroy()
            self.tipwindow = None

def calculate_bore_stroke():
    try:
        # Get inputs
        bore_stroke_ratio = float(entry_bore_stroke.get())
        total_displacement = float(entry_total_displacement.get())
        num_of_cylinders = int(entry_num_cylinders.get())
        
        # Calculate bore and stroke
        cylinder_displacement = total_displacement / num_of_cylinders
        stroke = (cylinder_displacement / (math.pi * (bore_stroke_ratio ** 2) / 4)) ** (1/3) * 10
        bore = bore_stroke_ratio * stroke
        
        # Display results
        output_bore.config(state='normal')
        output_stroke.config(state='normal')
        output_bore.delete(0, tk.END)
        output_stroke.delete(0, tk.END)
        output_bore.insert(0, f"{bore:.1f}")
        output_stroke.insert(0, f"{stroke:.1f}")
        output_bore.config(state='readonly')
        output_stroke.config(state='readonly')
    except ValueError:
        # Handle invalid input
        output_bore.config(state='normal')
        output_stroke.config(state='normal')
        output_bore.delete(0, tk.END)
        output_stroke.delete(0, tk.END)
        output_bore.insert(0, "Error")
        output_stroke.insert(0, "Error")
        output_bore.config(state='readonly')
        output_stroke.config(state='readonly')

# Create the main window
root = tk.Tk()
root.title("Engine Calculator")
root.geometry("400x300")

# Input fields
frame_inputs = ttk.Frame(root, padding="10")
frame_inputs.pack(fill=tk.BOTH, expand=True)

# Bore-Stroke Ratio
ttk.Label(frame_inputs, text="Bore-Stroke Ratio:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
entry_bore_stroke = ttk.Entry(frame_inputs)
entry_bore_stroke.grid(row=0, column=1, padx=5, pady=5)
ToolTip(entry_bore_stroke, "Ratio of bore to stroke. (e.g., 1.25 for high revving racing engines, or 1 for commuters and low rpm torque applications)")

# Total Displacement
ttk.Label(frame_inputs, text="Total Displacement (cc):").grid(row=1, column=0, sticky="w", padx=5, pady=5)
entry_total_displacement = ttk.Entry(frame_inputs)
entry_total_displacement.grid(row=1, column=1, padx=5, pady=5)
ToolTip(entry_total_displacement, "Total engine displacement in cubic centimeters (cc)")

# Num of Cylinders
ttk.Label(frame_inputs, text="Num of Cylinders:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
entry_num_cylinders = ttk.Entry(frame_inputs)
entry_num_cylinders.grid(row=2, column=1, padx=5, pady=5)
ToolTip(entry_num_cylinders, "Number of cylinders in the engine. Set to 1 if Total Displacement is per cylinder.")

# Output fields
frame_outputs = ttk.Frame(root, padding="10")
frame_outputs.pack(fill=tk.BOTH, expand=True)

# Bore
ttk.Label(frame_outputs, text="Bore (mm):").grid(row=0, column=0, sticky="w", padx=5, pady=5)
output_bore = ttk.Entry(frame_outputs, state='readonly')
output_bore.grid(row=0, column=1, padx=5, pady=5)
ToolTip(output_bore, "Calculated bore diameter in millimeters with one decimal point.")

# Stroke
ttk.Label(frame_outputs, text="Stroke (mm):").grid(row=1, column=0, sticky="w", padx=5, pady=5)
output_stroke = ttk.Entry(frame_outputs, state='readonly')
output_stroke.grid(row=1, column=1, padx=5, pady=5)
ToolTip(output_stroke, "Calculated stroke length in millimeters with one decimal point.")

# Calculate button
btn_calculate = ttk.Button(root, text="Calculate", command=calculate_bore_stroke)
btn_calculate.pack(pady=10)

# Run the application
root.mainloop()
