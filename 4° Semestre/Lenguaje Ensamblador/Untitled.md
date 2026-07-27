# Unidad I: Lenguaje Ensamblador

## Microprocesadores ARM

### Objetivos

- Conocer la arquitectura interna de los microprocesadores ARM Cortex.
- Conocer el modelo de programación de los microprocesadores ARM Cortex.
- Escribir programas sencillos en Ensamblador Thumb y ARM.

## Introducción a los Microprocesadores ARM Cortex

### Objetivo

Conocer la arquitectura interna de los microprocesadores ARM Cortex y sus aplicaciones.

Los procesadores de la familia ARM son ampliamente utilizados en dispositivos modernos como iPads, teléfonos y tabletas Android, y otros dispositivos electrónicos. Sus principales ventajas incluyen:

- Bajo consumo de energía.
- Arquitectura moderna y eficiente.
- Coste reducido.

ARM es una arquitectura RISC (Reduced Instruction Set Computer) de 32 bits desarrollada por ARM Holdings. Originalmente denominada Advanced RISC Machine, su uso ha crecido considerablemente desde su concepción en los ordenadores Acorn Archimedes en 1987.

### Clásicos

#### ARM7

- **Lanzamiento:** 1994
- **Aplicaciones:** Teléfonos móviles, agendas, impresoras, cámaras, PDAs
- **Tecnología:** 800 nanómetros, 33 MHz

#### ARM9

- **Lanzamiento:** 1997
- **Aplicaciones:** Teléfonos móviles, smartphones, decodificadores de TV
- **Tecnología:** 250 nanómetros, 160 MHz

#### ARM11

- **Lanzamiento:** 2002
- **Aplicaciones:** Cámaras digitales, smartphones, e-book readers, media centers
- **Tecnología:** 130 nanómetros, 533 MHz

### Arquitectura Cortex

#### Cortex-M

- **Lanzamiento:** 2004
- **Aplicaciones:** Electrodomésticos, automoción, IoT
- **Características:** Pipeline de 3 etapas, muy bajo consumo, interrupciones de baja latencia

#### Cortex-R

- **Lanzamiento:** 2006
- **Objetivo:** Sistemas embebidos con restricciones de tiempo real
- **Características:** Superescalar, ejecución determinista

#### Cortex-A

- **Aplicaciones:** Dispositivos con un sistema operativo completo y aplicaciones de usuario

---

## Bloques Funcionales y Organización de Memoria

### Objetivo

Identificar las funciones de los bloques principales y entender la organización de memoria.

### Organización de la Memoria

La memoria se organiza en un mapa con distintas áreas:

1. **Código (Flash ROM):** Almacena instrucciones del programa.
2. **SRAM (Static RAM):** Contiene datos en ejecución y la pila.
3. **Registros de periféricos:** Espacio reservado para interacción con hardware.
4. **Memoria externa:** Expansión de almacenamiento si está disponible.

### Tipos de Direccionamiento

- **Inmediato:** El valor está en la instrucción.
- **Directo:** Se accede a una dirección fija de memoria.
- **Indirecto:** Usa un registro como puntero.
- **Indexado:** Usa un registro base y un desplazamiento.

Ejemplo de direccionamiento indexado:

```assembly
LDR r2, [r0, r1, LSL #2]
```

---

## Registros Especiales y Proceso de Ensamblado

### Registros en ARM Cortex

Los microprocesadores ARM Cortex incluyen:

- **Registros de propósito general (R0-R12):** Almacenan datos temporales.
- **Registros especiales:** Controlan el flujo de ejecución y el estado del procesador.

Ejemplo de manipulación de la pila:

```assembly
PUSH {R0, R1, R2}
POP {R0, R1, R2}
```

### Proceso de Ensamblado

Transforma código ensamblador en código objeto ejecutable. En Keil, el programa se organiza en:

- **Sección de datos:** Variables y constantes.
- **Sección de código:** Instrucciones del procesador.

Ejemplo de estructura de código:

```assembly
AREA my_code, CODE, READONLY
ENTRY
EXPORT main
main
    B main
END
```

---

## Introducción al Juego de Instrucciones

### Modos ARM y Thumb

- **Modo ARM:** Instrucciones de 32 bits, mayor complejidad y rendimiento.
- **Modo Thumb:** Instrucciones de 16 bits, código más compacto y menor consumo.

### Instrucciones Aritméticas

Ejemplo de suma y resta:

```assembly
ADD R0, R1, R2
SUB R3, R4, R5
```

### Instrucciones Lógicas

Ejemplo de operaciones booleanas:

```assembly
AND R0, R1, R2  ; AND bit a bit
ORR R3, R4, R5  ; OR bit a bit
```

---

## Transferencia de Datos y Control de Flujo

### Instrucciones de Transferencia

Ejemplo de carga y almacenamiento:

```assembly
LDR R0, [R1]  ; Carga desde memoria
STR R0, [R2]  ; Almacena en memoria
```

### Instrucciones de Control de Flujo

Ejemplo de saltos y bucles:

```assembly
B label     ; Salto incondicional
BL subrutina ; Llama a subrutina
CMP R0, R1  ; Comparación
BEQ etiqueta ; Salto si son iguales
```

---

## Ejercicios con Programas en Línea Recta y Lazos

### Programas en Línea Recta

Son secuenciales, sin bucles ni saltos.

### Programas con Lazos

Ejemplo de bucle simple:

```assembly
loop:
    ADD R0, R0, #1
    CMP R0, #10
    BNE loop
```

---

## Manipulación de Datos y Operaciones Booleanas

### Operaciones Bit a Bit

Ejemplo de enmascaramiento:

```assembly
AND R0, R1, #0xFF
ORR R2, R2, #0x10
EOR R3, R3, #0x01
```

### Rotaciones y Desplazamientos

Ejemplo de rotación:

```assembly
ROR R0, R1, #2
```

---

## Uso de Memorias Internas

Ejemplo de acceso a memoria interna:

```assembly
LDR R0, [SP, #4]  ; Cargar desde la pila
```

---

## Integración de Conocimientos y Resolución de Problemas

Ejercicios prácticos aplicando lo aprendido en programación en ensamblador ARM Cortex.

---

Este documento cubre los principales aspectos de la unidad I sobre lenguaje ensamblador y microprocesadores ARM Cortex.