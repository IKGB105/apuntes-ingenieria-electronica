#  Modelos Matemáticos de Sistemas Físicos

#study-guide #control-systems #matemáticas

---

## 📚 Tabla de Contenidos

1. [[#1-Introducción]]
2. [[#2-Modelos-Matemáticos-de-Sistemas-Físicos]]
3. [[#3-Funciones-de-Transferencia]]
4. [[#4-Diagramas-de-Bloques]]
5. [[#5-Caracterización-de-Sistemas-de-Primer-y-Segundo-Orden]]
6. [[#6-Simulación-de-Ejemplos-en-MATLAB]]

---
## 1. Introducción

### 🎯 Concepto Fundamental

Un **modelo matemático** de un sistema dinámico es un conjunto de ecuaciones que representan la dinámica del sistema con precisión.

**Puntos clave:**
- No existe un único modelo matemático para un sistema
- Un sistema puede representarse de múltiples formas dependiendo de la perspectiva
- La mayoría de sistemas (mecánicos, eléctricos, térmicos, etc.) se describen con **ecuaciones diferenciales**

### 📐 Obtención del Modelo

Las ecuaciones diferenciales se obtienen de **leyes físicas**:
- **Sistemas mecánicos**: Leyes de Newton
- **Sistemas eléctricos**: Leyes de Kirchhoff

> ⚠️ Obtener un modelo matemático razonable es la parte más importante del análisis.

### ⚖️ Compromiso: Simplicidad vs Precisión

```
Modelo simplificado → Análisis rápido (idea general)
        ↓
Modelo completo → Análisis detallado (precisión mayor)
```

---

## 2. Modelos Matemáticos de Sistemas Físicos

### 🎯 ¿Qué es un Modelo Matemático?

Un **modelo matemático** de un sistema dinámico es un conjunto de ecuaciones que representan la dinámica del sistema con precisión.

**Características:**
- No existe un único modelo para un sistema
- Un sistema puede tener múltiples modelos según la perspectiva
- La mayoría se describen con **ecuaciones diferenciales**
- Se obtienen de **leyes físicas** específicas del dominio

### 🔬 Obtención del Modelo por Dominio

| Dominio | Leyes Físicas | Ejemplo |
|---------|---------------|---------|
| **Mecánico** | Leyes de Newton, F=ma | Sistemas masa-resorte-amortiguador |
| **Eléctrico** | Leyes de Kirchhoff, Ohm | Circuitos RLC |
| **Térmico** | Transferencia de calor | Sistemas de temperatura |
| **Económico, Biológico, etc.** | Leyes específicas del dominio | Poblaciones, mercados |

> ⚠️ **Regla de oro:** Obtener un modelo matemático razonable es la parte más importante del análisis.

### ⚖️ Compromiso: Simplicidad vs Precisión

```
MODELO SIMPLIFICADO
    ↓
    • Fácil de analizar
    • Rápido de resolver
    • Idea general de la solución
    ↓
MODELO COMPLETO
    ↓
    • Análisis más detallado
    • Mayor precisión
    • Comportamiento más realista
```

**Estrategia práctica:**
1. Desarrollar modelo simplificado primero
2. Si es suficientemente preciso, usarlo
3. Si se necesita más precisión, agregar complejidad

### 🔄 Sistemas Lineales vs No Lineales

Un sistema es **lineal** si cumple:

#### ✅ Principio de Superposición
Si entrada $x_1$ produce salida $y_1$, y entrada $x_2$ produce salida $y_2$:
$$\text{Entrada } (x_1 + x_2) \rightarrow \text{Salida } (y_1 + y_2)$$

#### ✅ Principio de Escalabilidad (Homogeneidad)
Si entrada $x$ produce salida $y$:
$$\text{Entrada } (N \cdot x) \rightarrow \text{Salida } (N \cdot y)$$

donde N es cualquier constante.

**Combinados = Principio de Linealidad**

### ⏰ Sistemas Invariantes en el Tiempo (LTI)

Un sistema es **LTI** (Linear Time-Invariant) si:
- Es lineal
- Sus parámetros son **constantes en el tiempo**
- Se representa con ecuaciones diferenciales de **coeficientes constantes**

**Ejemplo LTI:**
$$m\frac{d^2x}{dt^2} + c\frac{dx}{dt} + kx = f(t)$$

donde m, c, k son constantes

**En este curso:** Se trabaja principalmente con sistemas **lineales e invariantes en el tiempo (LTI)**

---

## 3. Funciones de Transferencia

### 📌 Definición

$$G(s) = \frac{\mathcal{L}\{y(t)\}}{\mathcal{L}\{x(t)\}} = \frac{Y(s)}{X(s)}$$

Donde:
- Y(s) = transformada de Laplace de la salida
- X(s) = transformada de Laplace de la entrada
- **Solo válido para sistemas LTI con condiciones iniciales = 0**

### Obtención de la Función de Transferencia

**Paso 1:** Ecuación diferencial general
$$a_n\frac{d^ny}{dt^n} + a_{n-1}\frac{d^{n-1}y}{dt^{n-1}} + \cdots + a_1\frac{dy}{dt} + a_0y = b_m\frac{d^mx}{dt^m} + \cdots + b_0x$$

**Paso 2:** Aplicar transformada de Laplace (CI = 0)

**Paso 3:** Factorizar y simplificar

**Paso 4:** Obtener $G(s) = \frac{Y(s)}{X(s)}$

### 🧭 Cómo pasar de una ecuación diferencial a una función de transferencia

> Válido para sistemas LTI con **condiciones iniciales cero**.

#### Procedimiento directo

1. Escribe la ecuación con salida $y(t)$ y entrada $x(t)$.
2. Aplica transformada de Laplace a cada término:
  - $\mathcal{L}\{y(t)\}=Y(s)$
  - $\mathcal{L}\{\dot y(t)\}=sY(s)$
  - $\mathcal{L}\{\ddot y(t)\}=s^2Y(s)$
  - Igual para $x(t)$ y sus derivadas.
3. Agrupa términos con $Y(s)$ en un lado y con $X(s)$ en el otro.
4. Factoriza:
  $$Y(s)\,[\text{polinomio en } s] = X(s)\,[\text{polinomio en } s]$$
5. Divide entre $X(s)$ para obtener:
  $$G(s)=\frac{Y(s)}{X(s)}=\frac{\text{polinomio de la entrada}}{\text{polinomio de la salida}}$$

#### Ejemplo resuelto

Ecuación diferencial:
$$\ddot y(t)+3\dot y(t)+2y(t)=4\dot x(t)+5x(t)$$

Aplicando Laplace con CI = 0:
$$s^2Y(s)+3sY(s)+2Y(s)=4sX(s)+5X(s)$$

Factorizando:
$$Y(s)(s^2+3s+2)=X(s)(4s+5)$$

Función de transferencia:
$$G(s)=\frac{Y(s)}{X(s)}=\frac{4s+5}{s^2+3s+2}$$

#### Plantilla rápida

Si:
$$a_n y^{(n)}+a_{n-1} y^{(n-1)}+\cdots+a_0y=b_m x^{(m)}+\cdots+b_0x$$

Entonces (CI=0):
$$G(s)=\frac{Y(s)}{X(s)}=\frac{b_m s^m+b_{m-1}s^{m-1}+\cdots+b_0}{a_n s^n+a_{n-1}s^{n-1}+\cdots+a_0}$$

### 🎛️ Orden del Sistema

El **orden** = máxima potencia de s en el denominador

**Ejemplo:** $G(s) = \frac{10}{s^2 + 2s + 10}$ → Sistema de **orden 2** (segundo orden)

### 💡 Propiedades Importantes

- La función de transferencia es **independiente de la entrada**
- Si se conoce G(s), se puede estudiar la respuesta para varias entradas
- G(s) = transformada de Laplace de la **respuesta al impulso**

### Convolución y Transformada de Laplace

$$y(t) = \int_0^t g(\tau)x(t-\tau) d \tau$$

En el dominio de Laplace:
$$Y(s) = G(s) \cdot X(s)$$

> **Ventaja:** Es más fácil multiplicar que convolucionar

---

## 4. Diagramas de Bloques

### 🎨 Representación Gráfica

Un diagrama de bloques muestra:
- Funciones que realiza cada componente
- Flujo de señales entre componentes

### 🔲 Elementos del Diagrama

| Elemento | Símbolo | Función |
|----------|---------|---------|
| **Bloque** | Rectángulo | Contiene la función de transferencia G(s) |
| **Punto de suma** | Círculo con cruz | Suma/resta de señales (mismas unidades) |
| **Bifurcación** | Punto en la línea | Una señal se conecta a varios destinos |

### Relación Fundamental

$$Y(s) = G(s) \cdot X(s)$$

Esta relación es **equivalente** en diagramas de bloques.

### 🔗 Conexiones Básicas

#### Serie (Cascada)
```
X(s) → [G₁] → [G₂] → Y(s)
```
$$G_{eq}(s) = G_1(s) \cdot G_2(s)$$

#### Paralelo
```
      ↓ [G₁] ↓
X(s) →          → Σ → Y(s)
      ↓ [G₂] ↓
```
$$G_{eq}(s) = G_1(s) + G_2(s)$$

#### Lazo Cerrado (Feedback)
```
         +─────────[G(s)]─────────+
         |                         |
X(s) ────┤Σ                        ├─→ Y(s)
         |    −   ↑               |
         +────────[H(s)]──────────+
```

**Función de transferencia de lazo cerrado:**
$$G_{LC}(s) = \frac{G(s)}{1 + G(s)H(s)}$$

### 📊 Tipos de Función de Transferencia

#### 1. **Trayectoria Directa**
$$G_d(s) = \frac{Y(s)}{E(s)}$$

#### 2. **Lazo Abierto**
$$G_{LA}(s) = \frac{B(s)}{E(s)} = G(s)H(s)$$

#### 3. **Lazo Cerrado**
$$T(s) = \frac{Y(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)}$$

### 🎯 Regla de Mason

Alternativa para encontrar la función de transferencia de diagramas complejos.

**Referencia:** [Explicación con ejemplos](https://wilaebaelectronica.blogspot.com/2020/03/diagrama-de-bloques-solucion-por-formula-de-ganancia-de-mason.html)

---

## 5. Caracterización de Sistemas de Primer y Segundo Orden

### 🔍 ¿Qué es la Caracterización?

Proceso de determinar el **orden** de un sistema y sus **parámetros característicos** a partir de su respuesta ante entradas conocidas.

### 📦 Enfoques para Obtener un Modelo

#### 🟨 White Box (Caja Blanca)
- **Se conoce** la estructura interna del sistema
- **Se aplican** leyes físicas del dominio
- **Ventaja:** Modelo preciso y confiable
- **Ejemplo:** Derivar ecuaciones de un circuito RLC usando Kirchhoff

#### ⬜ Gray Box (Caja Gris)
- **Se conoce parcialmente** la estructura interna del sistema
- **Se combinan** leyes físicas + datos experimentales
- **Ventaja:** Buen equilibrio entre precisión y esfuerzo de modelado
- **Uso típico:** Algunos parámetros son conocidos y otros se estiman con identificación
- **Ejemplo:** En un motor DC se conoce la forma del modelo, pero se ajustan $K$, $\tau$ o fricción con pruebas

#### 🟫 Black Box (Caja Negra)
- **Se desconoce** la estructura interna
- **Se experimenta** con entradas y salidas observadas
- **Ventaja:** No se necesita conocer los detalles internos
- **Proceso:** Proponer modelo, ajustar parámetros, validar

### 🎯 Identificación de Sistemas

**Definición:** Obtener un modelo matemático experimental variando entradas y analizando salidas.

**Pasos:**
1. Aplicar entrada conocida $x(t)$
2. Medir salida $y(t)$
3. Proponer modelo: orden y estructura
4. Ajustar parámetros hasta coincidir con datos reales
5. Validar el modelo con nuevas entradas
6. Una vez identificado, se puede **cambiar entrada o condiciones iniciales** para predecir nuevas respuestas

---

### 📊 Sistemas de Primer Orden

#### Forma Estándar

$$G(s) = \frac{K}{\tau s + 1}$$

O también:
$$G(s) = \frac{\omega_n}{s + \omega_n}$$

**Parámetros:**
- $K$ = ganancia estática (relación salida/entrada en estado estable)
- $\tau$ = constante de tiempo (segundos)
- $\omega_n$ = frecuencia natural (rad/s), donde $\omega_n = 1/\tau$

#### Ecuación Diferencial

$$\tau\frac{dy}{dt} + y = Kx(t)$$

#### Respuesta al Escalón Unitario

Entrada: $x(t) = u(t)$ (escalón unitario)

Salida en el tiempo:
$$y(t) = K(1 - e^{-t/\tau}) \quad \text{para } t \geq 0$$

**Características:**
- Valor inicial: $y(0) = 0$
- Valor final (estado estable): $y(\infty) = K$
- En $t = \tau$: $y(\tau) = K(1 - e^{-1}) \approx 0.632K$
- **Tiempo de asentamiento al 2%:** $t_s \approx 4\tau$

#### Ejemplo Gráfico

```
    y(t)
     K  |          ╱─────────── (valor final = K)
        |       ╱
 0.632K |   ╱─┤ (en t = τ)
        |  ╱
        |╱
        └────────────────── t
            τ   2τ   3τ   4τ
```

#### Ejemplos Físicos

| Sistema | G(s) | τ |
|---------|------|---|
| Circuito RL | $\frac{R}{Ls+R}$ | $L/R$ |
| Circuito RC | $\frac{1}{RCs+1}$ | $RC$ |
| Motor DC | $\frac{K_m}{(\tau_m s+1)}$ | $\tau_m$ (constante de tiempo del motor) |

---

### 📊 Sistemas de Segundo Orden

#### Forma Estándar

$$G(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$

**Parámetros:**
- $\omega_n$ = frecuencia natural no amortiguada (rad/s)
- $\zeta$ = factor de amortiguamiento (adimensional)
- $\zeta\omega_n$ = factor de amortiguamiento relativo

#### Ecuación Diferencial

$$\frac{d^2y}{dt^2} + 2\zeta\omega_n\frac{dy}{dt} + \omega_n^2 y = \omega_n^2 x(t)$$

#### Casos Según Factor de Amortiguamiento ($\zeta$)

| Caso | $\zeta$ | Respuesta | Polos |
|------|---------|-----------|-------|
| **Subamortiguado** | $0 < \zeta < 1$ | Oscilante con decaimiento | Complejos conjugados |
| **Críticamente amortiguado** | $\zeta = 1$ | Rápido, sin oscilación | Reales e iguales |
| **Sobreamortiguado** | $\zeta > 1$ | Lento, sin oscilación | Reales y distintos |
| **Sin amortiguamiento** | $\zeta = 0$ | Oscilatorio puro | Imaginarios puros |

#### Respuesta al Escalón Unitario

**Para $0 < \zeta < 1$ (Subamortiguado):**

$$y(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \phi)$$

donde:
- $\omega_d = \omega_n\sqrt{1-\zeta^2}$ = frecuencia amortiguada
- $\phi = \arccos(\zeta)$

**Características importantes:**
- Valor inicial: $y(0) = 0$
- Valor final: $y(\infty) = 1$
- **Sobrepaso (overshoot):** $M_p = e^{-\zeta\pi/\sqrt{1-\zeta^2}}$
- **Porcentaje de sobrepaso:** $\%OS = M_p \times 100$
- **Tiempo de pico:** $t_p = \frac{\pi}{\omega_d}$
- **Tiempo de asentamiento (criterio 2%):** $t_s = \frac{4}{\zeta\omega_n}$
- **Tiempo de subida:** $t_r = \frac{\pi - \phi}{\omega_d}$

#### Gráficas Comparativas

```
Subamortiguado (ζ < 1):           Críticamente amortiguado (ζ = 1):
    y(t)                              y(t)
   1.5|  ╱╲ ╱╲ ╱╲                   1.2| ╱────
      | ╱  ╲╱  ╲╱                     |╱
    1 |─────────────                1 |────────
      |
    0 |─────────────── t             0 |──────────── t

Sobreamortiguado (ζ > 1):         Sin amortiguamiento (ζ = 0):
    y(t)                              y(t)
   1.2|  ╱────                       2 |  ╱╲ ╱╲
      | ╱                           1.5| ╱  ╲╱  ╲
    1 |────────────                 1 |─────────────
      |                               |
    0 |──────────── t                0 |──────────── t
```

#### Ejemplos Físicos

| Sistema | Descripción |
|---------|-------------|
| **Circuito RLC** | $G(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$ |
| **Suspensión de vehículo** | Sistema masa-amortiguador-resorte |
| **Péndulo amortiguado** | Sistema de control de oscilaciones |
| **Motor con carga** | Motor + inercia + amortiguamiento |

---

### 🔄 Relación entre Parámetros

```
Polos del sistema: s = -\zeta\omega_n ± j\omega_n\sqrt{1-\zeta^2}
                        ↑                     ↑
                        Parte real            Parte imaginaria
                        (amortiguamiento)     (oscilación)
```

**Ubicación de polos → Comportamiento del sistema**

---

### 🎬 Procedimiento de Caracterización

#### Procedimiento Básico de Identificación

1. **Medir la respuesta** del sistema a escalón unitario
2. **Identificar el orden** (¿qué tan oscilatorio es?)
3. **Para 1er orden:** Medir $\tau$ de la curva
4. **Para 2do orden:** Medir $\omega_n$ y $\zeta$ de:
   - Sobrepaso ($M_p$)
   - Frecuencia de oscilación ($\omega_d$)
   - Tiempo de asentamiento ($t_s$)
5. **Validar el modelo** con nuevas entradas

> En MATLAB/Octave se usará **prueba y error iterativo** para ajustar parámetros hasta que el modelo simulado coincida con datos experimentales.

---

## 6. Simulación de Ejemplos en MATLAB

### 🔧 Definición de Función de Transferencia

#### Método 1: Con vectores de coeficientes

```matlab
>> num = 10
>> den = [1 2 10]
>> G = tf(num, den)

Transfer function 'G':
            10
    ---------------
    s^2 + 2*s + 10
```

#### Método 2: Directo con tf()

```matlab
>> G = tf([10], [1 2 10])
```

#### Método 3: Operaciones simbólicas

```matlab
>> s = tf('s')
>> G = 10/(s^2 + 2*s + 10)
```

### 📦 Operaciones con Funciones de Transferencia

```matlab
% Serie
>> G_eq = series(G1, G2)

% Paralelo
>> G_eq = parallel(G1, G2)

% Lazo cerrado (G en directa, H en retroalimentación)
>> G_eq = feedback(G, H)

% Lazo cerrado con suma en lugar de resta
>> G_eq = feedback(G, H, '+')

% Operaciones algebraicas
>> G_total = G1 * G2
>> G_total = G1 + G2
```

### 🔗 Ejemplo Completo: Diagrama Complejo

```matlab
% Definir funciones individuales
>> G1 = tf(10, [1 2 10])
>> G2 = tf(5, [1 5])
>> G3 = tf(1, [1 0])
>> H1 = tf(5, [1 0])

% Conexión compleja
>> G_total = series(feedback(series(G1, G2), H1, '+'), G3)
```

### 📊 Análisis de Respuesta

```matlab
% Respuesta al escalón
>> step(G)

% Respuesta a entrada personalizada
>> t = 0:0.1:10;
>> u = sin(t);
>> y = lsim(G, u, t);
>> plot(t, y)

% Información del sistema
>> pole(G)          % Polos
>> zero(G)          % Ceros
>> damp(G)          % Amortiguamiento
```

## 🎯 Conceptos Clave para Recordar

| Concepto | Definición | Ejemplo |
|----------|-----------|---------|
| **LTI** | Lineal e Invariante en Tiempo | Sistemas con coeficientes constantes |
| **G(s)** | Función de Transferencia = Y(s)/X(s) | G(s) = 10/(s²+2s+10) |
| **Orden** | Máxima potencia de s en denominador | G(s) con s² = orden 2 |
| **Superposición** | y(A+B) = y(A) + y(B) | Propiedad de sistemas lineales |
| **Retroalimentación** | H(s) multiplica la salida | Lazo cerrado: G/(1+GH) |
| **Respuesta al impulso** | Transformada inversa de G(s) | g(t) = ℒ⁻¹{G(s)} |

---