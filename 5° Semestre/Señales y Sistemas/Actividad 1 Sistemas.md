Iker Emiliano García Barrera 		         18/09/2025

Definir con sus palabras:

a) El concepto de sistema y su relación con las señales.
- Un sistema es cualquier proceso o caja negra que transforma una señal de entrada a una señal de salida.  La señal es la información que entra al sistema.


b) La diferencia entre sistema continuo y sistema discreto.
- Trabaja con señales definidas para tiempos reales
    
- Trabaja con secuencias indexadas por enteros
  

c) Un par de sistemas en serie ______________ sus funciones de transferencia
- Se multiplican
  

d) Un par de sistemas en paralelo _____________ sus funciones de transferencia
- Se suman


e) El concepto de invariancia en el tiempo
- Si las mismas entradas generan las mismas salidas
    

f) El concepto de Linealidad
- Si satisface superposición (aditividad) y homogeneidad
    

g) El concepto de causalidad
- Un sistema es causal si la salida en tiempo depende solamente de valores de la entrada en tiempos (presentes y pasados), nunca del futuro.
  

h) El concepto de Estabilidad
- Que la salida sea completamente integrable

## ¿Son lineales los siguientes sistemas?

Revisamos la propiedad de linealidad (superposición y homogeneidad).

**a)**
$$
y(t) = \sin(\omega x(t))
$$

No es lineal. La función seno aplicada a la señal es una operación no lineal:  

$$
\sin(\omega(x_1+x_2)) \neq \sin(\omega x_1)+\sin(\omega x_2) \quad \text{en general}.
$$

Falla la propiedad de superposición.

---

**b)**
$$
y(t) = t^2 x(t)
$$

Sí es lineal. El operador es multiplicación por una función conocida de $t$, lo cual satisface:  

$$
\mathcal{S}\{a x_1 + b x_2\} = t^2 (a x_1 + b x_2) = a t^2 x_1 + b t^2 x_2.
$$

> Observación: aunque es lineal, no es invariante en el tiempo (porque el factor $t^2$ cambia con $t$).

---

**c)**
$$
y(t) = 3x(t) + 7x^2(t)
$$

No es lineal debido al término $7x^2(t)$. El cuadrado rompe la homogeneidad y la aditividad.

---

**d)**
$$
y(t) = m x(t) + b, \quad m,b \in \mathbb{R}
$$

- Si $b=0$: el sistema es **lineal** (simple escala por $m$).  
- Si $b \neq 0$: el sistema **no es lineal** (es un sistema afín).  

En este caso, la salida para la entrada nula no es cero:  

$$
\mathcal{S}\{0\} = b \neq 0
$$

lo que rompe la homogeneidad.

---

**e)**
$$
y(t) = x(t)e^{-2t}
$$

Sí es lineal. Es multiplicación por una función conocida de $t$, y cumple superposición y homogeneidad:

$$
\mathcal{S}\{a x_1 + b x_2\} = e^{-2t}(a x_1 + b x_2) = a e^{-2t} x_1 + b e^{-2t} x_2.
$$

> Observación: como en (b), es lineal pero no es invariante en el tiempo.


$\beta$
