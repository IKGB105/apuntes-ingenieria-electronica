# Dispositivos Electrónicos Básicos

Resumen de: *Física de semiconductores y el diodo · Circuitos con diodos (rectificadores, sujetadores, Zener) · Transistor bipolar (BJT) · JFET y MOSFET*

Fuentes: diapositivas/cuaderno de clase "Dispositivos Electrónicos Básicos .pdf" (42 págs., contenido escrito a mano con ejercicios resueltos) y nota previa de materiales semiconductores. El cuaderno "CamScanner 09-24-2025 18.58.pdf" resultó ser en su mayoría **tarea/ejercicios duplicados** de las mismas páginas de este PDF (ver nota al final).

---

## 1. Materiales y física de semiconductores

> Contenido íntegro de la nota original `8.12.25 Materiales.md` (conductores, aislantes, semiconductores, teoría de bandas, semiconductor intrínseco/extrínseco, polarización directa/inversa, el diodo, ecuación de Shockley, modelos del diodo). Se conserva como nota independiente y se transcluye aquí para tener el temario completo en un solo lugar — no se duplicó el texto.

![[8.12.25  Materiales.md]]

---

## 2. Circuitos rectificadores

Un rectificador convierte una señal de CA (senoidal) en una señal unidireccional (pulsante) usando diodos. Se analizan aquí los tres tipos principales vistos en clase.

### 2.1 Rectificador de media onda

Un solo diodo en serie con la carga: solo conduce durante el semiciclo en que el diodo queda polarizado directamente; el otro semiciclo se recorta a 0.

Para $v(t) = V_p\,\text{sen}(\omega t)$, el valor promedio (CD) de la salida rectificada de media onda es:

$$V_0 = \frac{1}{2\pi}\int_0^{\pi} V_p\,\text{sen}(\theta)\,d\theta = \frac{V_p}{\pi} = 0.318\,V_p$$

**Ejemplo de clase:** $v(t) = 15\,\text{sen}(200\pi t)\,V$ (con $\omega = 200\pi \Rightarrow f = 100$ Hz), rectificado con un diodo hacia una resistencia de $100\,\Omega$. Restando la caída del diodo, el pico efectivo fue $V_p' = 14.3\,V$:

$$V_0 = 0.318\,(14.3\,V) = 4.57\,V \qquad I = \frac{V_0}{R} = \frac{4.57}{100} = 45.76\,mA$$
$$P = (4.57\,V)(45.76\,mA) \approx 208\,mW$$

### 2.2 Rectificador de onda completa (medio puente / con derivación central)

Usa transformador con **derivación central (center-tap)** y 2 diodos ($D_1$, $D_2$), cada uno conduciendo en un semiciclo alterno, de forma que la carga recibe corriente en ambos semiciclos.

$$V_0 = \frac{1}{\pi}\int_0^{\pi} V_p\,\text{sen}(\theta)\,d\theta = \frac{2V_p}{\pi} = 0.636\,V_p$$

Con caída de diodo: $V_0 = \dfrac{V_p - 0.7}{2}$ (considerando que cada rama entrega solo la mitad del voltaje del secundario completo).

### 2.3 Rectificador de puente completo (Graetz)

4 diodos en configuración de puente; no requiere derivación central. En cada semiciclo conducen 2 diodos opuestos (D₁-D₄ o D₂-D₃) mientras los otros dos quedan en inversa, entregando corriente a la carga en ambos semiciclos.

![[Dispositivos Electronicos Basicos Rectificador Puente Completo-20260824213222.png]]

$$V_0 = \frac{2V_p}{\pi} = 0.636\,V_p$$

En el puente completo caen **2 diodos en serie** por semiciclo, por lo que el voltaje pico en la carga es $V_p - 2(0.7\,V) = V_p - 1.4\,V$ (marcado como $V_{max}-1.4$ en las formas de onda).

### 2.4 Filtro capacitivo y rizado

Al añadir un capacitor de filtro en paralelo con la carga, el capacitor se carga al pico y se descarga lentamente entre picos de rectificación, reduciendo el rizado (ripple).

$$V_{cd} = \frac{V_{max}+V_{min}}{2} \qquad V_{max} = V_{rms}\sqrt{2}$$

$$C_{rizado} = \frac{I_{cd}}{4f\,(V_{max}-V_{cd})} \qquad V_{rizado(RMS)} = \frac{I_{cd}}{4\sqrt{3}\,f\,C}$$

$$\text{Factor de rizado } (\%) = \frac{V_{r(RMS)}}{V_{cd}}\times 100$$

> Frecuencia efectiva de rizado: **120 Hz** en un rectificador de onda completa alimentado a 60 Hz (la rectificación duplica la frecuencia); en media onda se mantiene en 60 Hz.

---

## 3. Sujetadores (clampers)

Un sujetador (clamper) desplaza el nivel de CD de una señal sin alterar su forma, usando un capacitor en serie y un diodo en paralelo con la salida.

**Condición de diseño:** para que el capacitor se comporte como una fuente de voltaje casi constante durante un ciclo de señal:

$$RC \gg \frac{10}{f_{señal}}$$

Si se cumple esta condición, el capacitor puede tratarse como una **fuente de voltaje** (ya cargado a su valor pico) durante el análisis del circuito para ese instante.

**Ejemplo (sujetador negativo):** entrada senoidal de 10 V pico-pico, diodo de Si. La salida queda sujeta de forma que su parte superior toca aproximadamente 0.7 V (cae la mitad negativa hasta $-9.3\,V$ aprox.), desplazando toda la forma de onda hacia abajo.

---

## 4. Diodo Zener

El diodo Zener se opera intencionalmente en la región de **ruptura inversa** (avalancha/Zener) para mantener un voltaje de salida constante ($V_Z$) independiente de variaciones de la fuente o la carga, siempre que la corriente se mantenga dentro del rango permitido por el fabricante.

### 4.1 Curva característica
- Zona de polarización directa: se comporta como diodo normal ($\approx 0.7\,V$ en Si).
- Zona de ruptura inversa (zona Zener): el voltaje se mantiene prácticamente constante en $V_Z$ mientras la corriente varía dentro del rango nominal.

### 4.2 Análisis de un regulador Zener (ejemplo resuelto)

Circuito: fuente de 10 V, resistencia serie de $100\,\Omega$, Zener de $V_Z = 3.3\,V$, carga de $500\,\Omega$.

$$I_1 = \frac{V_Z - V_{fuente}}{R_{serie}} = \frac{3.3-10}{100} = -6.7\,mA \qquad I_3 = \frac{V_Z}{R_L}=\frac{3.3}{500}$$
$$I_2 (\text{corriente por el Zener}) \approx 6.04\,mA \qquad P_Z = V_Z \cdot I_Z = (3.3)(6.04\,mA)\approx 20\,mW$$

### 4.3 Rango de operación / diseño de $R_x$

Para que el Zener regule correctamente, la corriente debe mantenerse entre un mínimo (para permanecer en la zona de ruptura) y un máximo (limitado por $P_{max}$ del dispositivo). De un ejercicio de tarea, despejando el rango de $R$ que mantiene al Zener en su zona de regulación:

$$6.5\,V < V < 16.5\,V \qquad (\text{rango de la fuente que aún regula correctamente})$$

$$P_{max} = V_Z \cdot I_{Z,max} \qquad R_{min} = \frac{V_{in,max}-V_Z}{I_{Z,max}}$$

---

## 5. Notas de tarea / ejercicios adicionales sobre diodos

Los apuntes incluyen numerosos ejercicios resueltos con la misma metodología: **equivalente de Thévenin del circuito**, verificar si $V_{Th} > 0.7\,V$ (Si) o $> 0.3\,V$ (Ge) para saber si el diodo conduce, y resolver corriente/voltaje con KVL. Se resolvieron circuitos con:
- Diodos en serie y en paralelo (algunos "no conducen" según el análisis de Thévenin).
- Configuraciones con dos fuentes y un diodo intermedio (verificación de polaridad).
- Recortadores (clippers) con combinaciones de diodo + resistencia + fuente de referencia.
- Compuertas lógicas de diodos (AND/OR con diodos y resistencia de pull-up/pull-down).

*(El archivo "CamScanner 09-24-2025 18.58.pdf" contiene esencialmente estos mismos ejercicios — ver nota al final del documento.)*

---

## 6. Transistor de unión bipolar (BJT)

### 6.1 Estructura y símbolos

El BJT es un dispositivo de 3 capas semiconductoras (dos uniones PN) con tres terminales: **Base (B)**, **Colector (C)** y **Emisor (E)**. Existen dos configuraciones según el orden de las capas:

- **NPN**: capas N-P-N. Corriente convencional entra por el colector y la base, sale por el emisor.
- **PNP**: capas P-N-P. Corriente convencional entra por el emisor, sale por base y colector.

![[Dispositivos Electronicos Basicos Estructura BJT-20260824213223.png]]

| Terminal | Función | Nivel de dopado (contaminación) |
|---|---|---|
| Base (B) | Controla/ajusta la corriente que circula entre C y E | Pobre (bajo) |
| Colector (C) | Recibe la mayor parte de la corriente | Media |
| Emisor (E) | Inyecta los portadores mayoritarios | Alta |

> La contaminación (dopado) es igual en ambos materiales de una unión, solo cambia el tipo de portador mayoritario.

### 6.2 Corrientes y ganancia

$$I_E = I_B + I_C$$

$$\beta = h_{FE} = \frac{I_C}{I_B} \qquad\Rightarrow\qquad I_C = \beta\,I_B$$

La corriente de base sigue una relación tipo diodo (ecuación de Shockley) respecto a $V_{BE}$:

$$I_B \propto I_0\left(e^{\,\eta\frac{V_{BE}}{V_T}}-1\right) \qquad I_E = I_{0E}\left(e^{\,\eta\frac{V_{BE}}{V_T}}-1\right)$$

Condición de operación activa típica: $V_{CE} > V_{BE}$.

### 6.3 Regiones de operación

| Región | Condición | Uso |
|---|---|---|
| **Corte** | $I_B \approx 0$, ambas uniones en inversa | Transistor "abierto" (switch OFF) |
| **Activa** | Unión B-E directa, unión B-C inversa | Amplificación lineal |
| **Saturación** | Ambas uniones en directa, $V_{CE} \approx V_{CE(sat)} \approx 0.2\,V$ | Transistor "cerrado" (switch ON) |

**BJT como switch controlado electrónicamente:** el transistor opera únicamente en corte y saturación. Ejemplo de diseño (encender un LED con 20 mA, caída del LED 1.4 V, $V_{CC}=5\,V$, $\beta=100$):

$$R_{LED} = \frac{V_{CC}-V_{CE(sat)}-V_{LED}}{I_{LED}} = \frac{5-0.2-1.4}{20\,mA} \approx 145\,\Omega$$

Para garantizar saturación se sobre-diseña la corriente de base (p. ej. $\beta I_B \gg I_{C,deseada}$, aquí $I_B \approx 30\,mA/\beta$ o mayor según margen de diseño).

### 6.4 Polarización por divisor de voltaje

Configuración de polarización más estable: dos resistencias ($R_1$, $R_2$) forman un divisor en la base, más $R_C$ en el colector y $R_E$ en el emisor. Se resuelve con el equivalente de Thévenin visto desde la base:

$$R_{Th} = R_1 \parallel R_2 \qquad V_{Th} = V_{CC}\cdot\frac{R_2}{R_1+R_2}$$

$$I_B = \frac{V_{Th}-V_{BE}}{R_{Th}+(\beta+1)R_E}$$

**Ejemplo numérico:** $R_1=39\,k\Omega$, $R_2=3.9\,k\Omega$, $R_E=1.2\,k\Omega$, $\beta=100$, $V_{CC}=18\,V$:

$$R_{Th}=3.9\,k\Omega \parallel 39\,k\Omega \approx 4.2\,k\Omega \qquad V_{Th}\approx 1.72\,V$$
$$I_B = \frac{1.72-0.7}{4.2\,k\Omega+(101)(1.2\,k\Omega)} \approx 8.14\,\mu A$$

### 6.5 Modelo de señal pequeña (modelo re / parámetros híbridos)

Para análisis de CA (amplificadores), el BJT se sustituye por su modelo lineal equivalente. Dos formulaciones equivalentes:

- **Modelo re**: usa la resistencia dinámica del emisor, $r_e = \dfrac{26\,mV}{I_E} = \dfrac{26\,mV}{(\beta+1)I_B}$ (a 25 °C).
- **Modelo de parámetros híbridos (h)**: $h_{ie}$ (resistencia de entrada), $h_{fe}$ ($\approx \beta$, ganancia de corriente), $h_{oe}$ (admitancia de salida), y en configuración base común: $h_{ib}$, $h_{ob}$.

![[Dispositivos Electronicos Basicos Modelos Senal Pequena-20260824213225.png]]

**Configuraciones y sus modelos equivalentes de señal pequeña:**

| Configuración | Entrada | Salida | Característica |
|---|---|---|---|
| **Emisor común (EC)** | Base | Colector | Alta ganancia de voltaje y de corriente; invierte fase ($A_V<0$) |
| **Colector común (CC) / seguidor de emisor** | Base | Emisor | Ganancia de voltaje ≈ 1; alta impedancia de entrada, baja de salida (buffer) |
| **Base común (BC)** | Emisor | Colector | Ganancia de corriente ≈ 1; alta ganancia de voltaje; baja impedancia de entrada |

**Ejemplo (config. emisor común con modelo híbrido, $h_{ib}$):**

$$Z_i = h_{ib} \parallel \text{(red de polarización)} \qquad Z_o = r_o \parallel R_C$$
$$A_V = \frac{V_o}{V_i} = -\frac{\beta R_o}{h_{ib}}\ \text{(aprox., forma general)}$$

Con valores de ejemplo se obtuvo $Z_i \approx 4.2\,k\Omega$, $Z_o = 3.6\,k\Omega$, $r_e \approx 31.6\,\Omega$ — cifras típicas de un análisis de punto Q + ganancia de un amplificador EC.

---

## 7. JFET (transistor de efecto de campo de unión)

A diferencia del BJT (controlado por corriente), el JFET es un dispositivo **controlado por voltaje** ($V_{GS}$), con impedancia de entrada muy alta (compuerta prácticamente no consume corriente, $Z_i$ del orden de $10\,M\Omega$ o más).

### 7.1 Ecuación de Shockley del JFET

$$I_D = I_{DSS}\left(1-\frac{V_{GS}}{V_P}\right)^2$$

donde $I_{DSS}$ es la corriente de saturación con $V_{GS}=0$ y $V_P$ (o $V_{GS(off)}$) es el voltaje de estrangulamiento (pinch-off).

**Curva de transferencia** ($I_D$ vs. $V_{GS}$, parabólica) y curva de salida ($I_D$ vs. $V_{DS}$):

![[Dispositivos Electronicos Basicos Curva Transferencia JFET-20260824213224.png]]

**Ejemplo:** $I_{DSS}=10\,mA$, $V_P=-4\,V$. Para $V_{GS}=-1.5\,V$: $I_D = 10\,mA\left(1-\dfrac{-1.5}{-4}\right)^2 \approx 3.9\,mA$.

### 7.2 Transconductancia ($g_m$)

$$g_{m0} = \frac{2\,I_{DSS}}{|V_P|} \qquad g_m = g_{m0}\left(1-\frac{V_{GS}}{V_P}\right)$$

$g_{m0}$ es la transconductancia máxima (en $V_{GS}=0$). Ejemplo: $I_{DSS}=8\,mA$, $V_P=-3\,V \Rightarrow g_{m0}=\dfrac{2(8\,mA)}{3}\approx 5.33\,mS$.

### 7.3 Configuraciones de polarización
- **Autopolarización (self-bias):** resistencia $R_S$ en la fuente genera $V_{GS}=-I_D R_S$ automáticamente.
- **Divisor de voltaje:** igual que en BJT, dos resistencias en la compuerta fijan $V_G$; como no hay corriente de compuerta, $V_G$ es directo (sin caída en $R_G$).

**Ejemplo (divisor de voltaje):** $V_G=6\,V$, $R_S=1.2\,k\Omega$, resolviendo la ecuación cuadrática resultante de sustituir $V_{GS}=V_G-I_D R_S$ en la ecuación de Shockley se obtienen dos raíces posibles para $I_D$ (solo una física, dentro del rango $0<I_D<I_{DSS}$): $I_{D1}=5.6\,mA$ (se descarta si excede condiciones) e $I_{D2}=1.11\,mA$ (solución válida).

### 7.4 Modelo de señal pequeña

Igual estructura que el BJT pero con fuente de corriente dependiente de voltaje ($g_m V_{gs}$) en vez de corriente ($\beta i_b$), y una resistencia de salida $r_o = 1/y_{os}$:

$$Z_i \approx R_G \quad (\text{muy alta, } \sim 10\,M\Omega) \qquad Z_o = r_o \parallel R_D \qquad A_V = -g_m(R_D \parallel r_o)$$

**Ejemplo numérico:** $I_{DSS}=8\,mA$, $V_P=-3\,V$, $y_{os}=20\,\mu S \Rightarrow r_o = 1/y_{os} = 50\,k\Omega$; con $R_D=1\,k\Omega$: $Z_i=10\,M\Omega$, $Z_o\approx r_o\parallel R_D \approx 0.98\,k\Omega$, $A_V = -g_m(R_D\parallel R_{carga}) \approx -5.7\,V/V$.

---

## 8. MOSFET (breve introducción — tipo enhancement)

El MOSFET de enriquecimiento (enhancement) no conduce hasta que $V_{GS}$ supera el voltaje umbral $V_{th}$ (no existe canal en $V_{GS}=0$, a diferencia del JFET).

$$I_D = k\,(V_{GS}-V_{th})^2 \qquad g_m = 2k\,(V_{GS}-V_{th})$$

donde $k$ es la constante de conducción del dispositivo (dada por el fabricante o calculada a partir de un punto de operación conocido).

El **modelo de señal pequeña es idéntico al del JFET** (fuente de corriente $g_m V_{gs}$ entre drenador y fuente, con $r_o=1/y_{os}$ en paralelo) — por eso en los apuntes de clase se etiquetan los mismos diagramas de modelo AC como válidos "para MOSFET y JFET".

---

## Notas finales

- **Nota de materiales existente:** se mantuvo el archivo `8.12.25  Materiales.md` sin modificar y se transcluyó completo en la Sección 1, evitando duplicar su contenido en texto plano.
- **Sobre "CamScanner 09-24-2025 18.58.pdf":** al revisar sus 27 páginas se confirmó que es una tarea de ejercicios de diodos (rectificadores, sujetadores, Zener, compuertas de diodos) prácticamente **idéntica/duplicada** a varias páginas ya presentes en el PDF principal de 42 páginas (mismos encabezados "Tarea: Dispositivos Electrónicos Básico", mismos circuitos y resultados numéricos). No aportó teoría adicional, por lo que no se transcribió por separado; su contenido relevante ya está reflejado en la Sección 5 (notas de tarea) y en los ejemplos resueltos de cada sección.
- El archivo `Dispositivos Electronicos Basicos.excalidraw.md` (canvas de Excalidraw) no se procesó por ser un diagrama visual, no texto.
