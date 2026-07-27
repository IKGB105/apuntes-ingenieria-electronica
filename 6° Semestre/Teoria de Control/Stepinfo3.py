import control
import matplotlib.pyplot as plt
import numpy as np

# Solicitar valores del numerador
print("=== Ingreso de la función de transferencia ===")
print("Formato: G(s) = (num[0] s^n + num[1] s^(n-1) + ... + num[n]) / (den[0] s^m + den[1] s^(m-1) + ... + den[m])")

# Pedir numerador
num_input = input("Ingrese los coeficientes del numerador separados por comas (ejemplo: 10): ")
num = [float(x.strip()) for x in num_input.split(',')]

# Pedir denominador
den_input = input("Ingrese los coeficientes del denominador separados por comas (ejemplo: 1, 15, 56): ")
den = [float(x.strip()) for x in den_input.split(',')]

# 1. Define Transfer Function
sys = control.TransferFunction(num, den)
print(f"\nFunción de transferencia: {sys}")

# 2. Step info - obtiene automáticamente muchas métricas
info = control.step_info(sys)
print("\n=== Step Info (Respuesta al escalón) ===")
for key, value in info.items():
    print(f"{key}: {value}")

# 3. Parámetros del sistema
print("\n=== Parámetros del sistema ===")
print(f"Orden del sistema: {len(den) - 1}")

# Función para formatear tiempos con unidad correcta
def format_time(t_seconds):
    """Convierte tiempo a la unidad más legible"""
    if t_seconds < 0.001:
        return f"{t_seconds * 1e6:.4f} μs"
    elif t_seconds < 1:
        return f"{t_seconds * 1e3:.4f} ms"
    elif t_seconds < 60:
        return f"{t_seconds:.4f} s"
    else:
        return f"{t_seconds / 60:.4f} min"

if len(den) == 2:  # Sistema de primer orden: den = [a0, a1]
    print("\n--- SISTEMA DE PRIMER ORDEN ---")
    tau = den[1] / den[0]  # constante de tiempo
    print(f"Constante de tiempo (τ): {format_time(tau)}")
    print(f"Tiempo de subida (5%-95%): {format_time(2.2 * tau)}")
    print(f"Tiempo de asentamiento (2%): {format_time(4 * tau)}")
    print(f"No tiene sobreelongación (%OS = 0%)")

elif len(den) == 3:  # Sistema de segundo orden: den = [a0, a1, a2]
    print("\n--- SISTEMA DE SEGUNDO ORDEN ---")
    # Normalizar: den = [1, 2*zeta*wn, wn^2]
    a0, a1, a2 = den[0], den[1], den[2]
    wn = np.sqrt(a2 / a0)  # frecuencia natural
    zeta = a1 / (2 * np.sqrt(a0 * a2))  # factor de amortiguamiento

    print(f"Frecuencia natural (ωn): {wn:.4f} rad/s")
    print(f"Factor de amortiguamiento (ζ): {zeta:.4f}")

    # 4. Tipo de amortiguamiento
    if zeta < 1:
        tipo = "Subamortiguado (underdamped)"
    elif zeta == 1:
        tipo = "Críticamente amortiguado (critically damped)"
    else:
        tipo = "Sobreamortiguado (overdamped)"
    print(f"Tipo de amortiguamiento: {tipo}")

    # 5. Cálculos específicos para 2do orden
    if zeta < 1:  # Subamortiguado
        # Porcentaje de sobreelongación
        overshoot = 100 * np.exp((-zeta * np.pi) / np.sqrt(1 - zeta**2))
        print(f"\nPorcentaje de sobreelongación (%OS): {overshoot:.2f}%")

        # Tiempo de pico
        wd = wn * np.sqrt(1 - zeta**2)  # frecuencia amortiguada
        t_peak = np.pi / wd
        print(f"Tiempo de pico: {format_time(t_peak)}")

        # Tiempo de subida (aproximación)
        t_rise = (np.pi - np.arccos(zeta)) / wd
        print(f"Tiempo de subida: {format_time(t_rise)}")

        # Tiempo de asentamiento (criterio 2%)
        t_settle_2 = 4 / (zeta * wn)
        print(f"Tiempo de asentamiento (2%): {format_time(t_settle_2)}")

        # Tiempo de asentamiento (criterio 5%)
        t_settle_5 = 3 / (zeta * wn)
        print(f"Tiempo de asentamiento (5%): {format_time(t_settle_5)}")

    else:  # Sobreamortiguado o críticamente amortiguado
        print(f"\nPorcentaje de sobreelongación (%OS): 0%")

        if zeta == 1:
            # Críticamente amortiguado
            t_rise = 1.74 / wn  # aproximación
            t_settle_2 = 5.83 / wn
            print(f"Tiempo de subida (aproximado): {format_time(t_rise)}")
            print(f"Tiempo de asentamiento (2%): {format_time(t_settle_2)}")
        else:
            # Sobreamortiguado
            r1 = -zeta * wn - wn * np.sqrt(zeta**2 - 1)
            r2 = -zeta * wn + wn * np.sqrt(zeta**2 - 1)
            t_settle_2 = 4 / abs(r1)  # polo dominante
            print(f"Tiempo de asentamiento (2%): {format_time(t_settle_2)}")

else:
    print(f"\n--- SISTEMA DE ORDEN SUPERIOR (Orden {len(den)-1}) ---")
    print("Se usan los valores de control.step_info()")

# 6. Error en estado estacionario
dc_gain = control.dcgain(sys)
print(f"\n=== Error en estado estable ===")
print(f"DC Gain (ganancia DC): {dc_gain:.4f}")
print(f"Error de estado estacionario (e_ss): {1 - dc_gain:.4f}")

# 7. Respuesta al escalón
t, y = control.step_response(sys)

# ⏱️ FUNCIÓN PARA AJUSTAR ESCALA DE TIEMPO
def get_time_scale(t_max):
    """Retorna (escala, unidad) apropiada para el tiempo"""
    if t_max < 0.001:  # < 1 ms
        return 1e6, "μs"
    elif t_max < 1:  # < 1 s
        return 1e3, "ms"
    elif t_max < 60:  # < 1 min
        return 1, "s"
    else:  # >= 1 min
        return 1/60, "min"

scale, unit = get_time_scale(t[-1])
t_scaled = t * scale

print(f"\n⏱️ Escala de tiempo automática: {unit}")

# 8. Gráfica con zoom automático
fig, ax = plt.subplots(figsize=(12, 6))

# Plot principal
ax.plot(t_scaled, y, 'b-', linewidth=2.5, label='Salida')
ax.axhline(1, linestyle='--', color='r', linewidth=1.5, label='Referencia (entrada escalón)')
ax.axhline(dc_gain, linestyle=':', color='g', linewidth=2, label=f'Valor final (DC Gain = {dc_gain:.4f})')

# Añadir líneas de tolerancia para asentamiento (2%)
if dc_gain > 0:
    ax.axhline(dc_gain * 1.02, linestyle=':', color='orange', alpha=0.5, linewidth=1.2, label='±2% banda')
    ax.axhline(dc_gain * 0.98, linestyle=':', color='orange', alpha=0.5, linewidth=1.2)

# Configurar límites del eje Y con zoom automático
if dc_gain < 1:
    # Zoom: margen del 20% alrededor del valor final
    margen = max(dc_gain * 0.3, 0.15)
    y_min = max(0, dc_gain - margen)
    y_max = min(dc_gain + margen, 1.5 if dc_gain < 1 else 2)
    ax.set_ylim([y_min, y_max])
    print(f"📊 Zoom Y aplicado (dc_gain = {dc_gain:.4f} < 1): Y ∈ [{y_min:.4f}, {y_max:.4f}]")
else:
    # Si llega a 1 o más, mostrar rango completo
    y_max = max(np.max(y), 1) * 1.1
    ax.set_ylim([0, y_max])

ax.set_title('Respuesta al Escalón', fontsize=14, fontweight='bold')
ax.set_xlabel(f'Tiempo ({unit})', fontsize=11)
ax.set_ylabel('Salida', fontsize=11)
ax.grid(True, alpha=0.3, linestyle='--')
ax.legend(loc='best', fontsize=10)

plt.tight_layout()
plt.savefig('step_response.png', dpi=150, bbox_inches='tight')
plt.show()

print("✓ Gráfica guardada como 'step_response.png'")
