
[[Arquitectura de Computadoras]]

La arquitectura Von newmann (fue creada después que la arquitectura Harvard, verificar) es la más utilizada en computadores digitales y es la base de la arquitectura de la mayoría de los microcontroladores y computadoras.

Esta arquitectura tiene una interacción considerable entre la unidad de control y la memoria,
como tiene un solo bus de datos bidireccional, es evidente que se crea un “**cuello de botella**”, es decir, un dato o nueva instrucción tiene que esperar para poder entrar en el bus hasta que el anterior se desocupe.

La arquitectura von Neumann, también conocida como modelo de von Neumann o arquitectura Princeton, es una arquitectura de computadoras basada en la descrita en 1945 por el matemático y físico John von Neumann y otros, en el primer borrador de un informe sobre el EDVAC.

![[Arquitecturas Von neumann VS Harvard-20240905220017343.webp]]

La arquitectura Harvard es semejante a la arquitectura Von Neumann, pero se diferencia por tener un bus para cada periferico, es decir, el CPU tiene más de 3 buses, un bus de datos para la memoria de datos, un bus de datos para la memoria de programa (instrucciones), un bus de direcciones para la memoria de datos, un bus de direcciones para la memoria de programa, etc.

La ventaja principal de esta arquitectura es que se logra bastante velocidad en el procesado, debido a la eliminación del “cuello de botella”.

![[Arquitecturas Von neumann VS Harvard-20240905220252576.webp]]