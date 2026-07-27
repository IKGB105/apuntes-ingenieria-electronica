ales largo alcanze
1. Arquitectura de la familia ARM Cortex
	* Los procesadores de la familia ARM son unos de los más distribuidos, podríamos decir que conforman el "corazón" de los gadgets más vendidos actualmente. 
	* Entre las ventajas de estos chips frente a "competidores" tienen una gran cantidad de transistores y no gastan tanto poder.
	* ARM es una arquitectura RISC (Reduced Instruction Set Computer) de 32 bits desarrollada por ARM Holding.


Interrupción no enmascarable no puede acceder a ciertas direcciones porque pueden dañar el funcionamiento del micro

*Nota:* AHB Advance High bus

![[Pasted image 20250205091653.png]]

![[Pasted image 20250205091702.png]]

*Nota:* Si el bus es de 32 bits el micro es de 32 bits

2-4 Tipos de direccionamiento
Thumb 16
ARM 32

**Inmediato:** el valor esta en la instrucción
```
16 bits
MOV R, #0xBABE
MOV R, #0b1000
32 bits
LDR R, = 0xFEEDBABE
LDR R, = 1000000000
```

**Directo:** Se accede a una dirección fija de memoria
```
LDR R2,[0x2000001F]
```

**Indirecto:** Usa un registro como puntero
```
tabla EQU 0x2000001F
...
LDR R0, =Tabla
STR R1, [R0] ; STR = Storage
```

**Indexado:** Ademas de accesar a la ubicación actual contenida en el registro base estas instrucciones pueden accesar una ubicación a una distancia (offset) desde el puntero del registro base. 
	
Este offset puede ser:
* Un valor inmediato sin signo de 12 bits (0-4095) 
* Un registro opcionalmente desplazado por un valor inmediato, esto puede ser sumado o restado desde el registro base
* Prefijar el valor del offset o registro con default '+' (default ) o '-'

Este offset se puede aplicar:
* Antes de hacer la transferencia: direccionamiento pre indexado
	* Opcionalmente auto increentado el registro base mediante post fixing la instrucción con un !
* Después de hacer la transferencia

# Pre indexado
*Nota:* suponiendo que R1 = 0x00000 R2= 08
```
r1 elemento que queremos
LDR R2, [r0,r1,LSL #2]
```
```
LDR R2, [R1,#0x08]
```

*Nota:* Aqui R1 No cambia
![[Pasted image 20250205092215.png|335]]

# Post indexado
```
r1 es direccion del elemento actual
LDR r2,[r1],#4
```
![[Pasted image 20250205092330.png|482]]

# Registros Especiales y Proceso de Ensamblado

Comprender el uso de registros de funciones especiales y introducir el ensamblador.
![[Pasted image 20250205093240.png|391]]

## Registros
![[Pasted image 20250205093322.png]]


https://chatgpt.com/c/67a3860a-e250-800b-86e7-719411321a09


# Unidad I LE 4IE

## Unidad I. Microprocesadores ARM y Lenguaje Ensamblador

### I.1 Arquitectura de la familia ARM Cortex

Los procesadores de la familia ARM son unos de los más distribuidos, conformando el "corazón" de muchos dispositivos electrónicos actuales.

Aparatos como el iPad, teléfonos y tabletas Android o los Samsung Galaxy incorporan microprocesadores ARM. Entre sus ventajas destacan:

- Bajo consumo energético (diseño con menos transistores).
- Arquitectura moderna y eficiente.
- Menor costo en comparación con Intel.

#### ARM es una arquitectura RISC (Reduced Instruction Set Computer)

- Desarrollada por ARM Holdings.
- Conjunto de instrucciones de 32 bits más usado.
- Concebida originalmente para computadoras personales (Acorn Archimedes, 1987).

Los procesadores ARM dominan el mercado de la electrónica móvil e integrada. En 2005, el 98% de los teléfonos móviles usaban al menos un procesador ARM. Desde 2009, los procesadores ARM representan el 90% de los procesadores RISC de 32 bits.

ARM es ampliamente utilizado en:

- Teléfonos inteligentes.
- Consolas portátiles.
- Calculadoras.
- Reproductores multimedia.
- Routers y periféricos.

#### Arquitectura licenciable

Empresas con licencia ARM incluyen Apple, Intel, NVIDIA, Qualcomm, Samsung, Sony, Texas Instruments, y muchas más.

### I.2 Funciones de los bloques

El procesador Cortex-M4 implementa:

- Componentes de sistema compactos para reducir área y mejorar interrupciones.
- Conjunto de instrucciones Thumb® para alta densidad de código.
- Controlador de interrupciones anidado configurable (NVIC) con hasta 256 niveles de prioridad.

### I.3 Organización de la memoria

Los procesadores Cortex-M3 y Cortex-M4 tienen:

- Direccionamiento de 32 bits (hasta 4GB de memoria).
- Bus AHB LITE para conexiones a memorias de diferentes tamaños.
- Soporte para sistemas little-endian y big-endian.
- Unidad de protección de memoria (MPU) con 8 regiones programables.

El espacio de direcciones de 4GB se divide en:

- Código de programa (región CODE).
- Accesos a datos (región SRAM).
- Periféricos.
- Componentes de depuración.

### I.4 Registros de funciones especiales

El procesador ARM tiene 37 registros:

- 31 registros de propósito general.
- 6 registros de estado.
- Registros de uso general (R0 a R12).
- Puntero de pila (SP - R13).
- Registro de enlace (LR - R14).
- Contador de programa (PC - R15).
- Registro de estado del programa (PSR).
- Registros de máscara de prioridad (PRIMASK, FAULTMASK, BASEPRI).

### I.5 Introducción al proceso de ensamblado

Los modos de procesador son:

- **Thread Mode:** Ejecuta software de aplicación.
- **Handler Mode:** Maneja excepciones.

Existen dos niveles de acceso:

- **Privilegiado** (acceso total al sistema).
- **Usuario** (acceso restringido).

#### Estructura básica de un programa en ensamblador ARM

```assembly
AREA nombre_de_mi_código, CODE, READONLY   
ENTRY   
EXPORT main  
main
    ; Código aquí
    B main  ; Ciclo infinito
END
```

### I.6 Tipos, declaraciones, definiciones y directivas

Algunas directivas importantes:

- `AREA`: Define una sección de código o datos.
- `ENTRY`: Define un punto de entrada.
- `EQU`: Asigna un símbolo a una constante numérica.
- `ALIGN`: Alinea datos o código con los límites adecuados.
- `DCB`: Define contenido inicial en la memoria.
- `SPACE`: Reserva un bloque de memoria.

### I.7 Juegos de instrucciones Thumb y ARM

El procesador ARM soporta dos juegos de instrucciones:

- **ARM (32 bits)**: Mayor flexibilidad y potencia.
- **Thumb (16 bits, algunas de 32 bits)**: Código más compacto, ideal para sistemas embebidos.

Las instrucciones pueden cambiar entre modos mediante la instrucción `BX`.

### I.8 Instrucciones

#### I.8.1 Aritméticas

- `ADD`, `SUB`, `MUL`, `DIV`.

#### I.8.2 Lógicas

- `AND`, `ORR`, `EOR`, `BIC`.

#### I.8.3 Transferencia de datos

- `MOV`, `LDR`, `STR`, `PUSH`, `POP`.
- Modos de direccionamiento: base, offset, pre-indexado y post-indexado.

#### I.8.5 De salto

- `B`, `BL`, `BX`, `BEQ`, `BNE`, `CMP`.

### I.9.5 Enmascaramiento con OR, AND y XOR

#### Máscara AND

- Se usa para filtrar bits específicos.
- Ejemplo: `AND R0, R1, #3` limita valores entre 0 y 3.

#### Máscara OR

- Permite activar bits sin modificar los demás.

#### Máscara XOR

- Permite alternar bits específicos.
- Aplicaciones: lógica de videojuegos, llaves de acceso, control de propiedades dinámicas.

---

Este documento en formato Markdown está listo para ser importado en Obsidian.