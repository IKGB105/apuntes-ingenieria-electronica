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

if len(den) == 2:  # Sistema de primer orden: den = [a0, a1]
    print("\n--- SISTEMA DE PRIMER ORDEN ---")
    tau = den[1] / den[0]  # constante de tiempo
    print(f"Constante de tiempo (τ): {tau:.4f}")
    print(f"Tiempo de subida (5%-95%): {2.2 * tau:.4f} s")
    print(f"Tiempo de asentamiento (2%): {4 * tau:.4f} s")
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
        print(f"Tiempo de pico: {t_peak:.4f} s")

        # Tiempo de subida (aproximación)
        t_rise = (np.pi - np.arccos(zeta)) / wd
        print(f"Tiempo de subida: {t_rise:.4f} s")

        # Tiempo de asentamiento (criterio 2%)
        t_settle_2 = 4 / (zeta * wn)
        print(f"Tiempo de asentamiento (2%): {t_settle_2:.4f} s")

        # Tiempo de asentamiento (criterio 5%)
        t_settle_5 = 3 / (zeta * wn)
        print(f"Tiempo de asentamiento (5%): {t_settle_5:.4f} s")

    else:  # Sobreamortiguado o críticamente amortiguado
        print(f"\nPorcentaje de sobreelongación (%OS): 0%")

        if zeta == 1:
            # Críticamente amortiguado
            t_rise = 1.74 / wn  # aproximación
            t_settle_2 = 5.83 / wn
            print(f"Tiempo de subida (aproximado): {t_rise:.4f} s")
            print(f"Tiempo de asentamiento (2%): {t_settle_2:.4f} s")
        else:
            # Sobreamortiguado
            r1 = -zeta * wn - wn * np.sqrt(zeta**2 - 1)
            r2 = -zeta * wn + wn * np.sqrt(zeta**2 - 1)
            t_settle_2 = 4 / abs(r1)  # polo dominante
            print(f"Tiempo de asentamiento (2%): {t_settle_2:.4f} s")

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

# 8. Gráfica
plt.figure(figsize=(10, 6))
plt.plot(t, y, 'b-', linewidth=2, label='Salida')
plt.axhline(1, linestyle='--', color='r', label='Referencia (entrada escalón)')
plt.axhline(dc_gain, linestyle=':', color='g', label=f'Valor final (DC Gain = {dc_gain:.4f})')

# Añadir líneas de tolerancia para asentamiento (2%)
if dc_gain > 0:
    plt.axhline(dc_gain * 1.02, linestyle=':', color='orange', alpha=0.5, label='±2% banda')
    plt.axhline(dc_gain * 0.98, linestyle=':', color='orange', alpha=0.5)

plt.title('Respuesta al Escalón', fontsize=12, fontweight='bold')
plt.xlabel('Tiempo (s)')
plt.ylabel('Salida')
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig('step_response.png', dpi=150, bbox_inches='tight')
plt.show()

print("\n✓ Gráfica guardada como 'step_response.png'")
