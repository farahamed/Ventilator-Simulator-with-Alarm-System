import tkinter as tk
from tkinter import ttk
import math



class VentilatorState:
    def __init__(self):
        self.tidal_volume = 450     
        self.resp_rate = 14         
        self.fio2 = 40              
        self.peep = 5               
        self.ie_ratio = "1:2"
        self.mode = "VC"



class VentilatorUI:
    def __init__(self, root, state):
        self.root = root
        self.state = state
        self.phase = 0

        root.title("Ventilator Simulator")
        root.geometry("740x600")
        root.configure(bg="#F5F9FF")

        
        tk.Label(
            root,
            text="Ventilator Simulator",
            font=("Helvetica", 24, "bold"),
            bg="#E0ECFF",
            fg="#0D1B2A",
            pady=10
        ).pack(fill="x")

        self.create_parameter_panel()
        self.create_graph()
        self.create_alarm_label()
        self.animate_wave()

   
    def create_parameter_panel(self):
        frame = tk.Frame(self.root, bg="#E0ECFF", bd=2, relief="groove")
        frame.pack(pady=15, padx=20, fill="x")

        style = {"bg": "#E0ECFF", "fg": "#0D1B2A", "font": ("Arial", 12, "bold")}

        tk.Label(frame, text="Tidal Volume (mL)", **style).grid(row=0, column=0, sticky="w")
        self.tv = tk.Entry(frame, width=8); self.tv.insert(0, self.state.tidal_volume); self.tv.grid(row=0, column=1)

        tk.Label(frame, text="Resp Rate (bpm)", **style).grid(row=1, column=0, sticky="w")
        self.rr = tk.Entry(frame, width=8); self.rr.insert(0, self.state.resp_rate); self.rr.grid(row=1, column=1)

        tk.Label(frame, text="FiO2 (%)", **style).grid(row=2, column=0, sticky="w")
        self.fio2 = tk.Entry(frame, width=8); self.fio2.insert(0, self.state.fio2); self.fio2.grid(row=2, column=1)

        tk.Label(frame, text="PEEP (cmH2O)", **style).grid(row=3, column=0, sticky="w")
        self.peep = tk.Entry(frame, width=8); self.peep.insert(0, self.state.peep); self.peep.grid(row=3, column=1)

        tk.Label(frame, text="Mode", **style).grid(row=4, column=0, sticky="w")
        self.mode = ttk.Combobox(frame, values=["VC", "PC", "CPAP"], width=10)
        self.mode.set(self.state.mode)
        self.mode.grid(row=4, column=1)

        tk.Button(
            frame, text="Apply Settings",
            bg="#4A90E2", fg="white",
            font=("Arial", 12, "bold"),
            command=self.apply_settings
        ).grid(row=5, column=0, columnspan=2, pady=10)

   
    def create_graph(self):
        self.canvas = tk.Canvas(self.root, width=650, height=230,
                                bg="white", relief="sunken", bd=3)
        self.canvas.pack(pady=10)

   
    def create_alarm_label(self):
        self.alarm_label = tk.Label(
            self.root,
            text="✔ System Ready – Parameters Valid",
            font=("Arial", 14, "bold"),
            fg="white",
            bg="#00B050",
            pady=6
        )
        self.alarm_label.pack(fill="x", padx=20)

    def animate_wave(self):
        self.canvas.delete("all")
        width = 650
        speed = self.state.resp_rate / 60

        points = []
        for x in range(width):
            y = 110 + math.sin((x / 50) + self.phase) * 80
            points.append((x, y))

        for i in range(len(points) - 1):
            x1, y1 = points[i]
            x2, y2 = points[i + 1]
            color = "#00B050" if y2 < y1 else "#D9534F"
            self.canvas.create_line(x1, y1, x2, y2, fill=color, width=3)

        self.phase += speed
        self.root.after(50, self.animate_wave)

    
    def check_alarms(self):
        alarms = []

        if not (200 <= self.state.tidal_volume <= 800):
            alarms.append("VT outside ISO limits (200–800 mL)")

        if not (5 <= self.state.resp_rate <= 40):
            alarms.append("RR outside ISO limits (5–40 bpm)")

        if not (21 <= self.state.fio2 <= 100):
            alarms.append("FiO2 outside ISO limits (21–100%)")

        if not (0 <= self.state.peep <= 20):
            alarms.append("PEEP outside ISO limits (0–20 cmH2O)")

        if alarms:
            text = "⚠ HIGH PRIORITY ALARM: " + " | ".join(alarms)
            self.alarm_label.config(text=text, bg="#D9534F")
            print(text)
        else:
            self.alarm_label.config(
                text="✔ All parameters within ISO 80601-2-12 limits",
                bg="#00B050"
            )

   
    def apply_settings(self):
        self.state.tidal_volume = int(self.tv.get())
        self.state.resp_rate = int(self.rr.get())
        self.state.fio2 = int(self.fio2.get())
        self.state.peep = int(self.peep.get())
        self.state.mode = self.mode.get()

        print("\n Updated Settings:", vars(self.state))
        self.check_alarms()



root = tk.Tk()
state = VentilatorState()
VentilatorUI(root, state)
root.mainloop()

