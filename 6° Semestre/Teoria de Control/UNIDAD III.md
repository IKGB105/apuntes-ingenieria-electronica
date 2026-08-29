# Análisis de Respuesta Transitoria

#study-guide #control-systems #matemáticas

---

## 📚 Tabla de Contenidos

1. [[#1-Introducción]]
2. [[#2-Señales-de-Prueba]]
3. [[#3-Sistemas-de-Primer-Orden]]
4. [[#4-Sistemas-de-Segundo-Orden]]
5. [[#5-Especificaciones-de-la-Respuesta-Transitoria]]
6. [[#6-Identificación-de-Sistemas-en-Octave]]
7. [[#7-Estabilidad]]
8. [[#8-Criterio-de-Estabilidad-de-Routh-Hurwitz]]
9. [[#9-Error-en-Estado-Estable]]
10. [[#10-Simulación-en-MATLABOctave]]

---

## 1. Introducción

### 🎯 Idea Central

El primer paso para analizar un sistema es obtener su **modelo matemático**. Con el modelo puede obtenerse la función de transferencia y los diagramas de bloques.

La meta es encontrar el comportamiento que tendrá el sistema ante alguna entrada. El problema es que, en la práctica, las entradas suelen ser desconocidas, aleatorias, y muchas veces no se pueden representar analíticamente.

> Por eso se proponen **entradas de prueba** (escalón, rampa, parábola, impulso, etc.) que emulan lo que el sistema recibirá en la realidad y dan una base de comparación común entre distintos sistemas.

### ⏱️ Respuesta Transitoria vs Estado Estacionario

La respuesta $c(t)$ de un sistema se descompone en dos partes:

$$c(t) = c_{tr}(t) + c_{ss}(t)$$

| Componente | Significado |
|---|---|
| **$c_{tr}(t)$** — Respuesta transitoria | Va del estado inicial al estado final |
| **$c_{ss}(t)$** — Respuesta en estado estacionario | Comportamiento de la salida cuando $t \to \infty$ |

**Ejemplo:** al cargar un capacitor, el estado inicial es descargado, el estado final es cargado; la curva de carga es la respuesta transitoria y el voltaje máximo de carga es la respuesta en estado estacionario.

### ⚖️ Análisis de Estabilidad

La **estabilidad** significa que el sistema se mantiene en cierto equilibrio. Un sistema inestable presenta una respuesta que tiende a divergir. En sistemas reales, ese comportamiento divergente lleva a condiciones límite (por ejemplo, la saturación en un amplificador operacional, marcada por su voltaje de alimentación).

---

## 2. Señales de Prueba

Las señales de prueba más usadas son: **escalón, rampa, parábola, impulso, sinusoidal**, etc. Deben ser fáciles de modelar matemáticamente y representar situaciones reales a las que se enfrentará el sistema.

| Situación esperada | Señal de prueba recomendada |
|---|---|
| Cambios graduales en la entrada | **Rampa** |
| Cambio abrupto entre dos valores estables | **Escalón** |
| Entradas de choque | **Impulso** |

---

## 3. Sistemas de Primer Orden

### 📐 Ejemplo Genérico

$$\frac{C(s)}{R(s)} = \frac{1/Ts}{1 + (1/Ts)(1)} = \frac{1}{Ts+1}$$

Corresponde a un circuito RC, un sistema mecánico simple o un sistema térmico.

### 📊 Respuesta al Escalón Unitario

$$C(s) = \frac{1}{s(Ts+1)} = \frac{A}{s} + \frac{B}{Ts+1} = \frac{1}{s} - \frac{T}{Ts+1} = \frac{1}{s} - \frac{1}{s+(1/T)}$$

$$c(t) = 1 - e^{-t/T}$$

![[Teoria de Control U3 respuesta escalon primer orden-20260829004202.png]]

**Puntos clave:**
- La salida nunca alcanza exactamente el valor estable de 1, pero se considera dentro del **2%** a partir de **4T**.
- **T** se llama la **constante de tiempo**.
- En $t=T$: $c(T) = 1-e^{-1} \approx 63.2\%$ del valor final; en $2T \approx 86.5\%$; en $3T \approx 95\%$; en $4T \approx 98.2\%$; en $5T \approx 99.3\%$.

### 📈 Respuesta a la Rampa

$$C(s) = \left(\frac{1}{s^2}\right)\left(\frac{1}{Ts+1}\right) = \frac{1}{s^2} - \frac{T}{s} + \frac{T^2}{Ts+1}$$

$$c(t) = t - T + Te^{-t/T}$$

El sistema tiene una respuesta retrasada que iguala la pendiente de la rampa, pero nunca alcanza su valor real: existe un **error de estado estacionario constante de valor $T$**.

### ⚡ Respuesta al Impulso Unitario

$$C(s) = (1)\left(\frac{1}{Ts+1}\right) = \frac{1}{Ts+1} \qquad c(t) = \frac{1}{T}e^{-t/T}$$

### 🔧 Funciones de MATLAB/Octave para Respuestas

| Función | Uso |
|---|---|
| `step()` | Respuesta a escalón unitario |
| `impulse()` | Respuesta a impulso unitario |
| `ramp()` | Respuesta a rampa (solo en Octave) |

---

## 4. Sistemas de Segundo Orden

### 📐 Función de Transferencia en Lazo Cerrado

$$\frac{C(s)}{R(s)} = \frac{\dfrac{\omega_n^2}{s(s+2\zeta\omega_n)}}{1+\dfrac{\omega_n^2}{s(s+2\zeta\omega_n)}} = \frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$$

Ejemplos físicos típicos: circuitos RLC, sistemas mecánicos con resorte y amortiguador.

**Parámetros:**
- $\omega_n$: **frecuencia natural no amortiguada**
- $\zeta$: **factor de amortiguamiento**
- $\sigma = \zeta\omega_n$: **atenuación**

### 🔍 Clasificación según $\zeta$

| Caso | Condición | Comportamiento | Polos |
|---|---|---|---|
| **Subamortiguado** | $0 < \zeta < 1$ | Oscilatoria decreciente | Complejos conjugados |
| **No amortiguado** | $\zeta = 0$ | Oscila indefinidamente, no se amortigua | Imaginarios puros |
| **Críticamente amortiguado** | $\zeta = 1$ | Decae lo más rápido posible sin oscilar | Reales e iguales |
| **Sobreamortiguado** | $\zeta > 1$ | Decae sin oscilar (lento) | Reales y distintos |

### 📊 Respuesta al Escalón Unitario (por casos)

Partiendo de:
$$C(s) = \left(\frac{1}{s}\right)\left(\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}\right)$$

**Caso subamortiguado ($0<\zeta<1$):** completando el binomio cuadrado aparece $\omega_d = \omega_n\sqrt{1-\zeta^2}$, la **frecuencia natural amortiguada**:

$$c(t) = 1 - e^{-\zeta\omega_n t}\cos\omega_d t + \frac{\zeta}{\sqrt{1-\zeta^2}}e^{-\zeta\omega_n t}\sin\omega_d t$$

Oscila con amplitud decreciente hasta llegar a 1 cuando $t\to\infty$.

**Caso no amortiguado ($\zeta=0$):** aquí $\omega_d = \omega_n$, y la respuesta oscila para siempre sin decaer:

$$c(t) = 1 - \cos\omega_n t$$

**Caso críticamente amortiguado ($\zeta=1$):**

$$C(s) = \frac{\omega_n^2}{s(s+\omega_n)^2} \quad\Rightarrow\quad c(t) = 1 - e^{-\omega_n t} - \omega_n t\,e^{-\omega_n t}$$

Ya no hay oscilaciones; las exponenciales decrecen y la salida se estabiliza en 1.

**Caso sobreamortiguado ($\zeta>1$):** tras la descomposición en fracciones parciales (con $s_{1,2}=(\zeta\mp\sqrt{\zeta^2-1})\omega_n$):

$$c(t) = 1 + \frac{\omega_n}{2\sqrt{\zeta^2-1}}\left(\frac{e^{-s_1 t}}{s_1} - \frac{e^{-s_2 t}}{s_2}\right), \quad t\geq 0$$

Nuevamente sin oscilaciones; exponenciales decrecientes que estabilizan la respuesta en 1.

![[Teoria de Control U3 respuesta escalon segundo orden-20260829004203.png]]

> La gráfica anterior (Figura 5-7 de Ogata) muestra $c(t)$ vs $\omega_n t$ para distintos valores de $\zeta$: entre menor sea $\zeta$, mayor es el sobrepaso y la oscilación; para $\zeta \geq 1$ la respuesta ya no rebasa el valor final.

### ⚡ Respuesta al Impulso Unitario (por casos)

$$\text{Para } 0\leq\zeta<1: \quad c(t) = \frac{\omega_n}{\sqrt{1-\zeta^2}}e^{-\zeta\omega_n t}\sin\left(\omega_n\sqrt{1-\zeta^2}\,t\right)$$

$$\text{Para } \zeta=1: \quad c(t) = \omega_n^2\, t\, e^{-\omega_n t}$$

$$\text{Para } \zeta>1: \quad c(t) = \frac{\omega_n}{2\sqrt{\zeta^2-1}}\left[e^{-(\zeta-\sqrt{\zeta^2-1})\omega_n t} - e^{-(\zeta+\sqrt{\zeta^2-1})\omega_n t}\right]$$

---

## 5. Especificaciones de la Respuesta Transitoria

Para fundamentar el diseño de sistemas de control conviene establecer parámetros que identifiquen las características deseadas de la respuesta. Estos son los parámetros comunes en una respuesta al escalón (según Ogata):

![[Teoria de Control U3 especificaciones respuesta transitoria-20260829004204.png]]

| Parámetro | Símbolo | Definición |
|---|---|---|
| **Tiempo de retardo** | $t_d$ | Tiempo requerido para que la respuesta alcance por primera vez la mitad del valor final |
| **Tiempo de subida** | $t_r$ | Tiempo para que la respuesta pase del 10 al 90%, del 5 al 95%, o del 0 al 100% del valor final. En sistemas subamortiguados de 2º orden suele usarse 0-100%; en sobreamortiguados, 10-90% |
| **Tiempo pico** | $t_p$ | Tiempo requerido para alcanzar el primer pico de sobreelongación |
| **Máxima sobreelongación** | $M_p$ | Máximo valor del pico de la curva, medido a partir de la unidad |
| **Tiempo de asentamiento** | $t_s$ | Tiempo para que la curva entre en un rango alrededor del valor final (criterio típico: 2% o 5%). Se relaciona con la mayor constante de tiempo del sistema |

**Porcentaje de sobreelongación máxima:**

$$\%\text{Sobreelongación} = \frac{c(t_P)-c(\infty)}{c(\infty)} \times 100\%$$

> ⚠️ No todas las especificaciones aplican en todos los casos: por ejemplo, una respuesta sobreamortiguada no tiene "overshoot", por lo que $M_p$ y $t_p$ no se pueden definir para ella. Si el sistema es de segundo orden **sin ceros** en el numerador, su respuesta queda descrita únicamente por $\zeta$ y $\omega_n$ (de ahí dependen $M_p$ y $t_r$).

**Herramienta práctica:** en MATLAB, la función `stepinfo()` calcula automáticamente estas especificaciones a partir de la función de transferencia.

---

## 6. Identificación de Sistemas en Octave

Repaso de la técnica de identificación (vista conceptualmente en la Unidad II) aplicada con herramientas gratuitas como Octave, sin usar los toolboxes automáticos de MATLAB.

### 🎬 Procedimiento

1. Se parte de un sistema real del que **no se tiene modelo matemático**.
2. Se le da una entrada de tipo **escalón unitario** (la más fácil de aplicar, y suele coincidir con la entrada esperada en la realidad) y se mide la salida en el tiempo.
3. Se grafica la salida contra el tiempo.
4. Se observa la gráfica y se identifica a cuál de los casos ya estudiados (1er o 2do orden, tipo de amortiguamiento) se parece.
5. Se propone un modelo correspondiente (por ejemplo, 2º orden no amortiguado: $G(s) = \dfrac{\omega_n^2}{s^2+\omega_n^2}$).
6. Se proponen valores iniciales de los parámetros faltantes, aproximándolos de la gráfica (por ejemplo, midiendo el periodo de oscilación para estimar $\omega_n$).
7. Se simula la propuesta (`step()`) y se compara contra la respuesta real.
8. Se reajusta el modelo si no coincide (por ejemplo, verificando que $\omega_n$ esté en **rad/s** y no en Hz: $\omega_n = 2\pi/T$).
9. Se repiten los pasos 7 y 8 hasta lograr una buena aproximación (las curvas simulada y real quedan prácticamente empalmadas).

> ⚠️ **Cuidado común:** confundir la frecuencia en Hz con $\omega_n$ en rad/s produce un modelo con periodo de oscilación equivocado.

**Ajuste del eje de tiempo:** si al graficar con `step()` el eje de tiempo no coincide con el usado en la medición real, se puede indicar explícitamente:

```matlab
step(G, t)   % t = vector de tiempo de la medición real
```

**Identificación con datos capturados (System Identification Toolbox):**

```matlab
DAT = iddata(out.y.data, out.u.data, 0.01)
tfest(DAT, 2, 0)   % estima función de transferencia de orden 2, sin ceros
```

---

## 7. Estabilidad

### 📌 Concepto

Un sistema es **inestable** si su respuesta aumenta de forma monótona u oscila con amplitud creciente.

La estabilidad de un sistema en lazo cerrado se determina a partir de la **ubicación de sus polos** (las raíces del denominador de la función de transferencia) en el **plano s**:

$$s = \sigma + j\omega$$

![[Teoria de Control U3 plano s estabilidad-20260829004205.png]]

### ⚖️ Condición de Estabilidad

> Si algún polo se encuentra en el **semiplano derecho** del plano s ($\text{Re}(s) > 0$), la respuesta del sistema aumenta de forma monótona u oscila con amplitud creciente → el sistema es **inestable**.
>
> La condición de estabilidad es que **todos los polos** se encuentren fuera del semiplano derecho.

### 📝 Ejemplo Resuelto

Sistema: $\dfrac{C(s)}{R(s)} = \dfrac{s+5}{s^3-2s^2+4s-7}$

1. Se encuentra la **ecuación característica** (denominador igualado a 0): $s^3-2s^2+4s-7=0$
2. Se resuelve (por ejemplo con WolframAlpha): una raíz real positiva ($s\approx 1.8664$) y dos complejas conjugadas con parte real positiva ($s\approx 0.0668 \pm 1.9355i$).
3. Como **todos** los polos están en el semiplano derecho → el sistema es **inestable**. La respuesta al escalón crece sin límite.

**Segundo ejemplo:** $\dfrac{C(s)}{R(s)} = \dfrac{s^2-4}{s^3+3s^2+s+3}$, con ecuación característica $s^3+3s^2+s+3=0$ y raíces $s=-3,\ s=-j,\ s=j$. Ningún polo está en el semiplano derecho (dos están justo sobre el eje imaginario) → el sistema es **estable**, aunque en el caso límite se denomina **marginalmente estable**.

### 🌀 Estabilidad Marginal

Caso especial en que algún polo se encuentra **sobre el eje imaginario** y ningún polo está en el semiplano derecho. Esos polos producen oscilaciones de **amplitud constante** (es el caso no amortiguado, $\zeta=0$).

> ⚠️ Entre mayor sea la magnitud de los polos imaginarios, mayor es la frecuencia de oscilación. Ejemplo: $G_1(s)=\dfrac{1}{s^2+1}$ (polos en $\pm j$) oscila mucho más lento que $G_2(s)=\dfrac{36}{s^2+36}$ (polos en $\pm 6j$).
>
> Aunque se considera estable, **no es recomendable**: cualquier ruido podría desestabilizar la respuesta y hacer crecer la oscilación indefinidamente, como si el sistema fuera inestable.

**Importante:** la estabilidad es una propiedad del sistema (sus polos), **no depende de la entrada**. El análisis ignora los polos de la señal de entrada. En la práctica, es más recomendable que los polos estén en una región del semiplano izquierdo **no tan cercana** al eje imaginario.

---

## 8. Criterio de Estabilidad de Routh-Hurwitz

### 🎯 Utilidad

Permite determinar cuántos polos en lazo cerrado están en el semiplano derecho **sin** tener que factorizar el polinomio o resolver la ecuación característica. Es especialmente útil cuando la ecuación característica contiene **parámetros como incógnitas** (por ejemplo, una ganancia de diseño $K$), caso en el que las herramientas numéricas no pueden resolver directamente las raíces.

### 📋 Procedimiento

1. Escribir la ecuación característica como:
$$a_0 s^n + a_1 s^{n-1} + \cdots + a_{n-1}s + a_n = 0 \qquad (a_n \neq 0)$$
2. Si algún coeficiente es cero o negativo habiendo al menos uno positivo → el sistema **no es estable** (raíz positiva o compleja con parte real positiva). Si todos son negativos, se multiplica la ecuación por $-1$ y se continúa.
3. Si todos los coeficientes son positivos, se construye el **arreglo de Routh**:

| $s^n$ | $a_0$ | $a_2$ | $a_4$ | $\cdots$ |
|---|---|---|---|---|
| $s^{n-1}$ | $a_1$ | $a_3$ | $a_5$ | $\cdots$ |
| $s^{n-2}$ | $b_1$ | $b_2$ | $b_3$ | $\cdots$ |
| $s^{n-3}$ | $c_1$ | $c_2$ | $\cdots$ | |
| $\vdots$ | | | | |

Con los coeficientes nuevos calculados como:

$$b_1 = \frac{a_1 a_2 - a_0 a_3}{a_1} \qquad b_2 = \frac{a_1 a_4 - a_0 a_5}{a_1} \qquad c_1 = \frac{b_1 a_3 - a_1 b_2}{b_1} \qquad \ldots$$

4. **Criterio:** el número de raíces con parte real positiva es igual al número de **cambios de signo** en la primera columna del arreglo.

> **Condición necesaria y suficiente de estabilidad:** los coeficientes de la ecuación característica son positivos **y** todos los términos de la primera columna del arreglo son positivos (sin cambios de signo).

### 🔧 Caso Especial 1 — Cero en la primera columna (con el resto de la fila distinto de cero)

Se sustituye el cero por un valor positivo muy pequeño $\varepsilon$ y se continúa el arreglo evaluando el signo en el límite $\varepsilon \to 0$.

**Ejemplo:** $s^3+3s+2=0$ (coeficiente de $s^2$ es cero)

| $s^3$ | 1 | 3 |
|---|---|---|
| $s^2$ | $\varepsilon$ | 2 |
| $s^1$ | $b_1 = 3-\dfrac{2}{\varepsilon}$ | |
| $s^0$ | $c_1 = 2$ | |

Como $\varepsilon$ es muy pequeño, $b_1 \to -\infty$ (negativo) → **dos cambios de signo** en la primera columna → el sistema tiene dos polos en el semiplano derecho → **inestable**.

### 🔧 Caso Especial 2 — Fila completa de ceros

Ocurre cuando existen raíces simétricas respecto al origen (pares en el eje imaginario, o reales opuestas). Procedimiento:

1. Formar el **polinomio auxiliar** con los coeficientes de la fila anterior a la fila de ceros.
2. Derivar ese polinomio auxiliar.
3. Sustituir la fila de ceros por los coeficientes de la derivada.
4. Continuar el arreglo normalmente.

**Ejemplo:** $s^5+2s^4+24s^3+48s^2+25s+50=0$

| $s^5$ | 1 | 24 | 25 |
|---|---|---|---|
| $s^4$ | 2 | 48 | 50 |
| $s^3$ | 0 → **8** | 0 → **96** | |
| $s^2$ | 24 | 50 | |
| $s^1$ | 79.33 | | |
| $s^0$ | 50 | | |

Polinomio auxiliar: $2s^4+48s^2+50$ → derivada: $8s^3+96s$ (coeficientes 8 y 96 sustituyen la fila de ceros). Sin cambios de signo en la primera columna → sistema **estable** (pero **marginalmente estable**, pues el polinomio auxiliar indica polos sobre el eje imaginario).

### 🔍 Routh con un Parámetro de Diseño Incógnita

Cuando la ecuación característica depende de una ganancia $K$ (por retroalimentación), el criterio de Routh permite encontrar el **rango de valores de $K$** que mantienen la estabilidad — muy útil en el diseño de controladores.

**Ejemplo:** para un lazo cerrado con ecuación característica $s^4+3s^3+3s^2+2s+K=0$, aplicando Routh se obtienen las restricciones:

$$0 < K < \frac{14}{9}$$

> **Nota importante:** al existir retroalimentación, la ecuación característica del sistema completo es distinta a la del controlador o la planta por separado. El análisis de estabilidad debe hacerse sobre el sistema de control **completo**, incluyendo la retroalimentación.

---

## 9. Error en Estado Estable

### 📌 Definición

El **error en estado estable** ($e_{ss}$) es la diferencia entre la entrada y la respuesta del sistema una vez que éste se ha estabilizado. Puede tender a cero (por ejemplo, 1er orden ante escalón) o mantenerse constante distinto de cero (por ejemplo, 1er orden ante rampa).

Para un sistema en lazo cerrado con $\dfrac{C(s)}{R(s)} = \dfrac{G(s)}{1+G(s)}$, la función de transferencia del error es:

$$\frac{E(s)}{R(s)} = \frac{1}{1+G(s)}$$

Y, por el **teorema del valor final**:

$$e_{ss} = \lim_{t\to\infty} e(t) = \lim_{s\to 0} sE(s) = \lim_{s\to 0}\frac{sR(s)}{1+G(s)}$$

> El error depende tanto del sistema $G(s)$ como de la entrada $R(s)$.

### 🔢 Sistemas Tipo N

Para una función de transferencia genérica:

$$G(s) = \frac{K(T_a s+1)(T_b s+1)\cdots(T_m s+1)}{s^N(T_1 s+1)(T_2 s+1)\cdots(T_p s+1)}$$

el exponente $N$ (número de integradores puros, $1/s^N$, en el camino directo) clasifica al sistema como **tipo 0, tipo 1, tipo 2**, etc.

### 📊 Tabla Resumen de Errores en Estado Estable

| Tipo de sistema | Escalón unitario | Rampa unitaria | Parábola unitaria |
|---|---|---|---|
| **Tipo 0** | $\dfrac{1}{1+K}$ | $\infty$ | $\infty$ |
| **Tipo 1** | $0$ | $\dfrac{1}{K}$ | $\infty$ |
| **Tipo 2** | $0$ | $0$ | $\dfrac{1}{K}$ |
| **Tipo 3 o mayor** | $0$ | $0$ | $0$ |

### 💡 Observaciones de Diseño

- Aumentar el **tipo** del sistema disminuye el error, pero en la práctica **tipo 2** suele ser el límite factible (tipo 3+ es poco común).
- Aumentar la **ganancia $K$** también reduce el error en los casos de error constante, pero al aumentar $K$ se corre el riesgo de **volver inestable** el sistema (ver Routh-Hurwitz).
- **Cómo aumentar $K$:** agregando un amplificador.
- **Cómo aumentar el tipo del sistema:** agregando bloques integradores en serie en el camino directo (circuitos con amplificadores operacionales en configuración integradora, o integración numérica en sistemas digitales). Igual que con $K$, agregar integradores también puede volver inestable al sistema.

> Siempre existe un **compromiso** entre precisión en estado estacionario y estabilidad del sistema.

---

## 10. Simulación en MATLAB/Octave

### ✅ Lo que se debe saber hacer

- Capturar o definir una función de transferencia.
- Darle una entrada particular a un sistema definido por su función de transferencia.
- Observar la salida del sistema para la entrada dada.

### 🔧 Entradas sin función predefinida (rampa, parábola, etc.)

No existe una función `parabola()` en MATLAB/Octave, por lo que se recurre a `lsim()` con una entrada definida explícitamente:

```matlab
% Sistema de tipo 2
G = tf(1, [1 2 1 0 0])     % 1 / (s^4 + 2s^3 + s^2)

% Entrada parabólica: r(t) = t^2
t = 0:0.01:20;
r = t.^2;
y = lsim(G, r, t);
plot(t, y)

% Para comparar entrada y salida en la misma gráfica:
hold on
plot(t, r, 'r')   % entrada en rojo
```

### 📦 Comandos Clave de la Unidad

```matlab
step(G)             % respuesta al escalón unitario
step(G, t)          % respuesta al escalón, con eje de tiempo personalizado
impulse(G)          % respuesta al impulso unitario
ramp(G)             % respuesta a la rampa (solo Octave)
lsim(G, u, t)        % respuesta a una entrada arbitraria u(t)
stepinfo(G)         % especificaciones de la respuesta al escalón (td, tr, tp, Mp, ts)
pole(G)             % polos del sistema
damp(G)             % ζ, ωn de cada polo
```

---

## 🎯 Conceptos Clave para Recordar

| Concepto | Definición | Fórmula / Valor |
|---|---|---|
| **Constante de tiempo (1er orden)** | Tiempo en que la respuesta alcanza 63.2% del valor final | $\tau = T$ |
| **Tiempo de asentamiento (1er orden, 2%)** | | $t_s \approx 4T$ |
| **Frecuencia amortiguada** | Frecuencia de oscilación del caso subamortiguado | $\omega_d = \omega_n\sqrt{1-\zeta^2}$ |
| **Atenuación** | Parte real de los polos (con signo negativo) | $\sigma = \zeta\omega_n$ |
| **Sobreelongación máxima** | Pico de la respuesta sobre el valor final | $M_p = \dfrac{c(t_p)-c(\infty)}{c(\infty)}\times100\%$ |
| **Estabilidad** | Todos los polos fuera del semiplano derecho | $\text{Re}(s) < 0 \;\forall s$ |
| **Estabilidad marginal** | Polos sobre el eje imaginario, ninguno en semiplano derecho | Oscilación de amplitud constante |
| **Routh-Hurwitz** | Nº de cambios de signo en la 1ª columna = nº de polos inestables | Sin resolver la ecuación característica |
| **Sistema tipo N** | Número de integradores puros en $G(s)$ | Determina si $e_{ss}$ es finito, cero o infinito |

---
