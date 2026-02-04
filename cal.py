
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import math

# Arithmetic functions from previous calculator
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero!"
    return a / b

class _3DCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("3D Model Calculator")
        self.root.geometry("800x700")
        
        # Variables for calculator
        self.num1 = tk.DoubleVar()
        self.num2 = tk.DoubleVar()
        self.result_var = tk.StringVar(value="0")
        
        self.setup_ui()
    
    def setup_ui(self):
        # Calculator input frame
        calc_frame = ttk.LabelFrame(self.root, text="Calculator Operations", padding=10)
        calc_frame.pack(fill="x", padx=10, pady=10)
        
        ttk.Label(calc_frame, text="Num1:").grid(row=0, column=0, sticky="w")
        ttk.Entry(calc_frame, textvariable=self.num1).grid(row=0, column=1, padx=5)
        
        ttk.Label(calc_frame, text="Num2:").grid(row=0, column=2, sticky="w")
        ttk.Entry(calc_frame, textvariable=self.num2).grid(row=0, column=3, padx=5)
        
        btn_frame = ttk.Frame(calc_frame)
        btn_frame.grid(row=1, column=0, columnspan=4, pady=10)
        
        ttk.Button(btn_frame, text="Add", command=self.do_add).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Subtract", command=self.do_subtract).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Multiply", command=self.do_multiply).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Divide", command=self.do_divide).pack(side="left", padx=5)
        
        ttk.Label(calc_frame, text="Result:").grid(row=2, column=0, sticky="w")
        ttk.Label(calc_frame, textvariable=self.result_var, font=("Arial", 12, "bold")).grid(row=2, column=1, columnspan=3, sticky="w")
        
        # 3D Visualization frame
        viz_frame = ttk.LabelFrame(self.root, text="3D Calculator Model & Visualization", padding=10)
        viz_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Matplotlib 3D plot
        self.fig = plt.Figure(figsize=(8, 5))
        self.ax = self.fig.add_subplot(111, projection='3d')
        self.draw_calculator_model()
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=viz_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
        
        # Update button for visualization
        ttk.Button(viz_frame, text="Update 3D Result Graph", command=self.update_visualization).pack(pady=5)
    
    def draw_calculator_model(self):
        """Draw a 3D calculator model (rectangular body with buttons)"""
        self.ax.clear()
        
        # Calculator body (main rectangular prism)
        body_verts = np.array([[-1.2, -0.8, 0], [1.2, -0.8, 0], [1.2, 0.8, 0], [-1.2, 0.8, 0],
                               [-1.2, -0.8, 0.3], [1.2, -0.8, 0.3], [1.2, 0.8, 0.3], [-1.2, 0.8, 0.3]])
        body_faces = [(0,1,2,3), (4,5,6,7), (0,1,5,4), (2,3,7,6), (0,3,7,4), (1,2,6,5)]
        
        # Color calculator body
        self.ax.scatter(body_verts[:,0], body_verts[:,1], body_verts[:,2], c='silver', s=500)
        
        # Buttons (cylinders approximated as bars)
        button_centers = [[0, 0.4, 0.15], [-0.5, 0.4, 0.15], [0.5, 0.4, 0.15], [0, -0.4, 0.15]]
        button_labels = ['+', '-', '×', '÷']
        colors = ['green', 'red', 'blue', 'orange']
        
        for i, (center, label, color) in enumerate(zip(button_centers, button_labels, colors)):
            # Button top
            self.ax.scatter([center[0]], [center[1]], [center[2]+0.05], c=color, s=300, marker='o')
            # Button sides
            self.ax.bar3d(center[0]-0.1, center[1]-0.1, center[2], 0.2, 0.2, 0.05, color=color, alpha=0.7)
        
        # Display screen
        screen_verts = np.array([[ -0.8, 0.5, 0.25], [0.8, 0.5, 0.25], [0.8, 0.7, 0.25], [-0.8, 0.7, 0.25],
                                 [-0.8, 0.5, 0.28], [0.8, 0.5, 0.28], [0.8, 0.7, 0.28], [-0.8, 0.7, 0.28]])
        self.ax.scatter(screen_verts[:,0], screen_verts[:,1], screen_verts[:,2], c='black', s=200)
        
        self.ax.set_xlim([-1.5, 1.5])
        self.ax.set_ylim([-1, 1])
        self.ax.set_zlim([0, 0.5])
        self.ax.set_xlabel('X')
        self.ax.set_ylabel('Y')
        self.ax.set_zlabel('Z')
        self.ax.set_title('3D Calculator Model')
    
    def do_add(self):
        try:
            result = add(self.num1.get(), self.num2.get())
            self.result_var.set(str(result))
        except:
            self.result_var.set("Error")
    
    def do_subtract(self):
        try:
            result = subtract(self.num1.get(), self.num2.get())
            self.result_var.set(str(result))
        except:
            self.result_var.set("Error")
    
    def do_multiply(self):
        try:
            result = multiply(self.num1.get(), self.num2.get())
            self.result_var.set(str(result))
        except:
            self.result_var.set("Error")
    
    def do_divide(self):
        try:
            result = divide(self.num1.get(), self.num2.get())
            self.result_var.set(str(result))
        except:
            self.result_var.set("Error")
    
    def update_visualization(self):
        """Update 3D plot with result visualization"""
        try:
            result = float(self.result_var.get())
            self.ax.clear()
            self.draw_calculator_model()
            
            # Visualize result as 3D bar height from calculator top
            self.ax.bar3d(0, 0, 0.3, 0.5, 0.5, abs(result)/10 + 0.1, color='gold' if result >= 0 else 'purple', alpha=0.8)
            
            self.ax.text(0, 0, 0.35 + abs(result)/20, f'Result: {result:.2f}', ha='center', color='white', fontsize=12)
            
            self.canvas.draw()
        except:
            pass

if __name__ == "__main__":
    root = tk.Tk()
    app = _3DCalculator(root)
    root.mainloop()