# Diseño de Amplificadores Operacionales

Resumen de apuntes propios (manuscritos/escaneados): *Polarización para máxima excursión simétrica · Amplificadores multietapa (acoplamiento directo, capacitivo e inductivo) · Cargas activas y espejos de corriente · Amplificador diferencial · Amplificadores de potencia (clases) · Respuesta en frecuencia*

---

## 1. Fundamentos: modelado del transistor en CD vs CA

En banda media, el análisis de un amplificador se separa siempre en dos etapas: **CD** (fija el punto de operación $Q$) y **CA** (da ganancia e impedancias). Criterio para sustituir cada elemento:

| Elemento | En CD | En CA |
|---|---|---|
| Capacitores | Circuito abierto (aíslan etapas / niveles de polarización) | Cortocircuito (dejan pasar la señal) |
| Inductores | Cortocircuito | Circuito abierto (si no hay transformador); permiten excursión por encima de $V_{CC}$ |
| Fuentes independientes de voltaje | — | Se pasivan a tierra |
| Fuentes independientes de corriente | — | Se abren |

**Resistencias equivalentes de pequeña señal más usadas:**

$$r_e = \frac{V_T}{I_E} \qquad r_o = \frac{V_A + V_{CEQ}}{I_{CQ}}\ (\text{BJT}) \qquad r_o = \frac{1}{\lambda I_D}\ (\text{MOSFET})$$

- **Configuración diode-connected** (colector/drenaje unido a base/compuerta): el transistor se comporta como una resistencia equivalente $R_{eq} \approx \dfrac{1}{g_m}\parallel r_o \approx \dfrac{1}{g_m}$. Es la base de las cargas activas y espejos de corriente (sección 4).
- **Condición de corte en NMOS**: si el circuito fuerza $V_S = V_G$ entonces $V_{GS}=0 < V_{tn}$ y el transistor se comporta como circuito abierto ($I_D=0$).

### Modelos de pequeña señal por configuración

![[Diseño Amplificadores Operacionales modelos de configuraciones-20260824155437.png]]

| Configuración | $Z_i$ | $Z_o$ | $A_v$ |
|---|---|---|---|
| Emisor común (con $R_E$) | $R_B\parallel h_{ie}$ | $R_C\parallel r_o$ | $-\dfrac{\beta Z_o}{h_{ie}}\approx -\dfrac{R_C}{r_e+R_E}$ |
| Base común | $R_E \parallel h_{ib}$ | $R_C \parallel h_{ob}^{-1}$ | $\approx +\dfrac{R_C}{r_e}$ (misma magnitud que EC, sin inversión) |
| Fuente común (JFET/MOSFET) | $R_G$ | $R_D\parallel \dfrac{1}{y_{os}}$ | $-g_m(R_D\parallel r_o)$ |

> Nota: el modelo de **base común** con la misma red de polarización que un emisor común da la **misma magnitud de ganancia** que el EC (verificado numéricamente: $A_v=-211.26\text{ V/V}$ con ambos modelos en el mismo circuito) — solo cambia el signo (EC invierte, BC no).

---

## 2. Recta de carga y polarización para máxima excursión simétrica (MES)

Para cualquier amplificador clase A existen dos rectas de carga sobre el plano $I_C$–$V_{CE}$:

- **Recta de CD** (pendiente $-1/R_{CD}$): fijada por las resistencias que ve el transistor en continua (ej. $R_{CD}=R_C+R_E$).
- **Recta de CA** (pendiente $-1/R_{CA}$, pasa por el punto $Q$): fijada por las resistencias que ve el transistor en alterna, incluyendo la carga $R_L$ acoplada por capacitor (ej. $R_{CA}=(R_C\parallel R_L)+R_E$).

![[Diseño Amplificadores Operacionales recta de carga CA-CD y MES-20260824155433.png]]

$$R_{CA} = \left|\frac{v_{ce}}{i_c}\right| \qquad v_{ce} = -i_c\,R_{CA}$$

**Máxima Excursión Simétrica (MES):** es el movimiento simétrico de voltaje de la señal amplificada, libre de distorsión por corte o saturación. Ocurre cuando el punto $Q$ se ubica en el **centro** de la recta de CA:

$$I_{CQ} = \frac{V_{CC}}{R_{CD}+R_{CA}} \qquad\qquad V_{CEQ} = \frac{V_{CC}\,R_{CA}}{R_{CD}+R_{CA}} = I_{CQ}\,R_{CA}$$

La excursión simétrica máxima disponible es entonces $\pm V_{CEQ}$ en voltaje y $\pm I_{CQ}$ en corriente (medida sobre la recta de CA).

**Criterios de diseño:** normalmente *no* es posible diseñar simultáneamente para una ganancia específica *y* la MES exacta — se elige uno de los dos objetivos (o se acepta una solución de compromiso).

### Ejemplo resuelto — diseño de $R_B$ para una excursión simétrica dada

Circuito: EC con divisor de tensión, $R_C=3\text{k}\Omega$, $R_E=0.82\text{k}\Omega$, $R_L=4.7\text{k}\Omega$, $\beta=110$. Se pide $R_B$ tal que la excursión simétrica sea de 12 Vpp.

$$R_{CD}=R_C+R_E=3.82\text{k}\Omega \qquad R_{CA}=(R_C\parallel R_L)+R_E = 2.65\text{k}\Omega$$

Si la excursión debe ser $12V_{pp}$ (± 6 V) más ~1 V de margen de diseño: $V_{CEQ}=7\text{ V}$.

$$V_{CC}' = \frac{V_{CEQ}}{R_{CA}}(R_{CD}+R_{CA}) = 17.09\text{ V} \quad\Rightarrow\quad I_{CQ}=\frac{V_{CC}'}{R_{CD}+R_{CA}}=2.627\text{ mA}\quad\Rightarrow\quad I_B = 23.88\ \mu A$$

Con la malla de base ($V_{CC}=17\text{ V}$, $V_{BE}=0.7\text{ V}$, $R_E=0.82\text{k}\Omega$): se despeja $R_B$ de $17=I_B R_B + 0.7 + (\beta+1)I_B R_E$.

**Ganancia de voltaje** de la misma etapa (verificar que no se pierde de vista aunque se diseñe por MES):
$$A_v = -\frac{R_C\parallel R_L}{r_e+R_E},\qquad r_e=\frac{26\text{mV}}{I_{EQ}}$$

---

## 3. Amplificadores multietapa

### 3.1 Acoplamiento directo

Sin capacitores entre etapas: las polarizaciones de CD de ambas etapas están **acopladas** (una etapa determina el punto Q de la siguiente). Se resuelve por **análisis nodal completo** de CD (no se puede separar etapa por etapa).

![[Diseño Amplificadores Operacionales acoplamiento directo-20260824155434.png]]

**Ejemplo resuelto** (dos BJT en cascada directa, $\beta_1=\beta_2=200$): planteando ecuaciones nodales en $V_1$ y $V_2$ (incluyendo la caída $V_{BE}$ y la corriente de base reflejada) se resuelve el sistema $2\times2$:

$$V_1\left(\frac{1}{7.5\text{k}}+\frac{1}{6.2\text{k}}\right)+V_2\left(\frac{1}{200\text{k}}-\frac{1}{6.2\text{k}}\right)=\frac{20}{7.5\text{k}}+\frac{0.7}{200\text{k}}$$

dando $V_1=1.4\text{ V}$, $V_2=4.36\text{ V}$, $I_B=18.3\ \mu A$.

Para el análisis en CA, la segunda etapa (transistor $Q_2$) puede modelarse como **emisor común** (con $h_{ie}$, fuente $\beta i_b$) **o** como **base común** (con $h_{ib}$, fuente $\alpha i_e$) — ambos modelos, aplicados correctamente, dan la **misma ganancia total**:

$$A_v = \frac{v_o}{v_i'} = -\frac{\beta(R_C\parallel R_L)}{h_{ie}} = -211.26\ \text{V/V}$$

### 3.2 Acoplamiento capacitivo

Cascada de etapas con capacitores de bloqueo: **cada etapa se polariza de forma independiente** (se resuelve CD etapa por etapa), y en CA la ganancia total es el **producto** de las ganancias individuales:

$$A_v = A_{v1}\cdot A_{v2} = \frac{v_{o1}}{v_i}\cdot\frac{v_o}{v_{o1}}$$

- **EC – EC**: $A_v \approx \dfrac{(R_{C1}\parallel R_{B2}\parallel h_{ie2})\,R_{C2}}{r_{e1}\,r_{e2}}$
- **EC – Base común**: la segunda etapa (BC) presenta baja impedancia de entrada ($r_{e2}$), por lo que la resistencia de carga de la primera etapa es $R_{C1}\parallel R_{E2}\parallel\!\left(r_{e2}+\dfrac{R_{B2}}{\beta_2+1}\right)$; $A_v = -\beta_1\!\left(r_{e2}+\dfrac{R_{B2}}{\beta_2+1}\right)\dfrac{R_{C2}}{r_{e1}(\beta_2+1)}$ — esta configuración EC–BC es la base de la **conexión cascode**, útil por su ancho de banda mejorado.

### 3.3 Acoplamiento inductivo (por transformador)

Los transformadores conservan potencia y **reflejan impedancias** entre devanados:

$$R_P = R_S\left(\frac{N}{M}\right)^2$$

donde $N/M$ es la relación de vueltas primario/secundario. Se usa para adaptar impedancias entre etapas o hacia la carga (frecuente en amplificadores de RF/potencia).

---

## 4. Cargas activas y espejos de corriente

Sustituir una resistencia de colector/drenaje por un **transistor en configuración diode-connected** (cargas activas) da una resistencia equivalente $\approx 1/g_m$ — mucho más lineal que un diodo simple y, sobre todo, permite lograr **ganancias mucho mayores** que con resistencias discretas (necesarias en CI, donde las resistencias grandes ocupan mucha área).

![[Diseño Amplificadores Operacionales cargas activas-20260824155435.png]]

**Ganancia de una etapa fuente/emisor común con carga activa** (transistor de carga en diode-connected, $Q_2$):

$$A_v = -\frac{g_{m1}}{g_{m2}}$$

**Espejo de corriente (current mirror) — fórmula generalizada** para $n$ transistores de salida idénticos alimentados desde una rama de referencia $I_1$:

$$I_B = \frac{I_1}{n+\beta} \qquad\Rightarrow\qquad I_{salida} = \beta I_B$$

### Ejemplo resuelto — espejo de corriente

Rama de referencia con $I_T = V_{CC}/R = 18\text{V}/2\text{k}\Omega = 9\text{ mA}$, dos transistores espejo ($n=2$, $\beta=200$):

$$I_T = I_C + 2I_B = I_B(\beta+2) \;\Rightarrow\; I_B=\frac{9\text{mA}}{202}=44.55\ \mu A \;\Rightarrow\; I_C \approx 8.955\text{ mA}$$

(La corriente de salida $I$ reproduce —"refleja"— la corriente de referencia porque comparten la misma $V_{BE}$: $I \approx I_E \approx I_{ref}$.)

---

## 5. Amplificador diferencial (par diferencial)

Dos transistores con características eléctricas idénticas (arreglos casados en CI). Es el bloque de entrada de prácticamente todo amplificador operacional.

![[Diseño Amplificadores Operacionales par diferencial-20260824155436.png]]

### 5.1 Par con $R_E$ simple (polarización no ideal)

Analizando el nodo de emisor común $V_E$ (con $\beta,h_{ie}$ finitos):

$$V_E = \frac{V_1+V_2}{2}\left[\text{si } r_o \gg h_{ie}\right]$$

$$V_{O2} \approx \frac{R_C\,\beta}{2h_{ie}}(V_1-V_2)\quad\text{si } (V_2-V_1)\gg I_{bias}R_C$$

> Con solo una $R_E$ finita, **no** es posible tener ganancias idénticas y opuestas entre las dos salidas sin perder corriente de polarización — por eso el par diferencial real necesita una **fuente/espejo de corriente** en el nodo de emisor (cola) en vez de una simple resistencia, para tener alta resistencia de cola sin sacrificar la corriente de polarización.

### 5.2 Par diferencial con fuente de corriente ideal en la cola

Con una fuente de corriente ideal (cola) sustituyendo a $R_E$, el nodo de emisor se estabiliza en $V_E=\frac{V_1+V_2}{2}$ de forma exacta, y la ganancia diferencial resulta simétrica:

$$A_{v,dif} = \frac{V_{o1}}{v_1-v_2} = \frac{R_C}{2r_e} \qquad\Longleftrightarrow\qquad V_{o2} = \frac{\beta R_C}{2h_{ie}}(V_1-V_2)$$

### 5.3 Par diferencial con carga activa (espejo de corriente como carga)

Sustituyendo las $R_C$ por un espejo de corriente (carga activa), la salida es *single-ended* con ganancia mucho mayor:

**BJT:**
$$V_O = -\frac{\beta\,r_o}{2(h_{ie}+r_e)}(V_2-V_1)$$

**MOSFET** (con resistencia de salida finita $r_o$ en cola y en carga):
$$V_O = \frac{(R_D\parallel r_o/2)\left(v_2-v_1\right)g_m^2r_o}{g_mr_o+1}\ \approx\ g_m\!\left(R_D\parallel \frac{r_o}{2}\right)(v_2-v_1)\quad \text{si } g_mr_o\gg1$$

### Ejemplos numéricos resueltos

- Cascada de dos etapas EC acopladas directamente (par + espejo): $A_v = \dfrac{R_C\beta}{h_{ie}} = 220\text{ V/V}$ (con $h_{ie}=1.36\text{k}\Omega$, $\beta=200$, $R_C=1.5\text{k}\Omega$).
- Par diferencial con tercera etapa BJT para referencia de offset ($\beta=200$): $A_v = \dfrac{R_C\beta}{2h_{ie}} = 111.96\text{ V/V}$.
- Amplificador cascode BJT (EC–BC en cascada directa, mejora ancho de banda manteniendo ganancia): $A_v = \dfrac{R_C\beta}{h_{ie}} = 220\text{ V/V}$ — mismo resultado que un EC simple bien polarizado, pero con mucho mejor respuesta en frecuencia (efecto Miller reducido).

---

## 6. Amplificadores de potencia (clases)

Todos los amplificadores de señal pequeña vistos son **clase A**: el punto $Q$ está sobre la recta de carga y conduce los $360°$ del ciclo.

| Clase | Ángulo de conducción | Eficiencia típica | Distorsión | Uso típico |
|---|---|---|---|---|
| A | 360° | 25%–50% | Ninguna | Señal pequeña, alta fidelidad |
| B | 180° | ≤ 78.5% | Cruce (crossover) si no se compensa | Push-pull complementario |
| AB | 180°–360° | 50%–78.5% | Baja (elimina cruce) | Salida de audio/potencia general |
| C | < 180° | Muy alta | Alta (solo un lóbulo) | RF sintonizado (calienta menos, no importa distorsión) |
| D | Conmutación (corte/saturación) | Muy alta | Se reconstruye por PWM | Amplificadores digitales/switching |

**SOA (Safe Operating Area):** curva $I_C$ vs $V_{CE}$ (o $I_D$ vs $V_{DS}$) que limita simultáneamente corriente máxima, voltaje máximo y disipación máxima ($P=V\cdot I$ constante = hipérbola). Toda la recta de carga del diseño debe caer dentro de la SOA.

$$P_{T,BJT} = P_B+P_C \approx V_{BE}I_B + I_C V_{CE} \qquad P_{T,MOSFET}=I_D V_{DS}$$

**Fórmulas de eficiencia y potencia:**

Clase A (resistivo):
$$\eta=\frac{P_{out}}{P_{in}}\times100\% \qquad P_{in}=V_{CC}I_C \qquad P_{out}=I_{o,rms}^2 R_L$$

Clase B push-pull (complementario):
$$\eta=\frac{\pi}{4}\frac{V_{max}}{V_{CC}}\times100\%\ (\eta_{max}=78.5\%) \qquad P_{out}=\frac{V_{max}^2}{2R_L} \qquad P_{in}=\frac{2V_{CC}}{\pi R_L}V_{max}$$

Clase AB (con caída de $0.7$V en la zona de cruce compensada):
$$\eta = \frac{V_{CC}-0.7}{V_{CC}}\times100\%\ \text{(caso más eficiente, a costa de fidelidad)}$$

### Ejemplos resueltos

1. **Clase A** (12 V, $R_L=8\Omega$, $I_{B}=(12-0.7)/1.2\text{k}\Omega=14.14\text{mA}\Rightarrow I_C=565.6\text{mA}$; señal 5 mArms): $P_{in}=V_{CC}I_C=10.18\text{ W}$, $P_{out}=I_{rms}^2R_C=320\text{mW}$, $\boxed{\eta=3.14\%}$ — ilustra la **baja eficiencia típica de clase A** con polarización lejos del óptimo.
2. **Clase B push-pull complementario** ($V_{CC}=\pm40$V, $R_L=8\Omega$, entrada 18 Vrms): $V_{max}=18\sqrt2\text{ V}$, $P_{out}=40.5\text{ W}$, $\boxed{\eta=50\%}$.

---

## 7. Respuesta en frecuencia (frecuencia de corte inferior)

Los capacitores de acoplamiento (entrada/salida) y de desvío de emisor **no son cortocircuitos ideales** en toda la banda: cada uno introduce un polo que baja la ganancia a bajas frecuencias. Suponiendo que los demás capacitores siguen siendo cortos (aproximación de polo dominante), la frecuencia de corte asociada a cada capacitor se obtiene viendo la **resistencia total** que ese capacitor "ve" hacia ambos lados:

$$f_C = \frac{1}{2\pi R_{eq}\,C}$$

- **Capacitor de acoplo de entrada $C_1$:** $R_{eq}=R_S+(R_B\parallel h_{ie})$; si $h_{ie}\gg R_B$: $f_{C1}\approx \dfrac{1}{2\pi(R_B+R_S)C_1}$
- **Capacitor de desvío de emisor $C_2$:** $R_{eq}=R_E\left\|\dfrac{h_{ie}+R_B}{\beta+1}\right.$, por lo tanto $f_{C2}=\dfrac{1}{2\pi C_2\left(R_E\left\|\frac{h_{ie}+R_B}{\beta+1}\right.\right)}$
- **Capacitor de acoplo de salida $C_3$:** $R_{eq}=R_C+R_L$, entonces $f_{C3}=\dfrac{1}{2\pi(R_C+R_L)C_3}$

**Deducción del punto de −3 dB** a partir de la función de transferencia de un pasa-altas simple $A(j\omega)=\dfrac{j\omega}{j\omega+1/(RC)}$: igualando $|A(j\omega)|^2=1/2$ se llega a $\omega=1/(RC)$, es decir $f_c=\dfrac{1}{2\pi RC}$ — la definición estándar de frecuencia de corte.

La **frecuencia de corte inferior total** del amplificador es, en la práctica, la mayor de las $f_{C1}, f_{C2}, f_{C3}$ (el polo dominante).

---

## Ejemplos de práctica adicionales (resumen)

| Técnica | Circuito / dato | Resultado clave |
|---|---|---|
| Cascada JFET (acoplo capacitivo) | $I_{DSS}=12\text{mA}$, $V_P=-3\text{V}$, dos etapas fuente común | $I_{D1}=16.79\text{mA}$ (descartado, fuera de rango), $I_{D2}=3.52\text{mA}$; $g_m=4.33\text{mS}$; $A_v=(g_m)^2(2.2\text{k})^2=90.74$ |
| Cascode BJT (EC–BC) | $V_{CC}=20$V, $\beta=200$ ambos | $I_{B1}=18.23\ \mu A$; $h_{ie}=1.36$k$\Omega$; $A_v=220\text{ V/V}$ |
| Diseño por ganancia y MES (EC simple) | $\beta=200$, se pide $A_v=-300$ y excursión 5 V | $R_C\approx5.2\text{k}\Omega$, $V_{CC}\approx23.4\text{V}$, $R_B\approx1.52\text{M}\Omega$ |
| Análisis completo (Zi, Zo, Av, MES) | EC con divisor, $R_B=68\text{k}\|16\text{k}$, $R_C=2.2\text{k}$, $R_L=5.6\text{k}$ | $Z_i=913\ \Omega$, $Z_o=1.57\text{k}\Omega$, $A_v\approx-160\text{V/V}$, $I_{CQ}=2.64\text{mA}$, excursión $\pm4.14\text{V}$ |
| Espejo de corriente multi-salida | $I_1=1\text{mA}$, $\beta=250$ | $I_2\approx I_1\cdot\dfrac{\beta}{\beta+n}\approx I_1$ (corrientes de espejo prácticamente iguales a la de referencia) |

---

## Notas de examen / puntos clave

- $R_{CD}$ (recta de CD) y $R_{CA}$ (recta de CA) casi nunca son iguales: $R_{CA}$ siempre incluye $R_L$ en paralelo con $R_C$, por lo que **$R_{CA} \le R_{CD}$** — la recta de CA es más "empinada" que la de CD y pasa por $Q$.
- La **MES** se logra centrando $Q$ en la recta de **CA**, no en la de CD — error común es centrar en la recta equivocada.
- No siempre se puede diseñar simultáneamente para ganancia exacta y MES exacta: hay que priorizar uno de los dos requisitos según lo que pida el problema.
- El acoplamiento **directo** obliga a resolver la polarización de **todas las etapas a la vez** (sistema de ecuaciones nodal); el acoplamiento **capacitivo** permite resolver cada etapa por separado en CD y multiplicar ganancias en CA.
- Una carga activa (transistor diode-connected) siempre es preferible a una resistencia grande en un CI: dan resistencias equivalentes de $1/g_m$ altas sin ocupar área de silicio y con mejor linealidad.
- Un par diferencial con **cola resistiva simple** ($R_E$) nunca logra el comportamiento ideal — se requiere una **fuente/espejo de corriente** en la cola para lograr $V_E=(v_1+v_2)/2$ de forma exacta y buen CMRR.
- Eficiencia: Clase A ≤ 50% (típicamente mucho menor si el punto Q no está optimizado), Clase B ideal hasta 78.5%, Clase C la más eficiente pero con más distorsión — la elección de clase siempre es un compromiso eficiencia vs. fidelidad.
- La frecuencia de corte inferior de un amplificador multietapa la determina el capacitor con la **menor** frecuencia de polo asociada individualmente calculada (polo dominante), no un promedio de todos.
