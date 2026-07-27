# PARTE 1: INTRODUCCIÓN A LOS SISTEMAS DE CONTROL

## 1.1 ¿Qué es un sistema?

Un **sistema** es una combinación de componentes que actúan juntos para realizar un objetivo determinado. No se limita a sistemas físicos — puede ser biológico, económico, social, etc.

Todo sistema tiene tres elementos fundamentales:

```
   ENTRADAS ──► [ Componentes internos ] ──► SALIDAS
      (IN)         (procesamiento)             (OUT)
```

**Ejemplos cotidianos:**

|Sistema|Entrada (IN)|Salida (OUT)|
|---|---|---|
|Tostador|Perilla de tostado|Pan tostado|
|A/C|Temperatura deseada + sensor|Temperatura regulada|
|Frenos ABS|Pedal + sensores de velocidad|Presión de frenado sin bloqueo|
|Cajero automático|PIN + selección de servicio|Dinero + comprobante|
|GPS|Ubicación actual + destino|Ruta e instrucciones|

---

## 1.2 ¿Qué significa CONTROLAR un sistema?

**Controlar** = buscar que la variable de salida tenga el comportamiento deseado.

Más específicamente, **control automático (retroalimentado)** significa:

1. **Medir** el valor real de la variable de salida
2. **Compararlo** con el valor deseado
3. **Corregir** la desviación aplicando una acción de control

---

## 1.3 Lazo Abierto vs Lazo Cerrado

### 🔓 Sistema de Lazo Abierto

La salida **NO** se mide ni se retroalimenta. El sistema opera sin saber si logró su objetivo.

```
  Entrada ──► [ Controlador ] ──► [ Planta ] ──► Salida
                                                    │
                                           (nadie la mide)
```

**Ejemplos:**

- Lavadora automática (opera por tiempo, no mide si la ropa quedó limpia)
- Semáforo (opera por tiempo fijo)
- Ventilador (no mide si la habitación llegó a la temperatura deseada)
- Impresora (no verifica si la impresión salió bien)

**✅ Ventajas:**

1. Construcción simple y fácil mantenimiento
2. Más barato que la versión de lazo cerrado
3. Sin problemas de estabilidad
4. Útil cuando la salida es difícil o cara de medir

**❌ Desventajas:**

1. Errores ante perturbaciones externas
2. Requiere recalibración constante para mantener calidad

---

### 🔒 Sistema de Lazo Cerrado (Retroalimentado)

La salida **SÍ** se mide y se compara con la entrada de referencia. La diferencia (error) se usa para corregir el sistema.

```
  Referencia ──►(+)──► [ Controlador ] ──► [ Planta ] ──► Salida
               ▲(-)                                          │
               │                                             │
               └──────────── [ Sensor ] ◄───────────────────┘
```

**Componentes del diagrama de bloques:**

- **Referencia (Desired response):** el valor deseado de la salida
- **Señal de error (Difference signal):** diferencia entre referencia y salida medida
- **Controlador/Compensador (Compensation):** procesa el error y genera la acción de control
- **Planta (Plant):** el sistema físico que se quiere controlar
- **Sensor:** mide la salida real y la regresa al comparador
- **Salida (Response):** el resultado real del sistema

**Ejemplos:**

- Aire acondicionado (mide temperatura real y la compara con la deseada)
- Carrito seguidor de línea (mide posición respecto a la línea y corrige)
- Control de horno eléctrico (termómetro → conversor A/D → controlador → calefactor)

---

## 1.4 Diagrama de Bloques: Control de la Planta

El concepto de **Planta** (Plant) es central en control. La planta es el sistema físico real que queremos controlar (un motor, un horno, un robot, etc.).

### Diagrama completo de lazo cerrado:

```
                    Señal de error
  Referencia  ──►(+)────────────────► [ Compensador ] ──► Entrada a la planta
              ▲(-)                         │
              │                            ▼
              │                       [ PLANTA ]
              │                            │
              │                            ▼
              │                        Salida real
              │                            │
              └──── [ SENSOR ] ◄───────────┘
                    (mide la salida)
```

### ¿Qué hace cada bloque?

|Bloque|Función|
|---|---|
|**Referencia**|El valor que queremos que tenga la salida|
|**Comparador (+/-)**|Calcula el error = referencia − salida medida|
|**Controlador/Compensador**|Decide qué acción tomar basándose en el error|
|**Planta**|El proceso físico real (motor, horno, tanque, etc.)|
|**Sensor**|Mide la salida y la manda de vuelta al comparador|

### Ejemplo práctico — Control de temperatura de un horno:

```
  Temperatura  ──►(+)──► [ Controlador ] ──► [ Relé/Amplificador ] ──► [ Calefactor ]
   deseada      ▲(-)                                                          │
   (entrada      │                                                        [ HORNO ]
  programada)    │                                                             │
                 └──── [ Conversor A/D ] ◄──── [ Termómetro ] ◄──────────────┘
```

---

## 1.5 Teorías de Control

|Teoría|Características|
|---|---|
|**Clásica**|1 entrada, 1 salida. La más usada en este curso.|
|**Moderna**|Múltiples entradas/salidas. Usa variables de estado. Para sistemas complejos.|
|**Robusta**|Para sistemas potencialmente inestables. Matemáticamente muy compleja.|

> En los años 40-50s se popularizaron los controladores **PID**. Ziegler y Nichols establecieron las "reglas de sintonía de Ziegler-Nichols" para ajustarlos.

---

---

# PARTE 2: LA TRANSFORMADA DE LAPLACE

## 2.1 ¿Para qué sirve?

La transformada de Laplace **convierte ecuaciones diferenciales** (difíciles) en **ecuaciones algebraicas** (fáciles de resolver).

```
  Dominio del tiempo f(t)          Dominio de la frecuencia F(s)
  (ecuaciones diferenciales)  ══►  (ecuaciones algebraicas)
         difícil                           fácil ✓
```

---

## 2.2 Definición

Sea f(t) una función del tiempo tal que f(t) = 0 para t < 0, y sea s = σ + jω una variable compleja.

La **Transformada de Laplace** se define como:

$$\mathcal{L}[f(t)] = F(s) = \int_0^\infty f(t), e^{-st}, dt$$

- **F(s)** = transformada de Laplace de f(t) (función en el dominio s)
- **s** = variable compleja (s = σ + jω)

---

## 2.3 Tabla de Transformadas Comunes

|#|f(t)|F(s)|
|---|---|---|
|1|δ(t) — impulso unitario|1|
|2|u(t) — escalón unitario|1/s|
|3|t|1/s²|
|4|tⁿ|n!/s^(n+1)|
|5|e^(at)|1/(s−a)|
|6|e^(−at)|1/(s+a)|
|7|sen(ωt)|ω/(s²+ω²)|
|8|cos(ωt)|s/(s²+ω²)|
|9|tⁿ e^(−at)|n!/(s+a)^(n+1)|
|10|e^(−at) sen(ωt)|ω/((s+a)²+ω²)|
|11|e^(−at) cos(ωt)|(s+a)/((s+a)²+ω²)|

---

## 2.4 Propiedades Importantes

|Propiedad|Fórmula|
|---|---|
|**Linealidad**|ℒ[af(t) ± bg(t)] = aF(s) ± bG(s)|
|**Derivada 1ª**|ℒ[f'(t)] = sF(s) − f(0)|
|**Derivada 2ª**|ℒ[f''(t)] = s²F(s) − sf(0) − f'(0)|
|**Derivada n-ésima**|ℒ[f⁽ⁿ⁾(t)] = sⁿF(s) − sⁿ⁻¹f(0) − ... − f⁽ⁿ⁻¹⁾(0)|
|**Valor final**|lím(t→∞) f(t) = lím(s→0) sF(s)|
|**Valor inicial**|lím(t→0) f(t) = lím(s→∞) sF(s)|

---

## 2.5 Teoremas de Valor Inicial y Final

### Teorema de Valor Final

Permite saber hacia dónde tiende la solución cuando t → ∞, **sin resolver la ecuación diferencial completa**.

$$\lim_{t \to \infty} f(t) = \lim_{s \to 0} sF(s)$$

**Ejemplo:** Si $F(s) = \frac{10}{s(s+1)}$, ¿cuál es f(∞)?

$$\lim_{s \to 0} s \cdot \frac{10}{s(s+1)} = \lim_{s \to 0} \frac{10}{s+1} = \frac{10}{0+1} = 10$$

> **En Wolfram Alpha:** `limit s*(10/(s*(s+1))) as s->0`

### Teorema de Valor Inicial

Permite saber el valor inicial f(0+) sin resolver todo.

$$\lim_{t \to 0^+} f(t) = \lim_{s \to \infty} sF(s)$$

> **En Wolfram Alpha:** `limit s*(1/(s+2)^2) as s->infinity`

---

# PARTE 3: TRANSFORMADA INVERSA Y FRACCIONES PARCIALES

## 3.1 ¿Qué es la Transformada Inversa?

Es el proceso contrario: dado F(s), encontrar f(t).

$$\mathcal{L}^{-1}[F(s)] = f(t)$$

La estrategia es:

1. Si F(s) aparece directo en la tabla → usar la tabla
2. Si NO aparece → descomponer en **fracciones parciales** y luego usar la tabla

---

## 3.2 Fracciones Parciales — Caso 1: Polos Distintos

Si F(s) tiene la forma:

$$F(s) = \frac{B(s)}{(s+p_1)(s+p_2)\cdots(s+p_n)}$$

Se expande como:

$$F(s) = \frac{a_1}{s+p_1} + \frac{a_2}{s+p_2} + \cdots + \frac{a_n}{s+p_n}$$

Cada fracción tiene transformada inversa conocida: $\mathcal{L}^{-1}\left[\frac{a_k}{s+p_k}\right] = a_k e^{-p_k t}$

### Ejemplo resuelto: $F(s) = \frac{5s+2}{(s+1)(s+2)^2}$ — problema B-2-11(b)

**Paso 1 — Identificar la forma:** hay un polo simple en s=−1 y un polo doble en s=−2

**Paso 2 — Plantear la descomposición:**

$$F(s) = \frac{A}{s+1} + \frac{B}{s+2} + \frac{C}{(s+2)^2}$$

**En Wolfram Alpha:**

```
partial fractions (5s+2)/((s+1)*(s+2)^2)
```

---

## 3.3 Fracciones Parciales — Caso 2: Polos Repetidos

Si F(s) tiene un polo de multiplicidad n, como (s+a)ⁿ, se expande así:

$$\frac{B(s)}{(s+a)^n} = \frac{b_1}{s+a} + \frac{b_2}{(s+a)^2} + \cdots + \frac{b_n}{(s+a)^n}$$

**Ejemplo:** $F(s) = \frac{s^2+2s+3}{(s+1)^3}$

$$F(s) = \frac{1}{s+1} + \frac{0}{(s+1)^2} + \frac{2}{(s+1)^3}$$

Usando la tabla (transformada #9: $t^n e^{-at}$):

$$f(t) = e^{-t} + 2 \cdot \frac{t^2}{2!} e^{-t} = e^{-t} + t^2 e^{-t} = e^{-t}(1 + t^2)$$

---

## 3.4 Usando Wolfram Alpha para Fracciones Parciales e Inversa

### Fracciones parciales:

```
partial fractions (s+1)/(s*(s^2+s+1))
```

### Transformada inversa directa:

```
inverse Laplace transform of (s+1)/(s*(s^2+s+1))
```

### Transformada inversa con polos repetidos:

```
inverse Laplace transform of (s^2+2s+3)/(s+1)^3
```

### Transformada directa:

```
Laplace transform of e^(-0.4t)*cos(12t)
```

```
Laplace transform of sin(4t + pi/3)
```

---

---

# PARTE 4: RESOLUCIÓN DE ECUACIONES DIFERENCIALES CON LAPLACE

## 4.1 Método General (2 pasos)

### Paso 1: Transformar al dominio s

Aplica ℒ a **cada término** de la ecuación diferencial usando las propiedades de derivadas y sustituye las condiciones iniciales.

### Paso 2: Transformada inversa

Despeja X(s), descompón en fracciones parciales si es necesario, y aplica ℒ⁻¹ usando la tabla.

---

## 4.2 Ejemplo Detallado 1 — Sin forzamiento

**Problema:** Encontrar x(t) dada: $$x'' + 3x' + 2x = 0, \quad x(0) = a, \quad x'(0) = b$$

### Paso 1: Aplicar ℒ a cada término

Usando las propiedades de derivadas:

$$\mathcal{L}[x''] = s^2X(s) - sx(0) - x'(0) = s^2X(s) - sa - b$$

$$\mathcal{L}[3x'] = 3[sX(s) - x(0)] = 3sX(s) - 3a$$

$$\mathcal{L}[2x] = 2X(s)$$

Sumando todo = 0:

$$s^2X(s) - sa - b + 3sX(s) - 3a + 2X(s) = 0$$

### Paso 2: Agrupar términos con X(s)

$$(s^2 + 3s + 2)X(s) - sa - b - 3a = 0$$

$$(s^2 + 3s + 2)X(s) = sa + b + 3a$$

### Paso 3: Despejar X(s)

$$X(s) = \frac{sa + b + 3a}{s^2 + 3s + 2} = \frac{sa + b + 3a}{(s+1)(s+2)}$$

### Paso 4: Fracciones parciales

$$X(s) = \frac{A}{s+1} + \frac{B}{s+2}$$

Multiplicando por (s+1) y evaluando en s=−1: $$A = \frac{(-1)a + b + 3a}{(-1+2)} = \frac{2a + b}{1} = 2a + b$$

Multiplicando por (s+2) y evaluando en s=−2: $$B = \frac{(-2)a + b + 3a}{(-2+1)} = \frac{a + b}{-1} = -(a + b)$$

### Paso 5: Transformada inversa

$$x(t) = (2a+b)e^{-t} - (a+b)e^{-2t}$$

> **Verificación en Wolfram Alpha:**
> 
> ```
> inverse Laplace transform of (s*a + b + 3*a)/((s+1)*(s+2))
> ```
> 
> O para resolver toda la ED directamente:
> 
> ```
> DSolve[x''[t] + 3*x'[t] + 2*x[t] == 0, x[0]==a, x'[0]==b, x[t], t]
> ```

---

## 4.3 Ejemplo Detallado 2 — Problema B-2-13

**Problema:** Resolver: $$2\ddot{x} + 7\dot{x} + 3x = 0, \quad x(0) = 3, \quad \dot{x}(0) = 0$$

### Paso 1: Aplicar ℒ

$$2[s^2X(s) - 3s - 0] + 7[sX(s) - 3] + 3X(s) = 0$$

$$2s^2X(s) - 6s + 7sX(s) - 21 + 3X(s) = 0$$

$$(2s^2 + 7s + 3)X(s) = 6s + 21$$

### Paso 2: Despejar X(s)

$$X(s) = \frac{6s + 21}{2s^2 + 7s + 3}$$

### Paso 3: Factorizar el denominador

$$2s^2 + 7s + 3 = (2s + 1)(s + 3) = 2(s + \tfrac{1}{2})(s + 3)$$

$$X(s) = \frac{6s + 21}{(2s+1)(s+3)}$$

### Paso 4: Fracciones parciales

$$X(s) = \frac{A}{s+\frac{1}{2}} + \frac{B}{s+3}$$

> **En Wolfram Alpha:**
> 
> ```
> partial fractions (6s+21)/((2s+1)*(s+3))
> ```
> 
> Luego:
> 
> ```
> inverse Laplace transform of (6s+21)/((2s+1)*(s+3))
> ```

---

## 4.4 Ejemplo Detallado 3 — Con función forzadora delta (B-2-14)

**Problema:** Resolver: $$\dot{x} + 2x = \delta(t), \quad x(0^-) = 0$$

Donde δ(t) es el **impulso unitario** (función delta de Dirac), cuya transformada es ℒ[δ(t)] = 1.

### Paso 1: Aplicar ℒ

$$sX(s) - 0 + 2X(s) = 1$$

$$(s + 2)X(s) = 1$$

### Paso 2: Despejar X(s)

$$X(s) = \frac{1}{s+2}$$

### Paso 3: Transformada inversa (directo de la tabla, #6)

$$x(t) = e^{-2t}$$

---

## 4.5 Ejemplo Detallado 4 — Ecuación estándar de 2º orden (B-2-15)

**Problema:** Resolver el sistema de segundo orden estándar: $$\ddot{x} + 2\zeta\omega_n\dot{x} + \omega_n^2 x = 0, \quad x(0) = a, \quad \dot{x}(0) = b$$

Esta es la **ecuación canónica de sistemas de segundo orden** en control. Los parámetros son:

- **ζ (zeta):** coeficiente de amortiguamiento
- **ωₙ:** frecuencia natural no amortiguada

### Paso 1: Aplicar ℒ

$$[s^2X(s) - sa - b] + 2\zeta\omega_n[sX(s) - a] + \omega_n^2 X(s) = 0$$

$$(s^2 + 2\zeta\omega_n s + \omega_n^2)X(s) = sa + b + 2\zeta\omega_n a$$

$$X(s) = \frac{sa + b + 2\zeta\omega_n a}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$

### Paso 2: La solución depende del valor de ζ

|Condición|Tipo|Comportamiento|
|---|---|---|
|ζ > 1|Sobreamortiguado|Decae sin oscilar|
|ζ = 1|Críticamente amortiguado|Decae más rápido posible sin oscilar|
|0 < ζ < 1|Subamortiguado|Oscila y decae|
|ζ = 0|No amortiguado|Oscila indefinidamente|

> **En Wolfram Alpha:**
> 
> ```
> DSolve[x''[t] + 2*z*wn*x'[t] + wn^2*x[t] == 0, x[0]==a, x'[0]==b, x[t], t]
> ```

---

## 4.6 Ejemplo Detallado 5 — Con seno forzador (B-2-16)

**Problema:** Resolver: $$\dot{x} + ax = A\sin(\omega t), \quad x(0) = b$$

Usando ℒ[A sin(ωt)] = Aω/(s²+ω²)

### Paso 1: Aplicar ℒ

$$sX(s) - b + aX(s) = \frac{A\omega}{s^2 + \omega^2}$$

$$(s + a)X(s) = b + \frac{A\omega}{s^2 + \omega^2}$$

### Paso 2: Despejar X(s)

$$X(s) = \frac{b}{s+a} + \frac{A\omega}{(s+a)(s^2+\omega^2)}$$

### Paso 3: Fracciones parciales del segundo término

$$\frac{A\omega}{(s+a)(s^2+\omega^2)} = \frac{C}{s+a} + \frac{Ds + E}{s^2+\omega^2}$$

> **En Wolfram Alpha (todo de una vez):**
> 
> ```
> inverse Laplace transform of b/(s+a) + (A*w)/((s+a)*(s^2+w^2))
> ```

---

---

# PARTE 5: GUÍA RÁPIDA DE WOLFRAM ALPHA

## 5.1 Comandos para Transformada de Laplace

|Qué quieres hacer|Comando en Wolfram Alpha|
|---|---|
|Transformada de f(t)|`Laplace transform of e^(-0.4t)*cos(12t)`|
|Transformada de seno con fase|`Laplace transform of sin(4t + pi/3)`|
|Transformada inversa|`inverse Laplace transform of (s+1)/(s*(s^2+s+1))`|
|Fracciones parciales|`partial fractions (5s+2)/((s+1)*(s+2)^2)`|
|Valor final|`limit s*(10/(s*(s+1))) as s->0`|
|Valor inicial|`limit s*(1/(s+2)^2) as s->infinity`|

## 5.2 Comandos para Ecuaciones Diferenciales

|Qué quieres hacer|Comando en Wolfram Alpha|
|---|---|
|Resolver una ED|`DSolve[x''[t] + 3x'[t] + 2x[t] == 0, x[0]==a, x'[0]==b, x[t], t]`|
|Resolver ED con condiciones numéricas|`DSolve[2x''[t] + 7x'[t] + 3x[t] == 0, x[0]==3, x'[0]==0, x[t], t]`|
|Resolver ED con forzamiento|`DSolve[x'[t] + a*x[t] == A*Sin[w*t], x[0]==b, x[t], t]`|
|Graficar la solución|`Plot[e^(-t) - e^(-2t), {t, 0, 5}]`|


---

## Tarea 2 — Revisión 23 de febrero (Transformada de Laplace)

**B-2-1(a):** $f_1(t) = e^{-0.4t}\cos(12t)$ para t≥0 → usar tabla #11: $e^{-at}\cos(\omega t)$

**B-2-1(b):** $f_2(t) = \sin\left(4t + \frac{\pi}{3}\right)$ para t≥0 → expandir con identidad trigonométrica primero

**B-2-5:** Transformada de la función gráfica (rampa + escalón)

**B-2-8:** Valor final de $F(s) = \frac{10}{s(s+1)}$ → resultado = 10

**B-2-9:** Valores inicial y final de $F(s) = \frac{1}{(s+2)^2}$

---

## ⚡ Fórmulas Clave para el Examen

$$\mathcal{L}[f''(t)] = s^2F(s) - sf(0) - f'(0)$$

$$\mathcal{L}[f'(t)] = sF(s) - f(0)$$

$$\text{Valor final: } \lim_{t\to\infty} f(t) = \lim_{s\to 0} sF(s)$$

$$\text{Valor inicial: } \lim_{t\to 0} f(t) = \lim_{s\to\infty} sF(s)$$

$$\mathcal{L}[e^{-at}\cos(\omega t)] = \frac{s+a}{(s+a)^2+\omega^2}$$

$$\mathcal{L}[e^{-at}\sin(\omega t)] = \frac{\omega}{(s+a)^2+\omega^2}$$

---

_Guía elaborada con base en las notas de clase — Sistemas de Control_

# Cómo resolver toda la tarea con Wolfram Alpha

---

## Transformadas de Laplace (directas)

Para calcular L{f(t)}:

```
laplace transform of e^(-0.4t)*cos(12t)
laplace transform of sin(4t + pi/3)
```

---

## Transformadas inversas de Laplace

Para calcular L⁻¹{F(s)}:

```
inverse laplace transform of 10/(s(s+1))
inverse laplace transform of (s^3 + 5s^2 + 9s + 7)/((s+1)(s+2))
inverse laplace transform of (2s+12)/(s^2+2s+5)
inverse laplace transform of (s+1)/(s*(s^2+s+1))
inverse laplace transform of (6s+3)/s^2
inverse laplace transform of (5s+2)/((s+1)(s+2)^2)
inverse laplace transform of 1/(s^2*(s^2+w^2))
```

---

## Teorema del Valor Final (B-2-8)

Wolfram no tiene un comando directo, pero puedes verificarlo así:

```
limit of s * 10/(s*(s+1)) as s->0
```

---

## Fracciones Parciales

Si quieres ver el desarrollo paso a paso:

```
partial fractions 10/(s*(s+1))
partial fractions (5s+2)/((s+1)(s+2)^2)
partial fractions 1/(s^2*(s^2+w^2))
```

---

## Ecuaciones Diferenciales — Proceso manual por Laplace

Wolfram Alpha **no aplica directamente la transformada de Laplace con condiciones iniciales** como lo hacemos a mano. Si metes la EDO directo, él la resuelve por su propio método y el resultado puede verse diferente (aunque sea equivalente). El proceso correcto paso a paso es:

### Paso 1 — Transformar la EDO a dominio s

Usas las reglas:

- L{y'} = sY(s) - y(0)
- L{y''} = s²Y(s) - s·y(0) - y'(0)

Sustituyes las condiciones iniciales **a mano** y obtienes una ecuación algebraica en Y(s).

**Ejemplo B-2-13:** `2y'' + 7y' + 3y = 0`, `y(0)=3`, `y'(0)=0`

Resulta en:

```
Y(s) = (6s + 21) / (2s^2 + 7s + 3)
```

### Paso 2 — Simplificar con Wolfram

Ya con Y(s) formada, pides fracciones parciales:

```
partial fractions (6s + 21) / (2s^2 + 7s + 3)
```

### Paso 3 — Transformada inversa

Con las fracciones ya separadas, aplicas la inversa:

```
inverse laplace transform of (6s + 21) / (2s^2 + 7s + 3)
```

---

### Comandos para cada EDO de la tarea

|Ejercicio|Y(s) que metes a Wolfram|
|---|---|
|B-2-13|`inverse laplace transform of (6s+21)/(2s^2+7s+3)`|
|B-2-14|`inverse laplace transform of 1/(s+2)`|
|B-2-15|`inverse laplace transform of (a*s + b + 2*zeta*w*a)/((s+zeta*w)^2 + w^2*(1-zeta^2))`|
|B-2-16|`inverse laplace transform of b/(s+a) + (A*w)/((s+a)*(s^2+w^2))`|

> Para B-2-15 y B-2-16 Wolfram puede no resolver bien con constantes simbólicas (a, b, zeta, w). En ese caso es mejor sustituir valores numéricos de ejemplo para verificar, y dejar el desarrollo simbólico a mano.

---

## Fracciones parciales paso a paso

Para todos los ejercicios donde necesitas ver el desarrollo:

```
partial fractions (s+1)/(s*(s^2+s+1))
partial fractions (s^3+5s^2+9s+7)/((s+1)*(s+2))
partial fractions 1/(s^2*(s^2+w^2))
```

---

## Tips — Símbolos en Wolfram Alpha

|Símbolo matemático|Cómo escribirlo|
|---|---|
|δ(t) impulso|`DiracDelta(t)`|
|u(t) escalón|`HeavisideTheta(t)`|
|ω|`w` o `omega`|
|ζ|`zeta`|
|e^{-at}|`e^(-a*t)`|
|s²|`s^2`|
