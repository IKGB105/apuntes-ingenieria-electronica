$$I_D = \dfrac{\mu }{#}$$

## 1. Definición de la señal

Se define:
$$
x[n] = e^{j\frac{2\pi}{25}n - j\theta - r}, \quad n = 0,1,...,50
$$

donde:  $$ r = \frac{n}{20} $$  $$ \theta = \frac{40\pi}{180} = \frac{2\pi}{9} $$  

---

## 2. Expresión como multiplicación de exponenciales

$$
x[n] = e^{j\frac{2\pi}{25}n} \cdot e^{-j\theta} \cdot e^{-r}
$$
$$ e^{j\frac{2\pi}{25}n} $$: oscilación compleja periódica.  $$ e^{-j\theta} $$: desplazamiento de fase constante.  $$ e^{-r} $$: atenuación exponencial según $$n$$

---

## 3. Forma rectangular (fórmula de Euler)

Recordando:

$$
e^{j\alpha} = \cos(\alpha) + j\sin(\alpha)
$$

$$
x[n] = e^{-r}\big[\cos(\tfrac{2\pi}{25}n - \theta) + j\sin(\tfrac{2\pi}{25}n - \theta)\big]
$$

Por lo tanto:  

$$
\text{Re}(x[n]) = e^{-r}\cos\left(\frac{2\pi}{25}n - \theta\right)
$$

$$
\text{Im}(x[n]) = e^{-r}\sin\left(\frac{2\pi}{25}n - \theta\right)
$$

---

## 4. Efecto de los parámetros

- **Si $$r=0$$**: la señal es de amplitud constante (sin decaimiento).  
- **Si $$\theta=0$$**: la señal inicia en fase cero (sin desfase).  

---

## 5. Periodo fundamental

- El término oscilatorio $$e^{j\frac{2\pi}{25}n}$$ tiene **periodo 25 muestras**.  
- Pero si $$r \neq 0$$, la señal **no es periódica** debido al decaimiento exponencial.  

---
# 6 Graficar Señales Discretas y Determinar Periodos

## 1. Señal $$x_1[n]$$

$$x_1[n] = 3 \sin\left(\frac{\pi}{7} n\right) + j 4 \cos\left(\frac{\pi}{7} n\right) $$

### Periodo

Para señales discretas sinusoidales $$\sin(\omega n)$$ o $$\cos(\omega n)$$:

$$
\omega N = 2 \pi k, \quad k \in \mathbb{Z}
$$

Aquí:

$$
\omega = \frac{\pi}{7} \quad \Rightarrow \quad \frac{\pi}{7} N = 2 \pi k \quad \Rightarrow \quad N = 14 k
$$

Periodo fundamental:

$$
N_1 = 14
$$

---

## 2. Señal $$x_2[n]$$
$$
x_2[n] = \sin\left(\frac{\pi}{17} n\right)
$$

$$
\frac{\pi}{17} N = 2 \pi k \quad \Rightarrow \quad N = 34 k$$

Periodo fundamental:

$$
N_2 = 34
$$

---

## 3. Señal $$x_3[n]$$
$$
x_3[n] = 1^n \cdot \cos\left(\frac{\pi}{11} n + \frac{\pi}{4}\right) = \cos\left(\frac{\pi}{11} n + \frac{\pi}{4}\right)
$$
$$
\frac{\pi}{11} N = 2 \pi k \quad \Rightarrow \quad N = 22 k
$$

Periodo fundamental:

$$
N_3 = 22
$$

---
# Graficas

![[image-108.png]]

![[image-109.png]]


##  Código Python  1 equivalente

``` python
import numpy as np
import matplotlib.pyplot as plt

n = np.arange(0, 51)
r = n / 20
theta = 40 * np.pi / 180  # 40 grados en radianes

xn = np.exp(1j*2*np.pi*n/25 - 1j*theta - r)

plt.figure(figsize=(10,6))

plt.subplot(2,1,1)
plt.stem(n, xn.real, use_line_collection=True)
plt.title('PARTE REAL')
plt.xlabel('Indice (n)')
plt.ylabel('Re{x[n]}')

plt.subplot(2,1,2)
plt.stem(n, xn.imag, use_line_collection=True)
plt.title('PARTE IMAGINARIA')
plt.xlabel('Indice (n)')
plt.ylabel('Im{x[n]}')

plt.tight_layout()
plt.show()
```
## Código Python 2 para graficarlas

```python
import numpy as np
import matplotlib.pyplot as plt

n = np.arange(0, 100)  

x1 = 3 * np.sin(np.pi/7 * n) + 1j * 4 * np.cos(np.pi/7 * n)
x2 = np.sin(np.pi/17 * n)
x3 = 1**n * np.cos(np.pi/11 * n + np.pi/4)

plt.figure(figsize=(12,8))

# x1 - parte real e imaginaria
plt.subplot(3,2,1)
plt.stem(n, x1.real, use_line_collection=True)
plt.title('x1[n] - Parte real')
plt.subplot(3,2,2)
plt.stem(n, x1.imag, use_line_collection=True)
plt.title('x1[n] - Parte imaginaria')

# x2
plt.subplot(3,2,3)
plt.stem(n, x2, use_line_collection=True)
plt.title('x2[n]')

# x3
plt.subplot(3,2,4)
plt.stem(n, x3, use_line_collection=True)
plt.title('x3[n]')

plt.tight_layout()
plt.show()
```
