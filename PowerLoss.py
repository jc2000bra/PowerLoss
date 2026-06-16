import tkinter as tk
from tkinter import ttk

def calcular():
    try:
        potencia = float(entry_potencia.get())
        swr = float(entry_swr.get())

        # Reflection Coefficient = (SWR - 1) / (SWR + 1)
        coef_reflexao = (swr - 1) / (swr + 1)
        potencia_refletida = potencia * (coef_reflexao ** 2)

        # Radiated power
        potencia_irradiada = potencia - potencia_refletida

        # Percentage of loss
        percentual_perda = (potencia_refletida / potencia) * 100

        # Update results on screen
        result_potencia.config(text=f"{potencia_irradiada:.2f} W")
        result_perda.config(text=f"{potencia_refletida:.2f} W")
        result_percentual.config(text=f"{percentual_perda:.2f} %")

    except ValueError:
        result_potencia.config(text="Error")
        result_perda.config(text="Error")
        result_percentual.config(text="Error")

# Main window
root = tk.Tk()
root.geometry("390x200")
root.resizable(False, False)
root.title("SWR Power Loss Calculator")

# Layout
frame = ttk.Frame(root, padding="10")
frame.grid(row=0, column=0)

# Power input
ttk.Label(frame, text="Transmitter power (W): ").grid(row=0, column=0, sticky="w")
entry_potencia = ttk.Entry(frame)
entry_potencia.grid(row=0, column=1)

# SWR input
ttk.Label(frame, text="SWR Value: ").grid(row=1, column=0, sticky="w")
entry_swr = ttk.Entry(frame)
entry_swr.grid(row=1, column=1)

# Calc button
btn_calcular = ttk.Button(frame, text="Calculate", command=calcular)
btn_calcular.grid(row=2, column=0, columnspan=2, pady=10)

# Results
ttk.Label(frame, text="Radiated power (W):").grid(row=3, column=0, sticky="w")
result_potencia = ttk.Label(frame, text="0 W")
result_potencia.grid(row=3, column=1)

ttk.Label(frame, text="Power loss (W):").grid(row=4, column=0, sticky="w")
result_perda = ttk.Label(frame, text="0 W")
result_perda.grid(row=4, column=1)

ttk.Label(frame, text="Power loss (%):").grid(row=5, column=0, sticky="w")
result_percentual = ttk.Label(frame, text="0 %")
result_percentual.grid(row=5, column=1)

# Run it
root.mainloop()
