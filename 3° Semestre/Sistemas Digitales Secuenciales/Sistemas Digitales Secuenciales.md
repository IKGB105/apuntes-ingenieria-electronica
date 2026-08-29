# Sistemas Digitales Secuenciales

Resumen de: *Unidad I – Circuitos secuenciales básicos · Unidad II – Máquinas de estados sincrónicas con reloj · Unidad III – Dispositivos lógicos secuenciales*

---

## Unidad I: Circuitos secuenciales básicos

### 1. Conceptos fundamentales

Los circuitos digitales se clasifican en dos tipos:

- **Combinacionales**: sus salidas sólo dependen de sus entradas actuales (ej. el control de canal con perilla o el control de volumen con perilla de un televisor antiguo).
- **Secuenciales**: sus salidas dependen no sólo de las entradas actuales, sino de una secuencia de entradas pasadas desde un tiempo arbitrario anterior (ej. el control de canal/volumen con botones + y –).

En la práctica, un circuito secuencial nunca recuerda la totalidad de eventos pasados: recuerda sólo lo esencial de esa secuencia en una información breve llamada **estado actual**.

> "El estado de un circuito secuencial es una colección de variables de estado cuyos valores en cualquier momento contienen toda la información, sobre el pasado, necesaria para determinar el comportamiento futuro del circuito."

En un flip-flop D, el estado es simplemente el valor actual de la salida (lo que debe recordar hasta la siguiente transición de reloj).

**Ejemplo — LED que enciende 1 s cada 5 s:** el circuito necesita recordar el conteo del 1 al 5 (el estado), no sólo el valor del LED. El estado es una característica **interna** del circuito; el usuario sólo observa la salida (LED encendido/apagado), nunca el valor real del estado.

![[Sistemas Digitales Secuenciales U1 Concepto de estado y reloj-20260824151644.png]]

- La manera de codificar el estado puede variar: un volumen 0–100 puede guardarse en 7 bits binarios (7 variables de estado) o en 3 dígitos BCD de 4 bits cada uno (12 variables de estado). En digital, el estado siempre es una palabra binaria y las variables de estado son los bits individuales.
- Por eso a los circuitos secuenciales se les llama **máquinas de estados** o **máquinas de estados finitos** (FSM). Con *n* variables de estado (bits) hay como máximo $2^n$ estados posibles.
- El cambio de estado normalmente ocurre en momentos específicos marcados por una **señal de reloj**, tomando en cuenta su **transición**, no su valor lógico:
  - **Flanco positivo** (transición de 0 a 1, "rising edge")
  - **Flanco negativo** (transición de 1 a 0, "falling edge")

**Parámetros de una señal de reloj (oscilador):**

| Parámetro | Definición |
|---|---|
| Frecuencia (f) | Ciclos por unidad de tiempo (Hz) |
| Periodo (T) | Duración de un ciclo, $T = 1/f$ |
| Ciclo de trabajo (duty cycle) | % del periodo en que la señal vale 1 |

Los circuitos secuenciales pueden analizarse de dos maneras: como **circuitos retroalimentados** (importa cómo se conectan las compuertas para lograr el comportamiento secuencial) o como **máquinas de estados sincronizadas por reloj** (importa el funcionamiento por estados y su implementación con estructuras prefabricadas).

### 2. Latches (cerrojos) y flip-flops (biestables)

Son los bloques básicos para construir circuitos secuenciales más elaborados (combinados con compuertas combinacionales).

**Diferencia clave:**

| | Latch (cerrojo) | Flip-flop (biestable) |
|---|---|---|
| Entrada de reloj | No tiene | Sí tiene |
| Qué le importa | El **valor** de sus entradas, en todo momento | La **transición** de CLK, sólo en instantes específicos |
| Cuándo cambia la salida | Con cualquier cambio de entrada | Sólo en el flanco de reloj |

#### 2.1. Latch (cerrojo) S-R

Entradas S ("SET" = poner 1) y R ("RESET" = poner 0); salidas Q y QN (normalmente negada de Q).

**Tabla de funcionamiento:**

| S | R | Q | QN | Función (estado) |
|---|---|---|---|---|
| 0 | 0 | Q<sub>anterior</sub> | QN<sub>anterior</sub> | Estado anterior |
| 0 | 1 | 0 | 1 | Reset |
| 1 | 0 | 1 | 0 | Set |
| 1 | 1 | 0 | 0 | Inválido |

El caso **inválido** (S=1, R=1) no debe guardarse como estado: Q=0 y QN=0 simultáneamente no es un estado real de memoria. En el simulador de Xilinx, si ambas entradas se desactivan a la vez desde ese caso, la simulación se detiene con error porque las salidas oscilan y nunca se estabilizan.

**Construcción con compuertas NOR** (tabla de verdad NOR):

| A | B | NOR |
|---|---|---|
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 0 |

La memoria surge de la **retroalimentación** entre dos compuertas NOR (las compuertas por sí solas no tienen memoria). Un latch S-R construido con NOR **nunca puede guardar** el estado inválido; sólo puede quedar en SET o en RESET.

**Aplicaciones típicas**: activar/desactivar con dos entradas distintas — alarma de coche (set = activar, reset = desactivar), control de calentador con termostato, control de bomba según nivel de tinaco.

**VHDL** (descripción por comportamiento, evitando el caso inválido en memoria):
```vhdl
-- Q y QN se preguntan por los casos específicos de la tabla
-- omitiendo el caso S='0' y R='0' se logra el efecto de "memoria"
```

Al describir el circuito con compuertas en VHDL es importante recordar que los **puertos de salida no pueden usarse como entradas**; las conexiones internas retroalimentadas deben hacerse con **señales**, y éstas se conectan finalmente a los puertos de salida reales.

#### 2.2. Latch (cerrojo) D

Entrada D y entrada de control C (también llamada G o Enable/EN).

| C | Q | Función |
|---|---|---|
| 0 | Q<sub>anterior</sub> | Estado anterior ("cerrado") |
| 1 | D | Activar ("abierto") |

```vhdl
Q <= D when C = '1' else Q;  -- descripción "when-else": se omite el caso cerrado
```

Cuando el cerrojo está abierto (C=1), la salida **copia** la entrada D en todo momento; al cerrarse (C=0), la salida se congela con el último valor copiado.

#### 2.3. Flip-flop D

Entrada D y entrada de reloj CLK (importa su **flanco**, no su valor). El triángulo en la entrada CLK del símbolo es el **indicador de entrada dinámica**. Si el flip-flop responde al flanco negativo, se dibuja una burbuja de inversión en CLK.

| CLK | Q | Función |
|---|---|---|
| flanco activo (D) | D | Activado — copiar D |
| otro caso (CLK=0, CLK=1 estable, flanco opuesto) | Q<sub>anterior</sub> | Memoria |

```vhdl
Q <= D when CLK'event and CLK='1';   -- flanco positivo
Q <= D when CLK'event and CLK='0';   -- flanco negativo

-- Sintaxis moderna (puede fallar con las herramientas Xilinx usadas en el curso):
Q <= D when rising_edge(CLK);
Q <= D when falling_edge(CLK);
```

> No es posible implementar un flip-flop que reaccione a ambos flancos: es una restricción de hardware de los CPLD y FPGA.

Internamente, un flip-flop D puede construirse con **dos latches D en cascada** (maestro-esclavo).

**Tiempos de establecimiento (t<sub>setup</sub>) y retención (t<sub>hold</sub>):** ventanas de tiempo alrededor del flanco de reloj que la entrada D debe respetar para que el flip-flop capture el valor correctamente.

![[Sistemas Digitales Secuenciales U1 Flip-flop D setup y hold-20260824151644.png]]

**Variaciones del flip-flop D:**

1. **Transición negativa de reloj** (entrada CLK negada): se espera flanco de bajada en vez del de subida habitual. Nunca se combinan ambas transiciones en un mismo flip-flop.

2. **Entradas asíncronas** — PR/PRESET/SET/PRE (fuerza Q=1) y CLR/CLEAR/RESET/RES/RST (fuerza Q=0), independientes del reloj:

| PR | CLR | CLK | Q | Función |
|---|---|---|---|---|
| 1 | 0 | X | 1 | Set |
| X | 1 | X | 0 | Reset |
| 0 | 0 | flanco activo | D | Guardar D |
| 0 | 0 | otro caso | Q<sub>anterior</sub> | Memoria |

#### 2.4. Flip-flop D con habilitación (Enable)

La entrada EN controla si el flip-flop opera con normalidad (EN=1) o se mantiene en memoria ignorando D y CLK (EN=0). Un flip-flop puede combinar varias variaciones a la vez (ej. habilitación + transición negativa, o habilitación + entradas asíncronas — en este último caso lo común es que la habilitación sólo controle el funcionamiento **sincrónico**, por eso se le llama "habilitación de reloj").

La utilidad principal del Enable aparece en **sistemas sincrónicos** (todos los componentes comparten la misma señal de reloj): para que no todos los registros cambien en cada transición, se controla individualmente cuál debe actualizarse mediante su entrada de habilitación (como ocurre en arquitecturas de procesadores).

---

## Unidad II: Máquinas de estados sincrónicas con reloj

### 1. Análisis de máquinas de estado sincrónicas con reloj

Una **máquina de estados** es una representación abstracta de un circuito secuencial; es más útil cuanto más complejo es el circuito. Si está **sincronizada por reloj**, los cambios de estado ocurren únicamente en las transiciones de reloj.

#### 1.1. Estructura de máquinas de estado

Toda máquina de estados se compone de tres bloques:

![[Sistemas Digitales Secuenciales U2 Estructura maquina de estados-20260824151644.png]]

- **Lógica de estado siguiente** (combinacional): calcula la excitación a partir de las entradas y el estado actual retroalimentado.
- **Memoria de estado** (el único bloque secuencial): normalmente un conjunto de flip-flops con entrada de reloj común.
- **Lógica de salida** (combinacional): genera las salidas.

El estado siguiente de la máquina depende siempre de su **estado actual** y de sus **entradas**.

#### 1.2. Modelos básicos (Mealy y Moore)

| | Máquina Moore | Máquina Mealy |
|---|---|---|
| Dependencia de la salida | Sólo del estado actual | Del estado actual **y** de las entradas |
| Uso típico | Salida que sólo debe cambiar con el reloj | Cuando una entrada debe incidir en la salida sin esperar un cambio de estado |

La diferencia estructural es que en Mealy la lógica de salida también recibe directamente las entradas de la máquina (no sólo el estado actual).

#### 1.3. Análisis de máquinas de estado con flip-flops D

**Analizar** = partir de un circuito ya implementado y obtener su funcionamiento (Wakerly recomienda 3 pasos). Ejemplo trabajado en clase — contador de 2 bits (Q1 Q0) con entrada de habilitación EN y salida Mealy MAX:

**Paso 1 — ecuaciones lógicas de la lógica de estado siguiente (F) y de salida (G):**

```
D0 = Q0' EN + Q0 EN'
D1 = Q1 EN' + Q1' Q0 EN + Q1 Q0' EN
MAX = EN Q0 Q1
```

**Paso 2 — ecuaciones de estado siguiente**, según el tipo de flip-flop usado (D ⇒ Q* = D):

```
Q0* = Q0' EN + Q0 EN'
Q1* = Q1 EN' + Q1' Q0 EN + Q1 Q0' EN
```

**Paso 3 — tabla de transición** evaluando la ecuación para cada combinación de Q1, Q0, EN (ejemplo: si Q1=0, Q0=0, EN=0 ⇒ Q0*=0, Q1*=0). Al asignar nombres a los estados (A, B, C, D en vez de valores binarios) se obtiene la **tabla de estado**, y agregando la salida MAX se completa la **tabla de estado/salida**:

| Estado actual | EN | Estado siguiente | MAX |
|---|---|---|---|
| A (Q1Q0=00) | 0 | A | 0 |
| A (Q1Q0=00) | 1 | B | 0 |
| B (Q1Q0=01) | 0 | B | 0 |
| B (Q1Q0=01) | 1 | C | 0 |
| C (Q1Q0=10) | 0 | C | 0 |
| C (Q1Q0=10) | 1 | D | 0 |
| D (Q1Q0=11) | 0 | D | 0 |
| D (Q1Q0=11) | 1 | A | 1 |

Cuando la tabla no es suficientemente clara, se puede expresar lo mismo con un **diagrama de estados** (círculos = estados, flechas = transiciones etiquetadas con entrada/salida).

**Caso Moore equivalente**: si la salida (renombrada MAXS) no dependiera de EN sino sólo del estado, la ecuación sería `MAXS = Q0 Q1` y en la tabla la salida se escribe en una columna aparte que depende únicamente del estado actual (no de la fila de entrada).

La verificación del funcionamiento también puede hacerse con **diagramas de tiempos**. Nota práctica: el dibujo de un circuito no siempre está acomodado como la estructura estándar de la máquina de estados; suele convenir **redibujarlo** para identificar con claridad sus tres bloques.

### 2. Diseño de máquinas de estado sincrónicas con reloj

**Diseño** es el proceso inverso al análisis: se parte de un problema y se propone una máquina de estados.

**Pasos de diseño (Wakerly):**

1. Planteamiento del problema
2. Elaborar un diagrama de estados *(opcional)*
3. Elaborar la tabla de estados/salida
4. Minimización de estados *(opcional)*
5. Asignar valores binarios a los estados

**Síntesis:**

6. Sustituir los valores para formar la tabla de transición/salida
7. Definir el flip-flop a utilizar
8. Tabla de excitación según el flip-flop elegido
9. Obtener las ecuaciones a partir de las tablas (mapas-K, sumas o productos canónicos)
10. Realizar el diagrama del circuito

#### 2.1. Ejemplo de diseño de tabla de estados — luz trasera de coche

**Planteamiento**: diseñar una máquina de estados cuya salida emule una luz trasera de coche. La luz enciende fija si se pisa el **FRENO**; si el FRENO no está oprimido, debe **parpadear** cuando se activa la **DIRECCIONAL**; si ninguna entrada está activa, la luz permanece apagada. Es clave, en esta etapa, identificar entradas (FRENO, DIRECCIONAL), salida (LUZ) y verificar la comprensión mediante un diagrama de tiempos.

En este ejemplo la máquina resultó tener solamente **dos estados: OFF y ON** (Moore — la salida coincide con el estado), por lo que en la minimización no hay estados equivalentes que fusionar (la salida actual ya es distinta para cada uno).

#### 2.2. Minimización de estados

Minimizar = lograr el mismo funcionamiento con la menor cantidad de estados posible. Dos estados son **equivalentes** si tienen la misma salida actual y las mismas salidas futuras para todas las combinaciones de entrada; si se encuentran, se **fusionan**.

- En el ejemplo del contador (A, B, C, D) **no hay** estados equivalentes, aunque A, B y C compartan salida actual (MAX=0): sus salidas *futuras* difieren.
- En un ejemplo con estados INIT, A0, A1, OK0, OKB0, OK1, OKB1, se detectaron dos parejas equivalentes (OK0≡OKB0, OK1≡OKB1) porque tienen la misma salida actual y el mismo estado siguiente; al fusionarlas la máquina quedó con sólo **5 estados**.
- Es un paso **opcional**: sólo es indispensable si la versión no minimizada no cumple requisitos de costo/implementación; minimizar toma tiempo y hay que sopesarlo contra los tiempos de entrega del proyecto.

#### 2.3. Asignación de estados

Convertir los nombres de estado en valores binarios. La cantidad mínima de bits es $\lceil \log_2(\text{núm. estados}) \rceil$, pero **el circuito final puede resultar mejor usando más bits que el mínimo** (hasta tantos bits como estados existan, como en la codificación **"one-hot"**, un bit por estado).

Con 5 estados hay 6,720 formas distintas de asignar 5 valores de entre los binarios disponibles — revisarlas todas es impráctico. Por eso Wakerly propone **reglas heurísticas**:

- Elegir para el estado inicial un valor fácilmente accesible por reset (todo 0s o todo 1s).
- Minimizar la cantidad de bits que cambian en cada transición.
- Maximizar los bits que **no** cambian dentro de un grupo de estados relacionados.
- Aprovechar simetrías: que caminos simétricos difieran en un solo bit.
- Si sobran valores binarios sin asignar, elegir la opción que mejor cumpla las demás reglas.
- Dar significado a cada bit (relacionarlo con una entrada, una salida, u otra condición relevante).
- Considerar usar más bits de los indispensables si eso ayuda a cumplir mejor las reglas anteriores.

**Ejemplo aplicado** (máquina de 5 estados): la asignación recomendada fue

```
INIT = 000    A0 = 100    A1 = 101    OK0 = 110    OK1 = 111
```

donde el bit más significativo indica "ya no estoy en INIT", el bit central coincide con el valor de la salida Z, y el bit menos significativo guarda el último valor leído en la entrada A. En el ejemplo de la luz trasera (2 estados), la mejor opción fue **OFF=0, ON=1**, porque el bit coincide directamente con el valor de la salida.

#### 2.4. Síntesis utilizando flip-flops D

Con los valores ya asignados, se sustituyen en la tabla de estado/salida para obtener la **tabla de transición/salida** (ya sin nombres de estado). Como se usan flip-flops D, la ecuación de excitación es directa: **Q\* = D**. Se arma la **tabla de excitación** reemplazando Q* por D, y de ahí se obtienen las ecuaciones (mapas-K u otras técnicas) tanto para la lógica de estado siguiente como para la lógica de salida. Finalmente se dibuja el diagrama del circuito completo. Nota práctica: el oscilador debe tener una frecuencia apropiada para poder observar el cambio de estado; si es demasiado rápido, se agrega un **divisor de frecuencia**.

#### 2.5. Diseño mediante diagrama de estados

Alternativa al diseño por tablas (depende del gusto del diseñador): se van creando estados uno por uno, conforme se identifican nuevas situaciones, revisando todas las combinaciones de entrada posibles en cada estado.

**Ejemplo — direccionales dobles** (izquierda/derecha, con funcionamiento intermitente si ambas se activan a la vez): con 4 estados A, B, C, D se asignaron los valores binarios **iguales a las salidas que generan**:

```
A = 00     B = 10     C = 01     D = 11
```

Esto hace que las ecuaciones de salida resulten inmediatas:

```
LUZ_IZQ = Q1        LUZ_DER = Q0
```

**Ejemplo — direccionales tipo "Mustang" (secuencial, 3 luces):** diseñado directamente por diagrama de estados, agregando un estado por cada nueva combinación de luces necesaria en la secuencia de encendido; se evaluó además la variante en que las luces se apagan una por una (en vez de todas a la vez) al desactivar la direccional.

---

## Unidad III: Dispositivos lógicos secuenciales

### 1. Registros

#### 1.1. Concepto de registro

Un **registro** es un conjunto de varios flip-flops tipo D que comparten la misma señal de reloj (y, si existen, las mismas señales de control EN, CLR, PRESET, etc.). Su objetivo es **almacenar un dato de varios bits**.

#### 1.2. Registros en VHDL

Se describe igual que un flip-flop D, declarando entrada y salida como vector:

```vhdl
Q <= D when CLK'event and CLK='1';                                  -- registro sencillo

Q <= (others => '0') when CLR='1' else
     D when CLK'event and CLK='1';                                  -- con CLEAR asíncrono

Q <= (others => '0') when CLR='1' else
     D when CLK'event and CLK='1' and EN='1';                       -- con CLEAR y EN

Q <= (others => '0') when CLR='1' else
     (others => '1') when PRESET='1' else
     D when CLK'event and CLK='1';                                  -- con CLEAR y PRESET asíncronos
```

### 2. Contadores binarios

La idea detrás de cualquier contador es tener una secuencia de estados que forma un **ciclo** (S1→S2→…→Sm→S1…). El contador más común es el **binario**, cuyas salidas siguen la secuencia natural: S1="000", S2="001", S3="010", S4="011", S5="100" … S8="111".

#### 2.1. Contadores sincrónicos vs. asíncronos

**Contador por propagación ("ripple counter")** — cada flip-flop T recibe como reloj la salida del anterior:

![[Sistemas Digitales Secuenciales U3 Contador binario por propagacion-20260824151644.png]]

Se llama **asíncrono** porque cada flip-flop tiene una señal de reloj distinta, así que los cambios ocurren en momentos diferentes (con retardo acumulado). El flip-flop T de este diagrama puede implementarse con un flip-flop D.

La alternativa **sincrónica** (todos los flip-flops comparten una única señal de reloj, con lógica combinacional adicional calculando el estado siguiente de cada bit) es más compleja de diseñar pero **más recomendable**, porque los cambios en todas las salidas son simultáneos.

#### 2.2. Contadores MSI (circuitos comerciales)

**74x163** — contador binario de 4 bits con funciones extra:
- **CLR** (reinicio *sincrónico*): fuerza la cuenta a cero en la siguiente transición de reloj.
- **LD** (carga paralela): en la transición, el contador toma el valor binario presente en las entradas A, B, C, D.
- **ENP y ENT** (habilitación de conteo): ambas deben estar activas para que el contador cuente.

Internamente, compuertas combinacionales calculan el valor de las entradas D de cada flip-flop según qué función esté seleccionada (CLR_L=1, LD_L=1, ENP=1, ENT=1 ⇒ conteo binario normal).

**74x169** — variante con entrada **UP/DN**: en 1 cuenta ascendente (0000→0001→…→1111→0000); en 0 cuenta descendente (0000→1111→1110→…→0000). Cambiar esta entrada en cualquier momento cambia el sentido de la cuenta desde ese punto.

#### 2.3. Reinicio, carga paralela, conteo ascendente/descendente

- **Reinicio**: fuerza el estado siguiente al estado inicial. Puede ser **sincrónico** (se modifica la ecuación de estado siguiente) o **asíncrono** (si el flip-flop usado tiene esa capacidad nativa).
- **Carga paralela**: permite llevar el contador a cualquier estado indicado en sus entradas, generalmente de forma sincrónica.
- **Conteo ascendente/descendente**: una entrada de control cambia el sentido del recorrido en la secuencia.

Cualquier contador puede incorporar estas funciones, pero implica modificar su implementación; por eso los diagramas de estados varían según qué funciones se agregaron.

#### 2.4. Contadores en VHDL

Contador binario simple (requiere las librerías `IEEE.STD_LOGIC_ARITH` y `IEEE.STD_LOGIC_UNSIGNED`; con N bits se obtienen $2^N$ estados — siempre potencia de 2):

```vhdl
Qs <= Qs + '1' when CLK'event and CLK='1';
```

**Con reinicio asíncrono:**
```vhdl
Qs <= (others => '0') when RESET='1' else
      Qs + '1' when CLK'event and CLK='1';
```

**Con reinicio sincrónico:**
```vhdl
D  <= (others => '0') when RESET='1' else Qs + '1';
Qs <= D when CLK'event and CLK='1';
```

**Con carga paralela sincrónica:**
```vhdl
D  <= DatoIN when LOAD='1' else Qs + '1';
Qs <= D when CLK'event and CLK='1';
```

**Con carga paralela sincrónica y reinicio asíncrono:**
```vhdl
D  <= DatoIN when LOAD='1' else Qs + '1';
Qs <= (others => '0') when RESET='1' else D when CLK'event and CLK='1';
```

**Con conteo ascendente/descendente (y reinicio asíncrono):**
```vhdl
D  <= Qs + '1' when UP_DN='1' else Qs - '1';
Qs <= (others => '0') when RESET='1' else D when CLK'event and CLK='1';
```

**Con `process`** (técnica avanzada; el profesor no la recomienda mientras se está aprendiendo VHDL, porque dentro de un proceso las señales no cambian de valor hasta que termina toda su ejecución — esto generó errores de lógica al intentar bloquear ciertos estados por condición, corregidos hasta ajustar bien las comparaciones):
```vhdl
process (CLK)
begin
  if (CLK'event and CLK='1') then
    if (UP_DN='1') then
      Qs <= Qs + '1';
    else
      Qs <= Qs - '1';
    end if;
  end if;
end process;
```

> **Nota (14 de noviembre):** al intentar limitar la cuenta con condiciones tipo `if cuenta = 10 then cuenta <= 0`, el primer intento no funcionó porque, dentro de un proceso, las señales conservan su valor anterior durante toda la ejecución del proceso y sólo se actualizan al terminar; hubo que revisar cuidadosamente en qué estado exacto (9 en vez de 10, 0 en vez de 15) debía dispararse la condición.

### 3. Registros de desplazamiento

Conexión de varios flip-flops (similar a un registro), pero el dato se **desplaza** de un flip-flop al siguiente en cada transición de reloj.

#### 3.1. Tipos de configuración

Según cómo se conectan entrada y salida:

1. Entrada serie – Salida serie
2. Entrada serie – Salida paralela
3. Entrada paralela – Salida serie
4. Entrada paralela – Salida paralela

Cuando la entrada es paralela se necesita una señal de control para elegir si el estado siguiente se **carga en paralelo** (como en los contadores) o se obtiene por **desplazamiento**.

#### 3.2. Conversión serie ↔ paralelo

La aplicación más común de los registros de desplazamiento es la conversión **paralelo→serie** (para transmitir por un protocolo serie) y **serie→paralelo** (para recibir).

#### 3.3–3.4. Contadores en anillo / Contadores Johnson

*Estos dos temas aparecen listados en el índice de los apuntes pero no llegaron a desarrollarse por escrito en las notas de clase disponibles — quedan pendientes de repasar en el libro de texto (Wakerly) o en la grabación de clase.*

#### 3.5. Registros de desplazamiento en VHDL

**Desplazamiento a la izquierda** (el bit nuevo entra por el lado menos significativo), registro `Qs(3 downto 0)`:
```vhdl
Qs <= Qs(2 downto 0) & SERIN when CLK'event and CLK='1';
```

**Desplazamiento a la derecha:**
```vhdl
Qs <= SERIN & Qs(3 downto 1) when CLK'event and CLK='1';
```

Para otra cantidad de bits basta redeclarar `Qs` y ajustar la numeración, por ejemplo un registro de 8 bits con desplazamiento a la derecha:
```vhdl
-- Qs: vector (7 downto 0)
Qs <= SERIN & Qs(7 downto 1) when CLK'event and CLK='1';
```

---

## Notas de proyecto (pizarrón)

El archivo *"Fotos - pizarrón.pdf"* contiene fotografías del pizarrón que, en su mayoría (≈14 de 18 páginas), corresponden al desarrollo de un **proyecto de curso** (no a teoría nueva de las unidades), así que se resumen aquí aparte:

- **12 de agosto — Acuerdos de clase**: tolerancia de 10 min, fechas de entrega de tareas (con posibilidad de identificar problemas hasta 2 días antes), reglas sobre comida y uso de celular en clase, y tolerancia de 2 semanas (calificando sobre 7) para la entrega de prácticas.
- **19 de agosto — Lluvia de ideas de proyectos**: opciones de práctica con buzzer/LED, teclado matricial, matriz de LEDs + SPI y LCD, bajo la idea de "divide y vencerás" (bloques: música/animación → matriz LED + teclado matricial → LCD).
- **20–27 de agosto — Práctica #3: sistema secuencial para leer un teclado matricial.** Se diseñó una máquina de estados de **rastreo (scanning)** que activa una fila a la vez con codificación *one-hot* (ciclo de estados "1222"→"2122"→"2212"→"2221"…), usando un contador incrementado en cada flanco de reloj (`cuenta <= cuenta + '1' when CLK'event and CLK='1' and EN='0';`). Requisitos definidos en clase: usar un oscilador como CLK, agregar resistencias *pull-down* en las salidas leídas del teclado, detener el rastreo al detectar un botón oprimido, codificar la tecla presionada y mostrarla en LEDs, y evitar poner resistencias en los pines que van hacia el teclado. Se revisaron también las restricciones de FPGA (Spartan-6) en UCF, ej. `NET Z[0] LOC=P119 | IOSTANDARD=LVCMOS33 | DRIVE=8 | SLEW=FAST | PULLUP;`.
- **28 de agosto – 4 de septiembre — Divisor de frecuencia para generar tonos (buzzer).** Se repasó la relación frecuencia-periodo-amplitud aplicada a notas musicales (ej. Do ≈ 261.63 Hz / 3.822 ms, Si ≈ 493.88 Hz, Do agudo ≈ 523.26 Hz) y cómo obtener esas frecuencias dividiendo un oscilador de 100 MHz con un contador: se calcula cuántos ciclos de reloj (a 10 ns cada uno) corresponden a medio periodo de la nota deseada, y se compara el contador contra ese valor para invertir la salida (generar la onda cuadrada del tono). El mismo patrón se usó para bajar de 100 MHz a una frecuencia visible en LEDs (ej. dividiendo entre ~80,000 o ~160,000 para pasar de µs a ms perceptibles).
- **10 de septiembre — VHDL del proyecto**: lógica de estado siguiente y de salida para controlar el buzzer según el estado actual comparado contra el conteo límite y la entrada EN, con variantes revisadas en clase (`siguiente <= estado_actual + '1' when estado_actual < d"159999" else d"0";`, `buzzer <= '0' when estado_actual < d"80000" else '1';`, etc.).
- **9 y 17 de septiembre** — repasos de teoría ya cubierta en las unidades (estructura de máquina de estados; comparación flip-flop D vs. latch D) y una fotografía del **índice completo del curso** escrito en el pizarrón, que coincide con la estructura de Unidades I, II y III de este apunte.

---

## Notas de examen / puntos clave

- **Combinacional vs. secuencial**: la diferencia es si la salida depende sólo de las entradas actuales o también de una historia de entradas pasadas resumida en el **estado**.
- **Latch vs. flip-flop**: el latch reacciona a **niveles** (valor de sus entradas en todo momento); el flip-flop reacciona a **flancos** de reloj (transición, no valor).
- El latch S-R con NOR **nunca** puede almacenar el estado inválido (S=1,R=1) como memoria estable; en VHDL comportamental sí se puede controlar ese caso explícitamente.
- Con flip-flops D, la ecuación de excitación siempre es directa: **Q\* = D**, lo que simplifica mucho la síntesis de máquinas de estado comparado con otros flip-flops (JK, T).
- Estructura universal de toda máquina de estados: **lógica de estado siguiente (combinacional) → memoria de estado (secuencial) → lógica de salida (combinacional)**, con el estado actual retroalimentado hacia la lógica de estado siguiente.
- **Moore**: salida depende sólo del estado. **Mealy**: salida depende también de las entradas actuales (puede reaccionar sin esperar el reloj).
- El **orden de diseño** es inverso al de análisis: primero se plantea el problema y se llega a las ecuaciones; en análisis se parte del circuito y se llega al comportamiento.
- La **minimización** y la **asignación de estados** son pasos opcionales/con múltiples soluciones válidas — no hay una única respuesta correcta, pero las reglas de Wakerly (bits que cambian mínimo, significado por bit, valor inicial accesible por reset) tienden a producir mejores circuitos.
- Contador **asíncrono (ripple)**: un solo flip-flop conectado en cascada al reloj del siguiente — simple pero con retardo acumulado. Contador **sincrónico**: una sola señal de reloj para todos los flip-flops, más rápido y preferido en la práctica.
- Un **registro** es, en esencia, "varios flip-flops D con el mismo reloj"; un **registro de desplazamiento** es igual pero conectando la salida de cada flip-flop a la entrada del siguiente en vez de compartir la entrada D.
- Los contadores en anillo y Johnson (Unidad III, temas 3.3–3.4) quedaron pendientes de repaso: no hay contenido desarrollado en los apuntes de clase disponibles.
