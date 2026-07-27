
[[Arquitectura de Computadoras]]

**CISC: Complex Instruction Set Computer**
- Necesita varios ciclos maquina para ejecutar una sola instrucción
- Instrucciones mas potentes y completas que las de un RISC
- Formato de instrucción de longitud variable
- Dispone de un gran juego de instrucciones
- Dispone de un numero elevado de modos de direccionamiento
- La unidad de control (decodificador de instrucciones) es micro-programada
- Dificulta el procesamiento simultaneo de instrucciones debido al tamaño de las variables
Ejemplos: 89C51, Intel, Motorola, AMD, MSP430

**RISC: Reduced Instruction Set Computer**
- La mayoría de las instrucciones requiere solo un ciclo de reloj para ser ejecutada
- Tiene un set de instrucciones de poco alcance y más pequeño que CISC
- Arquitectura de carga y almacenamiento (Low store)
- Por lo general las instrucciones de tamaño fijo
- Generalmente tiene un número pequeño de modos de direccionamiento
- Permite la ejecución simultanea de instrucciones
Ejemplos: ATMEL, PICs, PowerPC

**ARM: Advanced RISC Machine** (https://www.arm.com/products/silicon-ip-cpu)
- Tiene el potencial de ambas arquitecturas
Ejemplos: Raspberry, Beaglebone (Sitara Texas Instruments), SAMs, etc

![[Arquitecturas CISC VS RISC-20240905220918269.webp]]