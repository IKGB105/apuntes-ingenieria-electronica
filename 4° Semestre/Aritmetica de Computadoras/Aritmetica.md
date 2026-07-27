# Introduccion 28-01-25
Objetivo: establecer las bases teóricas sobre circuitos aritméticos básicos.

Las computadoras digitales efectúan diversas tareas de procesamiento de información. Entre esas funciones estan las operaciones artimeticas. La operación aritmetica mas basica es la suma de dos digitos binarios.

Esta suma simple consiste en cuatro posibles operaciones elementales.
0 + 0 = 0, 0 + 1 = 1, 1 + 0 = 1 y 1 + 1 =1 0.


| A   | B   | Ca  | S   | Bo  | R   |
| --- | --- | --- | --- | --- | --- |
| 0   | 0   | 0   | 0   | 0   | 0   |
| 0   | 1   | 0   | 1   | 1   | 1   |
| 1   | 0   | 0   | 1   | 0   | 1   |
| 1   | 1   | 1   | 0   | 0   | 0   |

Complemento a uno: *Negar los bits (O invertirlos)*

Complemento a dos: *Negar los bits y sumarles uno* 

Semi sumador
![[Pasted image 20250204113206.png]]
* Cout <= A AND B;
* S = A XOR  B;

Sumador completo
* Cout <= (A AND B) OR (Cin AND (A XOR B));
* S <= A XOR B XOR Cin;

Sumador de dos bits

