# Unidad I: Conceptos y Mediciones

Resumen de: *Sistemas de instrumentación · Conceptos estadísticos del proceso de medida y análisis de errores · Caracterización de sistemas instrumentales*

---

## 1. Sistemas de instrumentación

### ¿Qué es la instrumentación?
Tecnología que estudia los **sensores**, el **acondicionamiento** y el **procesamiento** de la información proveniente de variables físicas y químicas, para monitorear y controlar procesos mediante dispositivos y tecnologías electrónicas.

> Finalidad: medir magnitudes físicas del entorno, procesar la información y presentarla a un sistema de control u operador.

### Elementos de un sistema de instrumentación

![[Instrumentacion Electronica U1 Elementos del sistema-20260824122814.png]]

| Elemento | Función |
|---|---|
| **Transductor** | Convierte una magnitud física (temperatura, posición, fuerza, presión…) en una magnitud eléctrica (V, I o impedancia). Incluye al **sensor** (elemento sensible primario) y al **transductor** propiamente (conversión energética a señal eléctrica). |
| **Acondicionador de señal** | Convierte la salida del transductor en una señal eléctrica fácilmente medible (V, I o frecuencia). Razones para acondicionar: adaptar el tipo de señal, mejorar la relación señal-ruido (amplificar + filtrar), y linealizar respuestas no lineales. |
| **Procesado** | Transformaciones (lineales, no lineales, combinación de señales, procesado digital) para extraer la información buscada. |
| **Presentación** | Entrega la información al operador: indicadores de aguja/papel/CRT (tradicional) o displays alfanuméricos y terminales gráficos por computador (actual). |
| **Sistema de control** | Cierra el lazo, actuando sobre las entradas/proceso a partir de lo procesado. |

### Características de la instrumentación electrónica

![[Instrumentacion Electronica U1 Clasificacion sistemas de medida-20260824122814.png]]

- **Instrumentos de propósito general**: multímetros, puentes de medida, fuentes de alimentación, osciloscopios, analizadores de espectro. Caja con panel frontal de botones/diales — rígidos para nuevas aplicaciones.
- **Sistemas de adquisición de datos (DAQ)**: capturan información de un proceso/planta automáticamente. Configuraciones típicas:
  - PC + tarjetas de adquisición de datos.
  - Instrumentos de adquisición autónomos conectables a PC.
  - Instrumentación modular.
- **Instrumentos virtuales**: la funcionalidad la define el **software**, no el fabricante. Combinan hardware de adquisición + software de procesamiento (LabVIEW y similares). Simulan el panel frontal de un instrumento real, accediendo a tarjetas DAQ o instrumentos vía GPIB, VXI, USB, RS-232, Ethernet. Ventaja clave: **flexibilidad**.
- Aplicaciones industriales: pesaje industrial, instrumentación geotécnica, sector energético.

---

## 2. Conceptos estadísticos del proceso de medida y análisis de errores

### Valor medido vs. valor real (verdadero)
- **Valor medido**: lo que indica el instrumento.
- **Valor real/verdadero**: el que se obtendría con un método que los expertos consideran suficientemente exacto.

### Error absoluto, relativo y a fondo de escala

$$error = Valor\ leído - Valor\ ideal$$

$$e_{absoluto} = Valor\ de\ lectura - Valor\ verdadero$$

$$\%e_{relativo} = \frac{e_{absoluto}}{Valor\ real}\times100 \qquad \%e_{relativo\,FSO} = \frac{e_{absoluto}}{Valor\ de\ FSO}\times100$$

FSO = fondo de escala de salida (rango máximo que puede medir el instrumento).

### Propagación de errores
En instrumentación casi nunca se mide directamente la cantidad de interés: se calcula a partir de otras variables medidas, cada una con su propia incertidumbre. Si $f = f(x_1, x_2, …, x_n)$ y cada $x_i$ tiene incertidumbre $\Delta x_i$:

**Caso general (peor caso, expansión de Taylor a primer orden):**
$$\Delta f \approx \left|\frac{\partial f}{\partial x_1}\right|\Delta x_1 + \left|\frac{\partial f}{\partial x_2}\right|\Delta x_2 + \dots + \left|\frac{\partial f}{\partial x_n}\right|\Delta x_n$$

Cuando los errores son independientes (caso habitual), es más realista la **combinación en cuadratura**: $\Delta f \approx \sqrt{\sum_i \left(\frac{\partial f}{\partial x_i}\Delta x_i\right)^2}$

**Casos particulares útiles:**

| Operación | Regla (peor caso) |
|---|---|
| Suma/resta: $f = x_1 \pm x_2$ | $\Delta f \approx \Delta x_1 + \Delta x_2$ (se suman errores absolutos) |
| Producto/cociente: $f = x_1 x_2$ o $x_1/x_2$ | $\dfrac{\Delta f}{\lvert f\rvert} \approx \dfrac{\Delta x_1}{\lvert x_1\rvert} + \dfrac{\Delta x_2}{\lvert x_2\rvert}$ (se suman errores relativos) |
| Potencia: $f = x^n$ | $\dfrac{\Delta f}{\lvert f\rvert} \approx \lvert n\rvert \dfrac{\Delta x}{\lvert x\rvert}$ (el exponente amplifica el error relativo) |

Error relativo porcentual a reportar: $\varepsilon_f = \dfrac{\Delta f}{\lvert f\rvert}\times100\%$

### Error grueso, sistemático y aleatorio

| Característica | Error grueso | Error sistemático | Error aleatorio |
|---|---|---|---|
| Origen | Humano / procedimiento | Instrumento / calibración | Ruido / interferencia física |
| Patrón | Ninguno (esporádico) | Consistente, mismo signo | Estadístico (aleatorio) |
| ¿Predecible? | No | Sí | No individualmente, sí estadísticamente |
| Tratamiento | Detectar y descartar | Calibrar y corregir | Promediar / filtrar / apantallar |
| Herramienta típica | Criterio 3σ, Chauvenet | Curva de calibración | Desviación estándar, SNR |

**Error grueso**: equivocación humana (lectura de escala incorrecta, polaridad invertida, mala transcripción, falso contacto). No se corrige matemáticamente: se detecta y descarta la lectura.
- Regla empírica **3σ**: si $|x_i - \bar{x}| > 3\sigma$, el dato es sospechoso.
- **Criterio de Chauvenet**: descarta el dato si la probabilidad de esa desviación por azar es menor que $1/2n$.

**Error sistemático**: se repite con la misma magnitud y signo (offset/cero, calibración, no linealidad conocida, efectos ambientales constantes, carga del instrumento sobre el circuito). Sí se corrige:
- Calibración contra patrón de referencia.
- Sustracción del offset conocido: $x_{corregido} = x_{medido} - error\ sistemático\ conocido$.
- Linealización por software/firmware.

**Error aleatorio (ruido e interferencia)**: fluctuaciones impredecibles individualmente pero caracterizables estadísticamente (media, desviación estándar).
- *Ruido intrínseco*: térmico (Johnson–Nyquist) $V_n = \sqrt{4kTRB}$; de cuantificación en ADC (RMS $q/\sqrt{12}$, con $SNR_{dB} \approx 6.02N + 1.76$); shot noise; flicker (1/f).
- *Interferencia externa*: hum de línea (50/60 Hz), EMI, lazos de tierra, diafonía (crosstalk).
- Tratamiento: promediar $n$ muestras (el ruido se reduce con $1/\sqrt{n}$), filtrado (pasa-bajas, notch), apantallamiento/cableado trenzado/tierra única.
- Relación señal-ruido: $SNR_{dB} = 20\log_{10}\dfrac{V_{señal}}{V_{ruido}}$

### Exactitud, veracidad, precisión, repetitividad, reproducibilidad

No son sinónimos, aunque coloquialmente se confunden:

- **Veracidad (trueness)**: concordancia entre el promedio de muchas mediciones y el valor de referencia. Relacionada con el **error sistemático**. Sesgo: $bias = \bar{x} - x_{verdadero}$.
- **Precisión**: concordancia entre mediciones repetidas entre sí, sin importar si están cerca del valor real. Relacionada con el **error aleatorio**. Se cuantifica con $s$ o el coeficiente de variación $CV\% = \frac{s}{\bar{x}}\times100$.
- **Exactitud (accuracy)**: combina veracidad + precisión (VIM 2012). Exactitud alta ⟺ veracidad alta ∧ precisión alta.
- **Repetitividad**: precisión bajo mismas condiciones (mismo operador, instrumento, lugar, tiempo corto). Es la mejor precisión alcanzable. $s_r$ = desviación estándar de repetitividad; límite de repetitividad (ISO 5725): $r = 2.8\,s_r$.
- **Reproducibilidad**: precisión cambiando deliberadamente condiciones (otro operador/instrumento/laboratorio/momento). $s_R \geq s_r$; límite de reproducibilidad $R = 2.8\,s_R$.

| Concepto | ¿Qué compara? | ¿Qué error caracteriza? | Condiciones |
|---|---|---|---|
| Veracidad | Media vs. valor verdadero | Sistemático | — |
| Precisión | Mediciones entre sí | Aleatorio | Cualquier condición repetida |
| Exactitud | Valor medido vs. valor verdadero (combinado) | Sistemático + aleatorio | — |
| Repetitividad | Mediciones entre sí | Aleatorio (mínimo posible) | Mismo operador/instrumento/lugar, tiempo corto |
| Reproducibilidad | Mediciones entre sí | Aleatorio + variabilidad entre condiciones | Operador/instrumento/lugar/tiempo variables |

---

## 3. Caracterización de sistemas instrumentales

Caracterización **estática**: comportamiento en equilibrio (entrada constante). Estas propiedades aparecen casi siempre en cualquier datasheet.

- **Ancho de banda (BW)**: rango de frecuencias donde la respuesta se mantiene dentro de una tolerancia (típ. −3 dB). $BW = f_H - f_L$.
- **Rango de medida (span)**: intervalo $[x_{min}, x_{max}]$ que el instrumento mide cumpliendo su exactitud especificada.
- **Fondo de escala (FS/span)**: $FS = x_{max} - x_{min}$; en salida, $FSO = y_{max} - y_{min}$. La mayoría de los errores se especifican como **%FS**, no como % de la lectura.
- **Curva de transferencia estática (curva de calibración)**: relación $y = f(x)$ obtenida experimentalmente; es la "huella digital" del instrumento — de ella derivan las demás características.
- **Linealidad / error de no linealidad**: qué tan cerca está la curva real de una recta de referencia (independiente, terminal o mínimos cuadrados). $e_{NL}\% = \dfrac{\max|y_{real}(x) - y_{recta}(x)|}{FS}\times100$
- **Sensibilidad**: pendiente de la curva de transferencia, $S = \dfrac{dy}{dx}\Big|_{x_0}$. Constante si el instrumento es lineal.
- **Ganancia**: cuando entrada y salida comparten unidades, $G = y/x$ (o $G_{dB} = 20\log_{10}(y/x)$).
- **Umbral (threshold)**: mínimo cambio de entrada **desde cero** que produce un cambio detectable en la salida.
- **Resolución**: mínimo incremento de entrada perceptible en cualquier punto del rango; en ADC de $N$ bits, $Resolución = FS/2^N$.
- **Offset (desviación de cero)**: valor de salida cuando la entrada es exactamente cero (idealmente 0; toda desviación es error sistemático).
- **Zona muerta**: rango de entrada, en cualquier punto (no solo el origen), sin cambio detectable en la salida — típico al invertir el sentido de variación (fricción/histéresis mecánica).
- **Estabilidad / deriva (drift)**: capacidad de conservar la calibración en el tiempo/ante cambios ambientales. $Deriva = \%FS/°C$ o $\%FS/año$.
- **Histéresis**: diferencia máxima en la salida para un mismo valor de entrada según se llegue subiendo o bajando. $e_H\% = \dfrac{\max|y_{subida}(x) - y_{bajada}(x)|}{FS}\times100$
- **Saturación**: región donde el instrumento deja de responder proporcionalmente; marca el límite superior real de operación.

---

## Notas de examen / puntos clave
- Distinguir siempre **error absoluto** (unidades de la magnitud) de **error relativo** (%) y de **%FSO** — los datasheets casi siempre dan %FS.
- En propagación de errores: sumas/restas → se suman errores **absolutos**; productos/cocientes → se suman errores **relativos**; potencias → el error relativo se multiplica por el exponente.
- Precisión ≠ Veracidad ≠ Exactitud: un instrumento puede ser muy preciso y poco veraz (sesgado) a la vez.
- Repetitividad es el "mejor caso" de precisión; reproducibilidad siempre es ≥ que la repetitividad porque suma más fuentes de variabilidad.
- Error grueso se **descarta**, error sistemático se **corrige/calibra**, error aleatorio se **reduce estadísticamente** (nunca se elimina un dato individual por ruido).
