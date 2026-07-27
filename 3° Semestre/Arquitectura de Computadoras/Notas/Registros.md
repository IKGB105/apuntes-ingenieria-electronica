
[[Partes internas de un microprocesador]]

<mark style="background: #ADCCFFA6;">Algunos de los registros mas importantes de un microprocesador son:</mark>
* Registro de banderas
* Registros de función especial
* Registros de propósito general
* Puntero de instrucción (Program counter, Instruction pointer)

El registro de banderas es un registro especial donde el CPU indica algún cambio en la última operación realizada, los **brincos** (instrucciones) condicionales siempre van a leer este registro antes de brincar. Esta bandera siempre es leída entonces por el **decodificador de instrucciones.**

El registro de banderas normalmente es de 8 bits en los micro-controladores, aunque Intel tiene procesadores con registros de banderas de 32 bits. Algunas de las principales banderas son: 
* **Z** cero 
* **S** signo 
* **O** overflow (desborde) 
* **N** negativo 
* **C** carry 
* **I** interrupciones (no es bandera)