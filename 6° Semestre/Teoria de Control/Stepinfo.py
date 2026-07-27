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

# 2. Step info
info = control.step_info(sys)

print("\n=== Step Info ===")
for key, value in info.items():
    print(f"{key}: {value}")

# 3. Parámetros del sistema de 2do orden (solo si el denominador es de grado 2)
if len(den) == 3:  # Sistema de segundo orden: den = [a0, a1, a2]
    a = den[1]  # coeficiente de s
    b = den[2]  # término constante

    wn = np.sqrt(b)
    zeta = a / (2 * wn)

    print("\n=== Parámetros del sistema ===")
    print(f"Frecuencia natural (wn): {wn}")
    print(f"Factor de amortiguamiento (zeta): {zeta}")

    # 4. Tipo de amortiguamiento
    if zeta < 1:
        tipo = "Subamortiguado (underdamped)"
    elif zeta == 1:
        tipo = "Críticamente amortiguado"
    else:
        tipo = "Sobreamortiguado (overdamped)"

    print(f"Tipo de amortiguamiento: {tipo}")
else:
    print("\nNota: El sistema no es de segundo orden. Los parámetros wn y zeta no se calculan automáticamente.")

# 5. Error en estado estacionario
dc_gain = control.dcgain(sys)
ess = 1 - dc_gain

print("\n=== Error en estado estable ===")
print(f"DC Gain: {dc_gain}")
print(f"e_ss: {ess}")

# 6. Respuesta al escalón
t, y = control.step_response(sys)

# 7. Gráfica
plt.figure()
plt.plot(t, y, label='Salida')
plt.axhline(1, linestyle='--', label='Referencia')
plt.axhline(dc_gain, linestyle=':', label='Valor final')

plt.title('Step Response')
plt.xlabel('Tiempo')
plt.ylabel('Salida')
plt.grid()
plt.legend()

plt.show()
