# Lenguaje Ensamblador — Microprocesadores ARM

Resumen de: *Unidad I: Microprocesadores ARM* · *Unidad III: Puertos y Funciones Especiales* — cursado sobre el microcontrolador **STM32F401CxUx** (núcleo ARM Cortex-M4).

---

## Unidad I: Microprocesadores ARM y Lenguaje Ensamblador

### I.1 Arquitectura de la familia ARM Cortex

Los procesadores de la familia ARM son de los más distribuidos del mercado; conforman el "corazón" de la mayoría de los gadgets vendidos actualmente (iPad, teléfonos y tabletas Android, Samsung Galaxy, etc.). Frente a competidores como Intel, ofrecen:

- **Bajo consumo** (diseñados con un número de transistores muy reducido).
- Arquitectura de diseño más **moderna**.
- **Menor costo**.

**ARM** = *Advanced RISC Machine* (originalmente *Acorn RISC Machine*) — arquitectura **RISC** (*Reduced Instruction Set Computer*) de **32 bits** desarrollada por ARM Holdings. Concebida originalmente por Acorn Computers para computadoras personales; los primeros productos basados en ARM fueron los Acorn Archimedes (1987). Es el conjunto de instrucciones de 32 bits más ampliamente utilizado en unidades producidas — en 2005 el 98 % de los teléfonos móviles usaba al menos un procesador ARM, y desde 2009 ARM representa el 90 % de los procesadores RISC de 32 bits. Es una **arquitectura licenciable**: empresas como Apple, Intel, NVIDIA, Qualcomm, Samsung, Sony y Texas Instruments cuentan con licencia ARM.

#### Familias clásicas

| Familia | Lanzamiento | Tecnología | Aplicaciones típicas |
|---|---|---|---|
| **ARM7** | 1994 | 800 nm, 33 MHz | Teléfonos móviles, agendas, impresoras, cámaras, PDAs |
| **ARM9** | 1997 | 250 nm, 160 MHz | Teléfonos móviles, smartphones, decodificadores de TV |
| **ARM11** | 2002 | 130 nm, 533 MHz | Cámaras digitales, smartphones, e-book readers, media centers |

#### Familia Cortex (embebidos)

| Familia | Lanzamiento | Objetivo / características |
|---|---|---|
| **Cortex-M** | 2004 | Más prestaciones a menor precio; conectividad, reutilización de código, eficiencia energética. Electrodomésticos, automoción, IoT, control. Pipeline de 3 etapas, ejecución determinista, muy bajo consumo, código denso (Thumb-2), interrupciones de muy baja latencia (NVIC hasta 256 niveles de prioridad). |
| **Cortex-R** | 2006 | Altas prestaciones para sistemas empotrados con restricciones de **tiempo real**. Superescalar, ejecución determinista. |
| **Cortex-A** | — | Dispositivos con **SO completo** y aplicaciones de usuario. |

---

### I.2 Bloques Funcionales y Organización de la Memoria

Los procesadores Cortex-M3/M4 tienen direccionamiento de **32 bits** (hasta 4 GB de memoria), bus **AHB-Lite**, soporte little-endian y big-endian, y una **MPU** (Memory Protection Unit) con 8 regiones programables.

La memoria se organiza en un mapa con distintas áreas:

1. **Código (Flash ROM)** — almacena las instrucciones del programa.
2. **SRAM** — datos en ejecución y la pila.
3. **Registros de periféricos** — espacio reservado para interactuar con hardware.
4. **Memoria externa** (si está disponible) — expansión de almacenamiento.

Ejemplo de distribución típica en un Cortex-M genérico:

| Dirección de memoria | Contenido |
|---|---|
| `0x0000_0000 – 0x1FFF_FFFF` | Memoria Flash (Código) |
| `0x2000_0000 – 0x3FFF_FFFF` | RAM (Datos y Pila) |
| `0x4000_0000 – 0x5FFF_FFFF` | Registros de Periféricos |
| `0x6000_0000 – 0x7FFF_FFFF` | Memoria Externa |
| `0xE000_0000 – 0xE00F_FFFF` | Registros del sistema |

> El mapa de memoria específico de cada periférico (GPIO, timers, ADC, USART, etc.) se detalla en el mapa de registros de la Unidad III, más abajo.

#### Little-Endian vs. Big-Endian

Si el bus de datos es de 32 bits, el microcontrolador es de 32 bits. El orden en que se almacenan los bytes de una palabra en memoria depende del formato:

![[Pasted image 20250205091653.png]]

![[Pasted image 20250205091702.png]]

- **Big-Endian**: el byte más significativo se guarda en la dirección más baja.
- **Little-Endian**: el byte menos significativo se guarda en la dirección más baja (es el usado por defecto en la mayoría de los micros ARM Cortex-M).

---

### I.3 Tipos de Direccionamiento

ARM Cortex permite varios métodos para acceder a memoria. Conviene recordar que el juego de instrucciones tiene dos anchos posibles: **Thumb (16 bits)** y **ARM (32 bits)**.

**Inmediato:** el valor está contenido directamente en la instrucción.

```asm
; 16 bits (Thumb)
MOV R0, #0xBABE
MOV R0, #0b1000

; 32 bits (ARM) — para constantes grandes se usa el pseudo-LDR
LDR R0, =0xFEEDBABE
LDR R0, =1000000000
```

**Directo:** se accede a una dirección fija de memoria.

```asm
LDR R2, [0x2000001F]
```

**Indirecto:** se usa un registro como puntero.

```asm
tabla EQU 0x2000001F
    ...
LDR R0, =tabla
STR R1, [R0]      ; STR = Store Register
```

**Indexado:** además de acceder a la ubicación apuntada por el registro base, se puede acceder a una ubicación desplazada (*offset*) desde ese puntero. El offset puede ser:

- Un valor inmediato **sin signo de 12 bits** (0 – 4095 bytes).
- Un registro, opcionalmente desplazado por un valor inmediato (sumado o restado al registro base).
- Prefijado con `+` (por defecto) o `-`.

El offset se puede aplicar:

- **Antes** de la transferencia → direccionamiento **pre-indexado** (opcionalmente auto-incrementando el registro base al terminar la instrucción con `!`).
- **Después** de la transferencia → direccionamiento **post-indexado** (el registro base se auto-incrementa siempre).

##### Ejemplo pre-indexado

Suponiendo un arreglo cuyo primer elemento es apuntado por `R0`, y `r1` es el elemento que queremos (offset), con `R1 = 0x00000008`:

```asm
LDR R2, [R0, R1, LSL #2]   ; indexado con desplazamiento por registro
LDR R2, [R1, #0x08]        ; indexado con offset inmediato — R1 NO cambia
```

![[Pasted image 20250205092215.png|335]]

##### Ejemplo post-indexado

Para recorrer un arreglo completo (por ejemplo, para sumar todos sus elementos) se usa direccionamiento post-indexado dentro de un lazo. `r1` es la dirección del elemento actual (inicialmente igual a `r0`); se recomienda usar otro registro que marque la dirección final para terminar el loop correctamente:

```asm
LDR R2, [R1], #4     ; se lee [R1] y LUEGO R1 = R1 + 4
```

![[Pasted image 20250205092330.png|482]]

*Se queda* (pre-indexado, `R1` no cambia): `LDR R2, [R1, #0x08]` con `R1 = 0x2000_0000` → siempre lee del mismo lugar.
*Se cambia* (post-indexado): `LDR R2, [R1], #0x08` con `R1 = 0x2000_0000` → tras la instrucción `R1 = 0x2000_0008`.

#### Pila y uso de la memoria (Stack)

- La **pila (stack)** se usa para almacenar datos temporales y direcciones de retorno de funciones.
- Se maneja con el registro **SP** (*Stack Pointer*, R13).
- En ARM Cortex-M la pila crece hacia **direcciones más bajas** (full descending stack).

---

### I.4 Registros Especiales y Proceso de Ensamblado

El procesador ARM/Cortex-M tiene un total de **37 registros físicos** repartidos en bancos parcialmente superpuestos; el modo de procesador activo controla qué banco está visible. En cualquier momento son visibles: 15 registros de propósito general (R0–R14), uno o dos registros de estado, y el contador de programa.

![[Pasted image 20250205093322.png]]

| Grupo | Registros | Función |
|---|---|---|
| Propósito general (bajos) | R0 – R7 | Datos temporales, accesibles desde Thumb |
| Propósito general (altos) | R8 – R12 | Datos temporales |
| Stack Pointer | **SP (R13)** | Apunta a la última posición ocupada en la pila. En Cortex-M hay dos: **MSP** (*Main Stack Pointer*, modo privilegiado) y **PSP** (*Process Stack Pointer*, modo usuario) |
| Link Register | **LR (R14)** | Guarda la dirección de retorno de una subrutina (llamadas con `BL`) |
| Program Counter | **PC (R15)** | Dirección de la siguiente instrucción; se incrementa automáticamente cada ciclo, o se puede escribir directamente para cambiar el flujo |
| Estado | **PSR**, PRIMASK, FAULTMASK, BASEPRI | Registros de estado y de máscara de prioridad de interrupciones |

Ejemplo de manipulación de la pila:

```asm
PUSH {R0, R1, R2}
POP  {R0, R1, R2}
```

#### Registro de Estado del Programa (PSR)

El PSR combina tres vistas del mismo registro de 32 bits:

- **APSR** — *Application Program Status Register*
- **IPSR** — *Interrupt Program Status Register*
- **EPSR** — *Execution Program Status Register*

![[Lenguaje Ensamblador U1 Formato PSR APSR IPSR EPSR-20260824154829.png]]

**APSR — banderas de condición (CPSR "clásico")**

| Bit | Bandera | Significado |
|---|---|---|
| 31 | **N** (Negative) | 1 si el resultado de la operación fue negativo |
| 30 | **Z** (Zero) | 1 si el resultado fue cero |
| 29 | **C** (Carry/borrow) | 1 si hubo acarreo (suma) o NO hubo préstamo (resta) |
| 28 | **V** (Overflow) | 1 si hubo desbordamiento aritmético con signo |
| 27 | **Q** (Sticky saturation) | 1 si una instrucción SSAT/USAT saturó el resultado (se limpia por software) |
| 26:0 | — | Reservado |

**IPSR — `ISR_NUMBER` (bits 8:0)**: número de la excepción actualmente en curso. Algunos valores: `0` Thread mode, `2` NMI, `3` Hard fault, `4` Memory management fault, `5` Bus fault, `6` Usage fault, `11` SVCall, `14` PendSV, `15` SysTick, `16+` IRQ0, IRQ1, …

**EPSR**: contiene el bit **T** (modo Thumb) y los bits **ICI/IT** (estado de instrucciones interrumpibles-continuables / bloque IT).

#### Modos de operación del procesador

- **Thread mode**: ejecuta software de aplicación (modo normal).
- **Handler mode**: maneja excepciones e interrupciones.
- Dos niveles de acceso: **Privilegiado** (acceso total al sistema) y **Usuario** (acceso restringido).
- Adicionalmente, en la arquitectura ARM clásica existen modos con banco de registros propio (User, System, Supervisor, Abort, Undefined, Interrupt, Fast Interrupt):

![[Pasted image 20250205093240.png]]

#### Proceso de ensamblado (Keil MDK-ARM)

Transforma el código fuente en lenguaje ensamblador en código objeto ejecutable por el microprocesador. En Keil el programa se organiza en:

- **Sección de datos**: variables, constantes.
- **Sección de código**: instrucciones que ejecuta el procesador.

---

### I.5 Estructura del Programa y Directivas

Estructura básica de un programa en ensamblador ARM:

```asm
TTL Nombre_para_reconocer_programa   ; opcional: identifica el programa

;-------------------------------------------------------------------
; Área de datos
;-------------------------------------------------------------------
AREA nombre_de_mis_datos, DATA, READWRITE
    ; declaración de datos y variables

;-------------------------------------------------------------------
; Área de código
;-------------------------------------------------------------------
AREA nombre_de_mi_código, CODE, READONLY
ENTRY                   ; marca la primera instrucción a ejecutar
EXPORT main             ; exporta main para el archivo startup de la tarjeta
main
    ; sentencias de nuestro código
aqui B aqui              ; ciclo infinito

END
```

#### Directivas del ensamblador (Keil MDK-ARM)

| Directiva | Función |
|---|---|
| `AREA` / `SECTION` | Define una sección de memoria (código, datos, o áreas especiales) |
| `ENTRY` | Indica el punto de entrada del programa (primera instrucción a ejecutar) |
| `RN` | Define un nombre alternativo (alias) para un registro |
| `EQU` | Equipara un símbolo a una constante numérica |
| `DCB` / `DCD` | Define una secuencia de bytes (`DCB`) o de palabras de 32 bits (`DCD`) |
| `ALIGN` | Alinea la ubicación actual a un límite especificado, rellenando con ceros |
| `SPACE` | Reserva un bloque de memoria |

---

### I.6 Juego de Instrucciones: Modos Thumb y ARM

| | **Modo ARM** | **Modo Thumb** |
|---|---|---|
| Ancho | Instrucciones de 32 bits | Instrucciones de 16 bits (Thumb-2 añade algunas de 32 bits) |
| Ventajas | Mayor complejidad y potencia; más flexible para operaciones complejas | Código compacto, ahorro de memoria; ideal para embebidos con recursos limitados |
| Desventajas | Mayor tamaño de código (memoria limitada) | Menos instrucciones disponibles; a veces menor rendimiento |
| Cuándo usarlo | Se requiere más procesamiento y hay memoria suficiente | Restricciones de memoria o cuando el tamaño del código es crítico |

El cambio entre modos ARM ↔ Thumb se realiza con la instrucción `BX` (o `BLX`), según el bit T (LSB) del registro/dirección destino.

---

### I.7 Set de Instrucciones ARM/Thumb

#### Instrucciones aritméticas

```asm
ADD  <destino>, <operando1>, <operando2>   ; suma
SUB  <destino>, <operando1>, <operando2>   ; resta
MUL  <destino>, <operando1>, <operando2>   ; multiplica (resultado 32 bits)
UDIV <destino>, <operando1>, <operando2>   ; división sin signo
SDIV <destino>, <operando1>, <operando2>   ; división con signo
```

- **Operandos inmediatos**: muchas instrucciones aritméticas admiten una constante inmediata directamente en la instrucción.
- **Flags y condiciones**: variantes como `ADDS`/`SUBS` actualizan el registro de estado (APSR/CPSR) reflejando condiciones *zero*, *carry*, etc., útiles para instrucciones condicionales posteriores.
- `MLA`/`MLS` — **MAC** (*Multiply and Accumulate*): `MLA Rd, Rn, Rm, Ra ; Rd = Ra + Rn*Rm` y `MLS Rd, Rn, Rm, Ra ; Rd = Ra − Rn*Rm`.
- `SMULL`/`SMLAL`/`UMULL`/`UMLAL` — multiplicaciones de 32×32 con resultado de **64 bits** (con y sin signo).

#### Instrucciones lógicas

```asm
AND <destino>, <operando1>, <operando2>   ; AND bit a bit
ORR <destino>, <operando1>, <operando2>   ; OR bit a bit
EOR <destino>, <operando1>, <operando2>   ; XOR bit a bit
```

`BIC` (*Bit Clear*) limpia los bits indicados por una máscara (`Rd = Rn AND NOT operando2`).

#### Instrucciones de transferencia de datos

```asm
MOV  <destino>, <origen>      ; copia entre registros o carga un inmediato
MOVS R4, R0                   ; igual que MOV pero actualiza APSR
MVN  R3, R7                   ; mueve el valor NEGADO (NOT bit a bit)
MRS  R7, PRIMASK              ; copia un registro especial a un registro normal
MSR  CONTROL, R2              ; copia un registro normal a un registro especial
MOVW R6, #0x1234              ; carga constante de 16 bits en la mitad baja
MOVT R6, #0x8765               ; carga constante de 16 bits en la mitad alta
```

`LDR` (*Load Register*) — carga un valor de memoria en un registro:

```asm
LDR <destino>, [<registro_base>{, <desplazamiento>}]
```

`STR` (*Store Register*) — almacena el contenido de un registro en memoria:

```asm
STR <fuente>, [<registro_base>{, <desplazamiento>}]
```

`<destino>`/`<fuente>`: registro implicado · `<registro_base>`: registro con la dirección base · `<desplazamiento>` (opcional): inmediato o registro que se suma/resta a la base.

#### Instrucciones de desplazamiento y rotación

```asm
ASR Rd, Rn, #inmed   ; Rd = Rn >> inmed   (desplazamiento aritmético a la derecha)
LSL Rd, Rn, #inmed   ; Rd = Rn << inmed   (desplazamiento lógico a la izquierda)
LSR Rd, Rn, #inmed   ; Rd = Rn >> inmed   (desplazamiento lógico a la derecha)
ROR Rd, Rn           ; Rd rotado por Rn   (rotación a la derecha)
RRX Rd, Rn           ; {C, Rd} = {Rn, C}  (rotación extendida por el carry)
```

Ejemplo de rotación (ROR) sobre un inmediato de 8 bits codificado a 32:

```asm
MOV R0, #0x0F00000000
; IMM(ROTR4): 0x0F ROR 4 -> 0xF000000000000000
; ROR 4 sobre 0x0F00000000000000 -> 0x0F00000000000000
```

#### Instrucciones de control de flujo (salto)

```asm
B  <etiqueta>       ; salto incondicional
B.W <etiqueta>      ; salto incondicional de 32 bits (rango > ±2 KB)
BX <Rm>             ; branch and exchange: salta y puede cambiar entre modo ARM/Thumb (bit T de Rm)
BL <etiqueta>       ; branch with link: guarda la dirección de retorno en LR (R14)
BLX <Rm>            ; branch with link and exchange: además actualiza el bit T con el LSB de Rm
CMP Rn, Rm          ; compara (actualiza flags, no guarda resultado)
```

Las ramas condicionales llevan un **sufijo** que evalúa las banderas del APSR:

| Sufijo | Condición | Banderas (APSR) |
|---|---|---|
| `EQ` | Igual | Z = 1 |
| `NE` | Distinto | Z = 0 |
| `CS`/`HS` | Carry set / mayor o igual sin signo | C = 1 |
| `CC`/`LO` | Carry clear / menor sin signo | C = 0 |
| `MI` | Negativo | N = 1 |
| `PL` | Positivo o cero | N = 0 |
| `VS` | Overflow | V = 1 |
| `VC` | Sin overflow | V = 0 |
| `HI` | Mayor sin signo | C = 1 y Z = 0 |
| `LS` | Menor o igual sin signo | C = 0 ó Z = 1 |
| `GE` | Mayor o igual con signo | N == V |
| `LT` | Menor con signo | N != V |
| `GT` | Mayor con signo | Z = 0 y N == V |
| `LE` | Menor o igual con signo | Z = 1 ó N != V |

---

### I.8 Tabla de Referencia Rápida — Set de Instrucciones ARM/Thumb

*(convertida de las tablas de referencia del curso; útil como acordeón para el examen)*

**Operaciones aritméticas** (sufijos opcionales omitidos):

| Instrucción | Operación | Descripción |
|---|---|---|
| `ADD Rd, Rn, Rm` / `ADD Rd, Rn, #imm` | `Rd = Rn + Rm` | Suma |
| `ADC Rd, Rn, Rm` | `Rd = Rn + Rm + carry` | Suma con acarreo |
| `ADDW Rd, Rn, #imm` | `Rd = Rn + #imm` (12 bits) | Suma con inmediato de 12 bits |
| `SUB Rd, Rn, Rm` / `SUB Rd, #imm` | `Rd = Rn − Rm` | Resta |
| `SBC Rd, Rn, Rm` | `Rd = Rn − Rm − borrow` | Resta con préstamo |
| `SUBW Rd, Rn, #imm` | `Rd = Rn − #imm` (12 bits) | Resta con inmediato de 12 bits |
| `RSB Rd, Rn, #imm` / `RSB Rd, Rn, Rm` | `Rd = #imm − Rn` / `Rd = Rm − Rn` | Resta invertida |
| `MUL Rd, Rn, Rm` | `Rd = Rn * Rm` | Multiplicación (resultado 32 bits) |
| `UDIV` / `SDIV Rd, Rn, Rm` | `Rd = Rn / Rm` | División sin/con signo |
| `MLA Rd, Rn, Rm, Ra` | `Rd = Ra + Rn*Rm` | MAC de 32 bits |
| `MLS Rd, Rn, Rm, Ra` | `Rd = Ra − Rn*Rm` | Multiplicación con resta |
| `SMULL/SMLAL RdLo, RdHi, Rn, Rm` | `{RdHi,RdLo} = Rn*Rm` | MAC 32×32→64, con signo |
| `UMULL/UMLAL RdLo, RdHi, Rn, Rm` | `{RdHi,RdLo} = Rn*Rm` | MAC 32×32→64, sin signo |

**Desplazamientos y rotaciones** (sufijo "S" opcional omitido):

| Instrucción | Operación | Descripción |
|---|---|---|
| `ASR Rd, Rn, #imm` | `Rd = Rn >> imm` | Desplazamiento aritmético a la derecha |
| `LSL Rd, Rn, #imm` | `Rd = Rn << imm` | Desplazamiento lógico a la izquierda |
| `LSR Rd, Rn, #imm` | `Rd = Rn >> imm` | Desplazamiento lógico a la derecha |
| `ROR Rd, Rn` | `Rd` rotado por `Rn` | Rotación a la derecha |
| `RRX Rd, Rn` | `{C,Rd} = {Rn,C}` | Rotación extendida por carry |

**Transferencia de datos dentro del procesador:**

| Instrucción | Dest | Fuente | Operación |
|---|---|---|---|
| `MOV` | R4 | R0 | Copia R0 → R4 |
| `MOVS` | R4 | R0 | Copia y actualiza APSR |
| `MRS` | R7 | PRIMASK | Copia registro especial → registro normal |
| `MSR` | CONTROL | R2 | Copia registro normal → registro especial |
| `MOV` / `MOVS` | R3 | `#0x34` | Carga inmediato (con/sin actualización de flags) |
| `MOVW` | R6 | `#0x1234` | Carga constante de 16 bits (mitad baja) |
| `MOVT` | R6 | `#0x8765` | Carga constante de 16 bits en la mitad alta |
| `MVN` | R3 | R7 | Mueve el valor negado de R7 |

**Acceso a memoria según tamaño de dato:**

| Tipo de dato | Load (leer memoria) | Store (escribir memoria) |
|---|---|---|
| 8 bits sin signo | `LDRB` | `STRB` |
| 8 bits con signo | `LDRSB` | `STRB` |
| 16 bits sin signo | `LDRH` | `STRH` |
| 16 bits con signo | `LDRSH` | `STRH` |
| 32 bits | `LDR` | `STR` |
| Múltiple 32 bits | `LDM` | `STM` |
| Doble palabra (64 bits) | `LDRD` | `STRD` |
| Operaciones de pila (32 bits) | `POP` | `PUSH` |

**Saltos incondicionales y llamadas a función:**

| Instrucción | Operación |
|---|---|
| `B <etiqueta>` / `B.W <etiqueta>` | Salto a etiqueta; `B.W` fuerza versión de 32 bits para rango > ±2 KB |
| `BX <Rm>` | Salta a la dirección en `Rm`; el bit 0 de `Rm` fija el modo de ejecución (debe ser 1: Cortex-M solo soporta Thumb) |
| `BL <etiqueta>` | Salta y guarda la dirección de retorno en `LR` |
| `BLX <Rm>` | Salta a `Rm`, guarda retorno en `LR` y actualiza el bit T con el LSB de `Rm` |

---

### I.9 Programas en Línea Recta y con Lazos

**Programas en línea recta**: ejecución secuencial, sin saltos ni bucles — cada instrucción se ejecuta una sola vez en el orden en que aparece. Sirven para cálculos o procesos sencillos y predecibles, y como base para comprender la secuencia de operaciones en ensamblador.

**Programas con lazos (bucles)**: contienen bloques de instrucciones que se repiten mientras se cumpla una condición, usando `CMP` (comparar) y saltos condicionales (`BEQ`/`BNE`) junto con un salto incondicional (`B`) para cerrar el ciclo. Permiten procesar arreglos, acumular sumas, contar iteraciones, etc.

```asm
loop
    ADD R0, R0, #1
    CMP R0, #10
    BNE loop
```

**Buenas prácticas:** distinguir cuándo basta un programa en línea recta y cuándo se necesitan lazos; controlar bien las comparaciones y saltos condicionales para evitar bucles infinitos; comentar cada sección, en especial índices y punteros dentro de bucles.

---

### I.10 Manipulación de Datos y Operaciones Booleanas

La manipulación de datos a nivel de bits permite configurar registros de control, activar/desactivar funciones (habilitar periféricos), enmascarar/extraer bits, y optimizar recursos en sistemas embebidos. Se apoya en las operaciones booleanas (`AND`, `ORR`, `EOR`) y en las instrucciones de desplazamiento/rotación (`LSL`, `LSR`, `ROR`).

#### Máscara AND — filtro y delimitador

`AND` compara bit a bit; el resultado es 1 solo si **ambos** bits son 1. Funciona como un colador: los bits que se quieren **conservar** llevan un 1 en la máscara, y los que se quieren **borrar** llevan un 0. Útil para enmascarar/extraer bits, limpiar bits específicos, o acotar un valor por debajo de cierta cantidad.

```asm
AND R0, R1, #0xFF   ; conserva solo el byte bajo de R1
AND R0, R1, #3      ; limita el valor de R1 al rango 0–3
```

#### Máscara OR — la cinta del pintor

`ORR` da 1 si **al menos uno** de los bits es 1. Funciona como el *masking tape*: protege (deja intactos) los bits en 0 de la máscara y **activa** (fuerza a 1) los bits en 1, sin afectar a los demás.

```asm
ORR R2, R2, #0x10   ; activa el bit 4 sin tocar el resto
```

#### Máscara XOR — igualdad y negador discrecional

`EOR` da 1 si los bits comparados son **diferentes**. Tiene dos usos destacados: comparaciones múltiples en un solo ciclo de reloj (¿son iguales dos valores? → XOR = 0 en todos los bits), y hacer un **NOT selectivo** a nivel de bit (invertir solo los bits marcados con 1 en la máscara).

```asm
EOR R3, R3, #0x01   ; invierte (toggle) el bit 0
```

Aplicaciones típicas: lógica de videojuegos, llaves de acceso, control de propiedades dinámicas, detección de diferencias entre datos.

**Conclusión:** las operaciones booleanas modifican datos a nivel de bit de forma precisa — cruciales para configurar hardware (registros de periféricos) y para el manejo eficiente de datos en sistemas embebidos.

---
---

## Unidad III: Puertos y Funciones Especiales

> Objetivos: escribir programas en ensamblador que realicen interfaces por puerto **GPIO**, y que hagan uso del puerto **Serial** y de los **Timers** para resolver un problema de hardware.

Contenido: **(1)** puertos de propósito general GPIO · **(2)** interrupciones externas · **(3)** modos del Timer · **(4)** uso del ADC · **(5)** uso del puerto Serial (UART).

---

### III.1 Puertos de Propósito General (GPIO)

#### ¿Qué son los GPIO?

Los **GPIO** (*General Purpose Input/Output*) son pines configurables tanto para recibir señales (entrada) como para enviarlas (salida).

- **Función básica:** comunicación digital con dispositivos externos — botones, LEDs, sensores, relés, etc.
- **Flexibilidad:** su configuración es versátil y se adapta a múltiples funciones del sistema embebido.
- **Importancia:** son el puente entre el microprocesador y el entorno físico (leer interruptores/sensores, controlar actuadores) sin necesitar hardware adicional complejo.

#### Arquitectura y mapeo de memoria

En microcontroladores ARM Cortex, los puertos GPIO están **mapeados en memoria**: cada puerto y sus funciones se controlan mediante registros a los que se accede por direcciones predefinidas en el datasheet del dispositivo.

**Registros principales (concepto genérico):**

| Registro | Función |
|---|---|
| **DATA** | Contiene los valores lógicos (0/1) enviados o leídos del puerto |
| **DIR** | Define si un pin es entrada (0) o salida (1) |
| **FUNC** | Configuraciones adicionales: pull-up/pull-down, modos alternativos, etc. |

*Ejemplo de mapeo:* para un puerto `PORTA` con dirección base `0x4001_2000`, `0x4001_2000` podría ser el registro de dirección, `0x4001_2004` el registro de datos, etc. — **las direcciones exactas varían según el microcontrolador**, siempre se debe consultar el datasheet.

#### Mapa de registros por bus — STM32F401 (referencia)

| Dirección | Periférico | Bus |
|---|---|---|
| `0x5000 0000 – 0x5003 FFFF` | USB OTG FS | AHB2 |
| `0x4002 6400 – 0x4002 67FF` | DMA2 | AHB1 |
| `0x4002 6000 – 0x4002 63FF` | DMA1 | AHB1 |
| `0x4002 3C00 – 0x4002 3FFF` | Flash interface register | AHB1 |
| `0x4002 3800 – 0x4002 3BFF` | RCC | AHB1 |
| `0x4002 3000 – 0x4002 33FF` | CRC | AHB1 |
| `0x4002 1C00 – 0x4002 1FFF` | GPIOH | AHB1 |
| `0x4002 1000 – 0x4002 13FF` | GPIOE | AHB1 |
| `0x4002 0C00 – 0x4002 0FFF` | GPIOD | AHB1 |
| `0x4002 0800 – 0x4002 0BFF` | GPIOC | AHB1 |
| `0x4002 0400 – 0x4002 07FF` | GPIOB | AHB1 |
| `0x4002 0000 – 0x4002 03FF` | GPIOA | AHB1 |
| `0x4001 4800 – 0x4001 4BFF` | TIM11 | APB2 |
| `0x4001 4400 – 0x4001 47FF` | TIM10 | APB2 |
| `0x4001 4000 – 0x4001 43FF` | TIM9 | APB2 |
| `0x4001 3C00 – 0x4001 3FFF` | EXTI | APB2 |
| `0x4001 3800 – 0x4001 3BFF` | SYSCFG | APB2 |
| `0x4001 3400 – 0x4001 37FF` | SPI4 | APB2 |
| `0x4001 3000 – 0x4001 33FF` | SPI1 | APB2 |
| `0x4001 2C00 – 0x4001 2FFF` | SDIO | APB2 |
| `0x4001 2000 – 0x4001 23FF` | ADC1 | APB2 |
| `0x4001 1400 – 0x4001 17FF` | USART6 | APB2 |
| `0x4001 1000 – 0x4001 13FF` | USART1 | APB2 |
| `0x4001 0000 – 0x4001 03FF` | TIM1 | APB2 |
| `0x4000 7000 – 0x4000 73FF` | PWR | APB1 |
| `0x4000 5C00 – 0x4000 5FFF` | I2C3 | APB1 |
| `0x4000 5800 – 0x4000 5BFF` | I2C2 | APB1 |
| `0x4000 5400 – 0x4000 57FF` | I2C1 | APB1 |
| `0x4000 4400 – 0x4000 47FF` | USART2 | APB1 |
| `0x4000 4000 – 0x4000 43FF` | I2S3ext | APB1 |
| `0x4000 3C00 – 0x4000 3FFF` | SPI3 / I2S3 | APB1 |
| `0x4000 3800 – 0x4000 3BFF` | SPI2 / I2S2 | APB1 |
| `0x4000 3400 – 0x4000 37FF` | I2S2ext | APB1 |
| `0x4000 3000 – 0x4000 33FF` | IWDG | APB1 |
| `0x4000 2C00 – 0x4000 2FFF` | WWDG | APB1 |
| `0x4000 2800 – 0x4000 2BFF` | RTC & BKP Registers | APB1 |
| `0x4000 0C00 – 0x4000 0FFF` | TIM5 | APB1 |
| `0x4000 0800 – 0x4000 0BFF` | TIM4 | APB1 |
| `0x4000 0400 – 0x4000 07FF` | TIM3 | APB1 |
| `0x4000 0000 – 0x4000 03FF` | TIM2 | APB1 |

#### Configuración y programación de los GPIO

Cada puerto de E/S de propósito general tiene:

- **4 registros de configuración de 32 bits**: `GPIOx_MODER`, `GPIOx_OTYPER`, `GPIOx_OSPEEDR`, `GPIOx_PUPDR`.
- **2 registros de datos de 32 bits**: `GPIOx_IDR` (entrada) y `GPIOx_ODR` (salida).
- **1 registro de set/reset de 32 bits**: `GPIOx_BSRR`.
- **1 registro de bloqueo de 32 bits**: `GPIOx_LCKR`.
- **2 registros de función alterna de 32 bits**: `GPIOx_AFRH` y `GPIOx_AFRL`.

**Características principales:**

- Hasta 16 E/S bajo control por puerto.
- Estados de salida: **push-pull** o **colector abierto** + pull-up/pull-down.
- Salida de datos desde `GPIOx_ODR` (registro) o desde un periférico (función alterna de salida).
- Selección de velocidad de conmutación por cada E/S.
- Estados de entrada: flotante, pull-up/pull-down, analógico.
- Entrada de datos hacia `GPIOx_IDR` (registro) o desde un periférico (función alterna de entrada).
- `GPIOx_BSRR` permite el **acceso de escritura bit a bit** a `GPIOx_ODR` (set/reset sin necesitar read-modify-write).
- `GPIOx_LCKR` permite **congelar** la configuración de E/S una vez definida.
- Función analógica dedicada.
- Hasta 16 funciones alternas (AF) por pin, seleccionables vía `AFRH`/`AFRL`.
- Conmutador rápido: capaz de cambiar de estado cada dos ciclos de reloj.
- Multiplexación de pines flexible: cada pin puede usarse como GPIO puro o como una de varias funciones periféricas.

Pines de depuración tras el reset (en función alterna con pull-up/pull-down por defecto):

| Pin | Función de depuración | Estado tras reset |
|---|---|---|
| PA15 | JTDI | Pull-up |
| PA14 | JTCK/SWCLK | Pull-down |
| PA13 | JTMS/SWDAT | Pull-up |
| PB4 | NJTRST | Pull-up |
| PB3 | JTDO | Flotante |

**Diagrama interno — configuración de salida** (registro de datos, driver push-pull/open-drain, protección con diodos y pull-up/pull-down conmutables):

![[Lenguaje Ensamblador U3 GPIO configuracion de salida-20260824154946.png]]

**Diagrama interno — configuración de entrada** (Schmitt trigger hacia el registro de entrada, con pull-up/pull-down conmutables):

![[Lenguaje Ensamblador U3 GPIO configuracion de entrada-20260824154947.png]]

#### Relojes (Clocks)

Tres fuentes pueden alimentar el reloj de sistema (**SYSCLK**):

- **HSI** — oscilador RC interno de alta velocidad.
- **HSE** — oscilador externo de alta velocidad (cristal/cerámico o fuente externa).
- **PLL** — reloj principal, multiplica la salida de HSI o HSE.

![[Lenguaje Ensamblador U3 Fuentes de reloj HSE-20260824154948.png]]

Dos fuentes de reloj secundarias:

1. **LSI** — RC interno de baja velocidad (~32 kHz): alimenta el *watchdog* independiente y, opcionalmente, el RTC para activación automática desde modo Detención/Espera.
2. **LSE** — cristal externo de baja velocidad (32.768 kHz): opcionalmente alimenta el reloj de tiempo real (RTCCLK).

Cada fuente puede activarse/desactivarse de forma independiente para optimizar el consumo. La señal HSE bypass externa admite hasta 25 MHz (bits `HSEBYP`/`HSEON` en `RCC_CR`); el indicador `HSERDY` señala cuándo el oscilador HSE es estable. Si se usa USB, el PLL debe programarse a 84 MHz para entregar un `USBCLK` de 48 MHz.

---

### III.2 Manejo de Interrupciones Externas

#### Conceptos básicos

**Interrupción:** mecanismo que permite a un dispositivo externo o interno interrumpir la ejecución normal del programa para que el microcontrolador atienda un evento urgente.

- **Asíncrona** — puede ocurrir en cualquier momento, independientemente del flujo del programa principal.
- **Prioritaria** — se asigna un nivel de prioridad para atender la más urgente ante múltiples interrupciones simultáneas.
- **Automática** — al ocurrir, el microcontrolador guarda el estado actual y salta a una rutina de servicio (**ISR**).

**Externas vs. internas:**

- **Externas:** generadas por fuentes fuera del microcontrolador (pulsación de un botón, señal de un sensor, llegada de datos por un puerto).
- **Internas:** generadas por el propio microcontrolador (un timer, eventos de software).

**Ventajas de usar interrupciones:** el microcontrolador responde de inmediato a eventos importantes sin necesidad de *polling* continuo, y el CPU puede ejecutar otras tareas mientras no ocurre el evento relevante — mejora la eficiencia del sistema.

#### Arquitectura de interrupciones en ARM Cortex

- **Vector de interrupciones:** tabla que contiene las direcciones (punteros) a las rutinas de servicio de cada tipo de interrupción, ubicada en una dirección fija de memoria. La primera entrada suele ser el valor inicial del stack pointer, y la segunda la dirección de la función de reset.
- **Reconocimiento y enmascaramiento:** el micro identifica la fuente de la interrupción y, si es necesario, la enmascara para evitar que otra interrumpa hasta terminar la ISR en curso.
- **Salvado del contexto:** antes de saltar a la ISR se guarda el estado actual (registros, PC, CPSR) para poder reanudar el programa principal.
- **Ejecución de la ISR:** rutina que atiende el evento (p. ej. leer el estado de un botón, limpiar la bandera de interrupción).
- **Retorno de la ISR:** se usa `BX LR` (u otra instrucción equivalente) para regresar al flujo normal, restaurando el contexto guardado.

#### Configuración del hardware

Ejemplo: un botón conectado a un pin GPIO configurado para generar una interrupción.

1. Configurar el pin como **entrada**.
2. Habilitar la función de **interrupción** en ese pin (registros específicos del microcontrolador).
3. Configurar el **tipo de interrupción**: flanco de subida (al presionar) o flanco de bajada.

---

### III.3 Uso de los Modos del Timer

#### ¿Qué es un timer?

Dispositivo interno del microcontrolador que cuenta pulsos de reloj y puede generar eventos al alcanzar ciertos valores. Se usa para medir intervalos de tiempo o generar eventos periódicos — permite sincronizar tareas, generar retardos precisos y activar interrupciones a intervalos regulares (control, temporización, generación de señales).

El **STM32F401CxUx** posee 8 timers: 7 de propósito general (**TIM2, TIM3, TIM4, TIM5, TIM9, TIM10, TIM11**), 1 de control avanzado (**TIM1**), y un noveno timer especial sincronizable con una señal externa (`TIMx_ETR`, *External Trigger timer input*) que puede controlar a otros temporizadores.

#### Modos de operación

| Modo | Descripción |
|---|---|
| **One-Shot** | Cuenta hasta el valor predefinido, genera un evento y se detiene |
| **Periódico** | Cuenta hasta el valor preestablecido, se reinicia automáticamente y repite el evento a intervalos regulares |
| **PWM** (*Pulse Width Modulation*) | Controla el ciclo de trabajo (*duty cycle*) para motores, LEDs, generación de sonidos, etc. |
| **Input Capture** | Captura el valor del contador al detectar un evento externo (flanco), para medir periodo/frecuencia de una señal |
| Otros | Contadores de eventos externos, según el microcontrolador |

#### Componentes clave

- **Prescaler (`TIMx_PSC`)**: divide la frecuencia del reloj de entrada; valor entre 1 y 65535. Ej. un prescaler de 8 hace que el timer cuente a 1/8 de la frecuencia base.
- **Contador (`TIMx_CNT`)**: registro de 16 bits que se incrementa (o decrementa); al alcanzar el valor de comparación dispara la acción.
- **Auto-Reload Register (`TIMx_ARR`)**: valor máximo del contador — al alcanzarlo, el contador se reinicia (modo periódico).
- **Registro de control**: configura el modo (one-shot/periódico), habilita/deshabilita el timer y otras opciones.

#### Fórmulas de configuración

Relación general entre los valores del timer:

$$Update\ Event\ (Hz) = \dfrac{Timer\ clock\ (Hz)}{(TIM_{PSC}+1)\,(TIM_{ARR}+1)}$$

*Timer clock* depende del bus del módulo timer (APB1 = 42/50 MHz, APB2 = 80/100 MHz en este micro).

**Periodo del timer** (`TIM_Period`, valor entre 1 y 65535):

$$TIM_{Period} = \dfrac{Timer_{clk}\ (Hz)}{Frec_{event}\ (Hz)} - 1$$

**Pre-escalador** (`TIM_Prescaler`, valor entre 1 y 65535):

$$TIM_{Prescaler} = \dfrac{SystemCoreClock\ (Hz)}{Frec_{event}\ (Hz)\,\left(TIM_{Period}+1\right)}$$

`SystemCoreClock` = reloj central (HCLK), 80/100 MHz típico (en este curso solo se activa HSI = 16 MHz).

#### Modo PWM

Simula una señal analógica desde una salida digital, controlando el tiempo activo del pulso (*duty cycle*, 0–100 %) y el periodo de repetición (`TIM_Period`). Ejemplo: una señal activa 1 s de cada 100 s tiene *duty cycle* = 1/99 × 100 ≈ 1 %.

Para una frecuencia PWM objetivo (ej. 75 kHz):

1. Calcular `TIM_Period` con la fórmula de periodo, para esa frecuencia.
2. Calcular el valor de carga del ciclo de trabajo `TIM_Pulse` (entre 0x0000 y 0xFFFF):

$$TIM_{Pulse} = \dfrac{\left(TIM_{Period}+1\right)\times PWM_{DutyCycle}}{100} - 1$$

#### Proceso de configuración general de un timer

1. **Establecer el Prescaler** — divide la frecuencia del reloj, ajustando el tiempo de conteo.
2. **Configurar el Auto-Reload** — define el valor de disparo del evento.
3. **Habilitar el Timer** — se activa y, si se usan interrupciones, se configura el **NVIC** para atenderlas.
4. **Seleccionar el modo de operación** — one-shot, periódico, PWM, input capture, etc.

#### Modo Input Capture — pasos de configuración

1. **Seleccionar el pin** y configurarlo en función alterna (AF) del canal del timer correspondiente.
2. **Configurar el timer**: prescaler (ajusta la resolución) y modo Input Capture en el canal deseado.
3. **Configurar la fuente de captura**: flanco de subida, de bajada, o ambos.
4. **Habilitar el canal de captura** en el registro del timer.
5. *(Opcional)* **Activar interrupciones** y configurar el NVIC si se requiere procesar los datos capturados inmediatamente por una ISR.
6. **Leer el registro de captura** — el software lee el valor del contador guardado al momento del evento, para calcular duración/intervalo entre eventos.

Aplicaciones: medición de velocidad (encoders), control de motores, comunicación basada en tiempo — evita técnicas de *polling* y libera recursos del microcontrolador.

---

### III.4 Uso del ADC

**ADC** (*Analog-to-Digital Converter*): transforma una tensión continua en un valor numérico binario, permitiendo al microcontrolador "leer" sensores analógicos (temperatura, luz, potenciómetros...) y procesarlos digitalmente.

#### Parámetros clave

| Parámetro | Descripción |
|---|---|
| **Resolución** | Número de bits de la conversión (12, 10, 8 bits…) — define la precisión |
| **Vref** | Tensión de referencia; el rango de entrada se mapea a `0 … 2ⁿ − 1` |
| **Sample time** | Tiempo durante el cual el ADC "muestrea" la señal antes de convertir |
| **Clock prescaler** | Divide el reloj de sistema para alimentar al ADC dentro de su rango operativo |
| **Canales** | Entradas analógico-digitales disponibles (cada pin analógico = un canal) |

#### Pasos de configuración en ensamblador

1. **Habilitar reloj** al módulo ADC y al GPIO analógico (bit correspondiente en `RCC`).
2. **Configurar el pin** como entrada analógica: `GPIOx_MODER` → `'11'` en los bits del pin.
3. **Configurar el ADC**: prescaler (selecciona la división adecuada) y resolución (registro `CR`).
4. **Seleccionar canal y tiempo de muestreo**: `ADC_SQRx` (secuencia de conversiones) y `ADC_SMPRx` (sample time).
5. **Iniciar conversión y esperar el fin**: `ADC_CR2` → set `SWSTART`; *polling* del bit `EOC` en `ADC_SR`.
6. **Leer resultado**: el valor digital queda en `ADC_DR`.

El modo *polling* es sencillo; en aplicaciones de alto rendimiento conviene usar interrupciones o DMA para lectura continua.

---

### III.5 Uso del Puerto Serial (UART/USART)

La comunicación **UART** (*Universal Asynchronous Receiver/Transmitter*) es uno de los métodos más sencillos y universales para el intercambio de datos serie entre el microcontrolador y periféricos (PC, módulos Bluetooth, GPS, etc.). Envía los bits uno tras otro de forma **asíncrona** — no hay reloj compartido, sino inicio y parada definidos por niveles de línea.

**¿Por qué UART?**

1. Simple de cablear: solo TX, RX (y GND).
2. Muy usado en depuración ("*printf over UART*").
3. Base de protocolos más complejos (RS-232, RS-485, Modbus...).

#### Registros clave

| Registro | Descripción |
|---|---|
| `UARTx_CR1` | Control principal: habilitar TX/RX, paridad, interrupciones |
| `UARTx_BRR` | *Baud-rate register*: divisor para generar la velocidad deseada |
| `UARTx_ISR` | *Status register*: banderas TXE (transmit empty), RXNE (receive not empty), etc. |
| `UARTx_RDR` | *Receive Data Register*: dato recibido |
| `UARTx_TDR` | *Transmit Data Register*: escribir aquí para enviar |

La velocidad en baudios de Rx y Tx se fija con el mismo valor programado en las partes *Mantissa* y *Fraction* de **USARTDIV**, un número de punto fijo sin signo codificado en `USART_BRR`:

- Si `OVER8 = 0`: la parte fraccionaria se codifica en **4 bits** (`DIV_fraction[3:0]`).
- Si `OVER8 = 1`: la parte fraccionaria se codifica en **3 bits** (`DIV_fraction[2:0]`), y el bit `DIV_fraction[3]` debe permanecer desactivado.

> El valor del registro de baud-rate **no debe cambiarse durante la comunicación** — el contador de baudios se actualiza recién después de escribir en `USART_BRR`.

#### Configuración básica en ensamblador

1. **Calcular el baud-rate** — p. ej., para un reloj de 16 MHz y baud-rate de 9600.
2. **Secuencia de inicialización:**
   1. Habilitar reloj al periférico UART y al GPIO de TX/RX (desde `RCC`).
   2. Configurar los pines GPIO en función alterna: TX (AF push-pull), RX (input flotante).
   3. Programar `UARTx_BRR` con el divisor calculado.
   4. Configurar `UARTx_CR1`:
      - `UE` (enable) = 1
      - `TE` (transmisión) = 1
      - `RE` (recepción) = 1
      - `PCE` (paridad) = 0 — sin paridad
      - `M` (tamaño de dato) = 0 — 8 bits de datos
   5. Limpiar banderas de estado y quedar listo.
3. **Transmisión/recepción (modo polling)**: enviar un byte (esperar `TXE`, escribir `TDR`) / recibir un byte (esperar `RXNE`, leer `RDR`).

**Conclusiones:** UART es esencial para depuración y comunicaciones sencillas; configurar correctamente el GPIO en función alterna y los registros `BRR`/`CR1` garantiza enlaces estables. El *polling* es didáctico; en aplicaciones reales conviene usar interrupciones o DMA por eficiencia.

---

## Notas de examen / puntos clave

- **Unidad I** es sobre todo modelo de programación: registros, modos de direccionamiento, formato del PSR/APSR/IPSR, juego de instrucciones ARM/Thumb, directivas del ensamblador y operaciones booleanas de enmascaramiento.
- **Unidad III** es sobre todo configuración de periféricos mapeados en memoria (GPIO, EXTI, Timer, ADC, USART) — cada periférico se controla escribiendo registros específicos en direcciones fijas del mapa de memoria (ver tabla de la Unidad III).
- Direccionamiento **pre-indexado** no modifica el registro base salvo que se postfije con `!`; el **post-indexado** siempre lo modifica después de la transferencia.
- `MOVS`/`ADDS`/`SUBS` actualizan las banderas N, Z, C, V del APSR; las versiones sin "S" no.
- El GPIO en Cortex-M se configura con 4 registros de modo/tipo/velocidad/pull (`MODER/OTYPER/OSPEEDR/PUPDR`) + `IDR`/`ODR` para datos + `BSRR` para escritura atómica bit a bit.
- Para timers: primero se fija el **Prescaler** (divide el reloj) y luego el **Auto-Reload** (define el periodo de conteo); la frecuencia de evento resultante depende de ambos.
- Todas las tablas de instrucciones de la sección I.8 son la referencia rápida más útil para el examen — conviene memorizar al menos `ADD/SUB/MUL/UDIV/SDIV`, `AND/ORR/EOR/BIC`, `MOV/LDR/STR`, `B/BL/BX` y los sufijos condicionales `EQ/NE/GE/LT`.
