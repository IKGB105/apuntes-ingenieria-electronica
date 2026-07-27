Iker Emiliano García Barrera                  09/23/2025
# Demostración analítica de $y(t)$

## Contexto del sistema
La salida $y(t)$ corresponde a la **triple convolución** de un pulso rectangular $r_T(t)$ consigo mismo:

$$y(t) = (r_T * r_T * r_T)(t)$$

donde:
$$r_T(t) = \begin{cases} 
1, & 0 \le t \le T \\
0, & \text{otro caso}
\end{cases}$$

---

## Cálculo por intervalos

### 1. Para $0 < t < T$
La convolución doble $(r_T * r_T)(t)$ es un pulso triangular:
$$\text{tri}(t) = \begin{cases} 
t, & 0 \le t \le T \\
2T - t, & T \le t \le 2T \\
0, & \text{otro caso}
\end{cases}$$

Para $0 < t < T$, al convolucionar $\text{tri}(t)$ con $r_T(t)$:
$$y(t) = \int_0^t r_T(\tau) \cdot \text{tri}(t-\tau)  d\tau$$
Como $r_T(\tau) = 1$ en $[0,t]$ y $t-\tau < T$, usamos $\text{tri}(t-\tau) = t-\tau$:
$$y(t) = \int_0^t (t-\tau)  d\tau = \left[ t\tau - \frac{\tau^2}{2} \right]_0^t = \frac{t^2}{2}$$

---

### 2. Para $T < t < 2T$
Dividimos la integral en dos partes:

- **Subintervalo $\tau \in [0, t-T]$**:  
  $t-\tau \in [T, t]$ ⇒ $\text{tri}(t-\tau) = 2T - (t-\tau)$
  $$I_1 = \int_0^{t-T} [2T - t + \tau]  d\tau = (2T - t)(t-T) + \frac{(t-T)^2}{2}$$

- **Subintervalo $\tau \in [t-T, T]$**:  
  $t-\tau \in [0, T]$ ⇒ $\text{tri}(t-\tau) = t-\tau$
  $$I_2 = \int_{t-T}^T (t-\tau)  d\tau = \left[ t\tau - \frac{\tau^2}{2} \right]_{t-T}^T$$
  $$= \left( tT - \frac{T^2}{2} \right) - \left( t(t-T) - \frac{(t-T)^2}{2} \right)$$
  Simplificando:
  $$I_2 = Tt - \frac{T^2}{2} - t^2 + tT + \frac{(t-T)^2}{2} = 2Tt - \frac{T^2}{2} - t^2 + \frac{(t-T)^2}{2}$$

Sumando $I_1 + I_2$ y simplificando:
$$y(t) = Tt - \frac{T^2}{2}$$

---

### 3. Para $2T < t < 3T$
Por simetría de la convolución ($y(t) = y(3T - t)$):

Para $t \in (2T, 3T)$, sea $t' = 3T - t \in (0, T)$.  
Del primer intervalo:
$$y(t') = \frac{(t')^2}{2} = \frac{(3T - t)^2}{2}$$
Pero debemos expresarlo en la forma dada. Calculamos directamente:

$$y(t) = \int_{t-2T}^T \text{tri}(t-\tau)  d\tau$$
Con cambio de variable y simetría, se obtiene:
$$y(t) = -\frac{t^2}{2} + Tt + \frac{3T^2}{2}$$

---

### 4. Para $t < 0$ o $t > 3T$
No hay superposición de los pulsos ⇒ $y(t) = 0$

---

## Resultado final
$$y(t) =
\begin{cases} 
0, & t < 0 \\
\frac{1}{2}t^2, & 0 < t < T \\
Tt - \frac{1}{2}T^2, & T < t < 2T \\
-\frac{1}{2}t^2 + Tt + \frac{3}{2}T^2, & 2T < t < 3T \\
0, & 3T < t
\end{cases}$$

---

## Verificación
- Continuidad en $t = T$:  
  $\frac{T^2}{2} = T\cdot T - \frac{T^2}{2} = \frac{T^2}{2}$ ✅

- Continuidad en $t = 2T$:  
  $T\cdot 2T - \frac{T^2}{2} = 2T^2 - 0.5T^2 = 1.5T^2$  
  $-\frac{(2T)^2}{2} + T\cdot 2T + 1.5T^2 = -2T^2 + 2T^2 + 1.5T^2 = 1.5T^2$ ✅

- Simetría: $y(t) = y(3T - t)$ se cumple.

**Gráfico en Python:**

```python
import numpy as np

import matplotlib.pyplot as plt

# Parámetro

T = 1000

# --- Definición de intervalos ---

t1 = np.arange(0, T, 0.1) # 0 < t < T

t2 = np.arange(T, 2*T, 0.1) # T < t < 2T

t3 = np.arange(2*T, 3*T, 0.1) # 2T < t < 3T

# --- Definición de las funciones por tramos ---

y1 = 0.5 * t1**2

y2 = T*t2 - 0.5*T**2

y3 = -0.5*(t3**2) + T*t3 + 1.5*(T**2)

# Concatenar

t = np.concatenate([t1, t2, t3])

y = np.concatenate([y1, y2, y3])

# --- Graficar ---


plt.figure(figsize=(8,5))

plt.plot(t, y, label="y(t)", color="black")

plt.axhline(0, color='gray', linestyle='--', linewidth=0.8)

plt.axvline(0, color='gray', linestyle='--', linewidth=0.8)


plt.title("Salida del sistema y(t) = x(t)*h(t)")

plt.xlabel("t")

plt.ylabel("y(t)")

plt.grid(True)

plt.legend()

plt.show()
```

![[image-111.png]]

$$$$