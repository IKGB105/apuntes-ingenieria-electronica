# Unidad Temática 1: Introducción a Linux Embebido

Resumen de la presentación *Unidad Temática 1: Introducción* (Erick Hernández Torres, UAA)

---

## 1. Introducción a Linux
Linux nació en 1991 como el pasatiempo de Linus Torvalds, un estudiante finlandés. Se distribuía como código fuente, y las primeras comunidades en línea ayudaron a construir las primeras distribuciones completas. Hoy impulsa desde el dispositivo portátil más pequeño hasta el clúster de supercomputación más grande.

Gran parte de su éxito se debe a **Richard Stallman** y la **Free Software Foundation (FSF)**, cuyas herramientas (como el **GCC**) fueron indispensables para construir Linux. El software de la FSF forma la colección **GNU** ("GNU's Not UNIX").

Los sistemas embebidos son incluso más ubicuos que las computadoras de escritorio: teléfonos, reproductores MP3, cajeros automáticos, impresoras, automóviles, semáforos, equipos médicos. En esencia: **cualquier dispositivo con un microprocesador que no sea una computadora de propósito general, pero que realice una función mediante procesamiento computacional**.

## 2. ¿Qué es Linux?
Técnicamente, "Linux" se refiere solo al **kernel** del sistema operativo. El kernel administra hardware y ofrece abstracciones fundamentales:
- Memoria virtual
- Tareas (procesos)
- Sockets
- Archivos
- Otros recursos del sistema

El kernel es iniciado por un **bootloader** o el firmware y, una vez arrancado, corre de forma continua (salvo estados de bajo consumo).

En el uso cotidiano, "Linux" se usa indistintamente para referirse a: el kernel, un sistema operativo basado en Linux, o una distribución completa. Stallman/FSF prefieren el término **"GNU/Linux"**, aunque en la práctica la mayoría de sistemas Linux combinan software GNU y no-GNU.

Una **distribución Linux** (RHEL, SLES, Ubuntu, Debian…) proporciona software preparado + un procedimiento de instalación del kernel y sus programas complementarios para un hardware/propósito específico. Para sistemas embebidos existen distribuciones especializadas (MontaVista, Wind River, Timesys, DENX…) que excluyen software innecesario para ese ámbito.

## 3. ¿Qué es Linux embebido?
No existe una versión especial del kernel para uso embebido: el **mismo código fuente** se compila para todo, desde sistemas pequeños hasta grandes servidores, configurando características opcionales según el uso.

Dos conceptos clave:
- **Sistemas Linux embebidos**: dispositivos que usan el kernel de Linux + otros programas para una función específica.
- **Distribuciones Linux embebidas**: software ya preparado + herramientas para desarrollar y construir el sistema completo (compiladores cruzados, depuradores, herramientas de administración de proyectos, generación de imágenes de arranque). Muchos proveedores integran estas herramientas como plug-ins de **Eclipse**.

### Tipos de sistemas Linux embebidos (criterios de clasificación)
- **Tamaño**: desde clústeres hasta relojes de pulsera; condiciona CPU, RAM y ROM disponibles.
- **Restricciones de tiempo**: **estrictas (stringent)** — un incumplimiento puede ser catastrófico — vs. **moderadas (mild)** — no se exige respuesta inmediata, pero el sistema debe indicar que sigue funcionando.
- **Capacidad de conexión a redes (networkability)**: casi todos los dispositivos actuales tienen algún tipo de conectividad.
- **Interacción con el usuario**: desde PDAs (interacción constante) hasta sistemas de control industrial (solo luces/botones o sin interfaz).

## 4. Razones para elegir Linux en sistemas embebidos
- **Calidad y confiabilidad del código**: modularidad, legibilidad, extensibilidad, configurabilidad, previsibilidad, recuperación de errores, longevidad.
- **Disponibilidad del código**: código fuente sin restricciones de acceso.
- **Soporte de hardware**: compatible con gran variedad de plataformas; muchos drivers mantenidos por la comunidad.
- **Soporte de protocolos y estándares**: facilita integrar Linux en infraestructuras existentes.
- **Disponibilidad de herramientas**: alta probabilidad de que ya exista una herramienta hecha por la comunidad.
- **Soporte de la comunidad**: espíritu de software libre/código abierto.
- **Licenciamiento**: se puede usar, modificar y redistribuir, siempre otorgando los mismos derechos recibidos.
- **Independencia del proveedor**: no depender de un único fabricante.
- **Costo**: herramientas de desarrollo disponibles sin costo, sin regalías.

## 5. Actores en el entorno de Linux embebido
- **Comunidad del software libre y código abierto**: base de todo el desarrollo; sin autoridad central, un conjunto de desarrolladores independientes especializados en distintas áreas.
- **Industria**: empresas que adoptan y promueven Linux embebido, impulsándolo como producto y recibiendo retroalimentación de usuarios finales.
- **Recursos**: sitios y publicaciones donde comunidad e industria comparten avances — el punto de encuentro del ecosistema.

## 6. ¿Usar o no usar una distribución?
No es obligatorio usar una distribución: todos los paquetes están disponibles para descarga e integración manual (**enfoque DIY** — máximo control, pero requiere más tiempo). Para la mayoría de los proyectos conviene usar una distribución de desarrollo y otra para el sistema objetivo (**target**).

**Al elegir una distribución comercial**: pedir versión de evaluación, entender soporte, condiciones de uso y licencias.

**Qué evitar**: no depender exclusivamente de una distribución para todo el desarrollo futuro (vendor lock-in). Conviene tener un plan alternativo con otras herramientas/distribución. Herramientas estandarizadas como Eclipse ayudan a minimizar interrupciones si se cambia de proveedor.

## 7. Configuración host/target
El **entorno objetivo (target)** suele ser distinto del **equipo anfitrión (host)** donde se desarrolla: se compila en el host y se descarga al target para pruebas. Linux permite además probar aplicaciones del target directamente en el host (multi-arquitectura), ahorrando tiempo.

**Sistemas host más comunes:**
- **Linux workstation** — el más recomendado; usar Linux diariamente familiariza con el diagnóstico de problemas que luego aparecerán en el target.
- **Unix workstation** — válido porque Linux comparte mucho con Unix/BSD, especialmente en el toolchain GNU, pero se recomienda usar Linux si está disponible.
- **Windows workstation** — común históricamente por las herramientas gráficas de desarrollo, aunque paradójico para desarrollar sistemas basados en Linux.

**Tres arquitecturas de configuración Host/Target:**

**Linked Setup** — host y target conectados permanentemente por cable (serial/Ethernet); no se transfiere almacenamiento físico, todo viaja por el enlace.

![[Sistemas Embebidos Linux U1 Host-Target Linked Setup-20260824124616.png]]

**Removable Storage Setup** — sin conexión física directa; el host escribe en un medio de almacenamiento que luego se transfiere al target para el boot.

![[Sistemas Embebidos Linux U1 Host-Target Removable Storage Setup-20260824124616.png]]

**Standalone Setup** — el target es autónomo y autosuficiente: incluye todo lo necesario para boot, operación y desarrollo adicional, sin depender de un host externo.

![[Sistemas Embebidos Linux U1 Host-Target Standalone Setup-20260824124616.png]]

### Desarrollo para sistemas embebidos
El código Linux debería compilar y ejecutarse igual en target y workstation, pero las **operaciones y requisitos son muy distintos**: en una estación de trabajo un error puede terminar la aplicación y el usuario la reinicia; en un sistema embebido esto no es aceptable, ni se puede permitir consumo ilimitado de recursos o comportamiento fuera de tiempo. La filosofía de programación cambia aunque la API/SO sean idénticos.

### Redes
Permiten que el sistema embebido interactúe con el exterior. Hay que elegir hardware de red, protocolos, servicios y seguridad. Ventaja destacable: **actualizaciones remotas** sin intervención física en el sitio.

## 8. Arquitectura genérica de un sistema Linux embebido

![[Sistemas Embebidos Linux U1 Arquitectura generica-20260824124616.png]]

**Requisitos de hardware mínimos:**
- **CPU**: normalmente ≥32 bits, con **MMU** (Memory Management Unit).
- **RAM** suficiente para alojar el sistema.
- **I/O** mínima para desarrollo directo en el target y diagnóstico en campo.
- El kernel debe poder cargar un **root filesystem** desde almacenamiento persistente o red.

**8 arquitecturas de CPU usadas en Linux embebido** (de 24 soportadas por el kernel): ARM, AVR32, Intel x86, M32R, MIPS, Motorola 68000, PowerPC, Super-H.

**Buses e interfaces típicos**: PCI/PCI-X/PCIe, ExpressCard, PC/104 (y variantes), CompactPCI/e, SCSI/iSCSI, USB, IEEE1394 (FireWire), InfiniBand, GPIB, I2C, puerto serial/paralelo, módem, adquisición de datos, teclado/mouse/display/sonido/impresora.

### Almacenamiento
Todo sistema embebido necesita almacenamiento persistente al menos para las primeras etapas del boot.

- **MTD (Memory Technology Devices)**: ROM convencionales y memoria flash NOR/NAND. La flash NOR puede mapearse en memoria directamente; la **NAND no tiene mapeo directo**, por lo que el kernel usa *bounce buffers* (copia a RAM antes de acceder). El subsistema **MTD** del kernel unifica el acceso mediante *user modules*.
- **Dispositivos flash no-MTD**: CompactFlash, SD (sustituyó a MMC), memorias USB — se presentan como discos con sistema de archivos convencional (FAT16/32); soporte robusto vía drivers genéricos de almacenamiento USB.

### Redes de propósito general
Ethernet, IrDA, IEEE 802.11 a/b/g/n (WiFi), Bluetooth.

### Redes de grado industrial (fieldbuses: Modbus, CAN)
Ethernet convencional no está bien adaptada a entornos industriales hostiles. Los *fieldbuses* ofrecen: menos cableado, más modularidad, diagnóstico, autoconfiguración de dispositivos, y facilidad de integrar sistemas de información empresarial.

### Monitoreo del sistema
Linux soporta dos mecanismos:
- **Watchdogs (temporizadores)**: requieren reinicialización periódica; si el sistema se bloquea, el temporizador expira y fuerza un reinicio. Aparecen como `/dev/watchdog`. El *daemon* watchdog tradicional puede no detectar si la app principal falló — en producción suele ser mejor que la propia aplicación alimente el watchdog.
- **Monitoreo del estado de hardware**: paquete **lm_sensors** (drivers + utilidades), con el daemon `sensord` que registra valores y alerta vía `syslog` (nivel ALERT) ante condiciones anómalas (sobrecalentamiento, irregularidades de voltaje).

## 9. Herramientas de desarrollo

Los desarrolladores embebidos usan **herramientas de desarrollo cruzado (cross-development tools)**: corren en una plataforma (host) pero construyen software para otra (target).

**Por qué usar un toolchain propio** (incluso con la misma arquitectura host/target): aísla el entorno de desarrollo de actualizaciones futuras de la estación de trabajo que podrían romper la app embebida, y permite optimizar el toolchain (p. ej. usando una libc alternativa).

**Formas de obtenerlo**: compilar el código fuente uno mismo, o usar binarios ya compilados (por fabricantes de hardware o proyectos de la comunidad). Las soluciones preconstruidas suelen incluir toolchain + IDE basado en Eclipse, ahorrando tiempo pero generando cierta dependencia del proveedor.

### GNU Cross-Platform Development Toolchain
Un **toolchain** típico incluye: linker, ensamblador, archivador, compilador de C (y otros lenguajes), y la **biblioteca C + headers** (capa de abstracción sobre la API del kernel, usada por casi cualquier aplicación). Puede incluir extras: zlib, debugger, profiler, memory checker. Un IDE **no** se considera parte del toolchain propiamente.

### Alternativas a la biblioteca C estándar (glibc)
La glibc de GNU es demasiado grande para muchos targets embebidos:
- **uClibc**: originada en el proyecto uClinux (Linux para CPUs sin MMU); hoy soporta también CPUs con MMU. No depende de glibc pero replica gran parte de su funcionalidad, omitiendo funciones poco usadas.
- **diet libc**: de Felix von Leitner, desarrollada desde cero (no deriva de otra libc), priorizando tamaño y rendimiento. Favorece el **enlazado estático** sobre el dinámico; no compatible con todas las arquitecturas.

### Lenguajes en sistemas embebidos
- **Java**: código de Sun liberado bajo GPLv2 (con excepción para el runtime), lo que facilitó su adopción como código abierto en Linux embebido.
- **Perl**: lenguaje interpretado (Larry Wall, 1987); hoy sí soporta compilación cruzada oficialmente (antes se usaban *microperl*/*miniperl*).
- **Python**: (Guido van Rossum, 1991); CPython soporta oficialmente compilación cruzada (`--build`, `--host`, `--with-build-python`, `HOSTRUNNER`). En sistemas potentes (Raspberry Pi) se instala normalmente; en sistemas muy limitados conviene compilarlo a medida (Buildroot/Yocto).
- **Rust**: relevante por dar garantías de seguridad en tiempo de compilación (gestión de memoria, concurrencia, control estático de periféricos). No sustituye a C/C++, pero interopera con código C existente. Funciona tanto en bare-metal/microcontroladores como sobre Linux embebido. La compilación cruzada es parte natural de su flujo de trabajo.

### IDEs: Eclipse vs. VS Code
- **Eclipse**: framework modular (IBM, 2001; independiente desde 2004); ampliable con plugins (CDT para C/C++, Remote System Explorer). Ha sido el estándar histórico para Linux embebido.
- **VS Code** está desplazando a Eclipse en la industria por:
  - Mejor rendimiento (Eclipse es lento y consume mucha memoria).
  - Ecosistema moderno creciente (TI, STMicroelectronics, NXP migrando sus IDEs a la tecnología de VS Code/Theia).
  - Integración nativa con el flujo Linux: SSH remoto, contenedores, herramientas modernas.

**Flujo típico con VS Code para Linux embebido:**
1. **Desarrollo remoto por SSH** (extensión *Remote-SSH*): editar, compilar y ejecutar directamente en la placa (p. ej. Raspberry Pi, NXP).
2. **Compilación cruzada**: tareas (`tasks.json`) que invocan el compilador cruzado (p. ej. `arm-linux-gnueabihf-gcc`) con flags como `-g -O0` para depuración.
3. **Despliegue automático**: tareas con `scp`/`rsync` para copiar el binario al target, encadenables ("Build & Deploy").
4. **Depuración remota**: extensión C/C++ de Microsoft + `launch.json` conectándose a un `gdbserver` corriendo en la placa — breakpoints, inspección de variables, paso a paso, como si fuera local.

## 10. Git en el desarrollo embebido con Linux
Git es herramienta diaria para: **colaboración/control de versiones**, **gestión de proyectos grandes** (SDKs de varios GB, con Git LFS), y **trazabilidad/calidad** del historial de cambios.

**Buenas prácticas para firmware/embebidos:**
- Proteger la rama `main` (nunca push/merge directo).
- Usar ramas para cada funcionalidad/fix/experimento.
- Revisiones de código obligatorias antes de fusionar.
- Nunca subir contraseñas/claves/certificados — usar `.gitignore`.
- Commits bien descritos: explicar el **por qué** del cambio y cómo se probó.
- Firmar commits (`git commit -s`) en proyectos grandes como Yocto (Developer's Certificate of Origin).

**Merge vs. Rebase:**
| Estrategia | Ventaja | Desventaja |
|---|---|---|
| **Merge** | Conserva la historia real, útil para saber cuándo/por qué se integró algo | Historial ramificado, difícil de leer |
| **Rebase** | Historial lineal y limpio | Reescribe commits — no usar en ramas compartidas |

**Recomendación híbrida de la industria**: rebase local antes de crear el PR/MR, y **squash-merge** en el servidor al fusionar (comprime commits, mantiene `main` atómico y acelera `git bisect` ~3x).

### Plataformas de alojamiento
| Plataforma | Mejor para… |
|---|---|
| **GitHub** | Código abierto, prototipos rápidos, ecosistema de integraciones (Actions, Dependabot) |
| **GitLab** | Proyectos industriales sensibles, normativas de seguridad, auto-alojamiento (Community Edition gratuita) |
| **Bitbucket** | Equipos ya integrados al ecosistema Atlassian (Jira, Confluence) |

### Integración con el ecosistema de desarrollo
- Git es fundamental para obtener capas (*layers*) y gestionar parches en proyectos como **Yocto**, donde los commits deben seguir estándares precisos (subsistema modificado, información de testeo).
- **GitOps**: gestionar configuración/actualizaciones de flotas de dispositivos IoT describiendo el estado deseado en un repositorio Git, con un sistema automático que sincroniza los dispositivos a ese estado.

---

## Puntos clave para examen
- "Linux" ≠ solo el kernel: en el uso común se refiere a kernel + distribución completa.
- No existe un kernel "especial" para embebidos: es el mismo código fuente, configurado según el uso.
- Distinguir las **3 arquitecturas host/target**: Linked (cable permanente), Removable Storage (medio físico transferido), Standalone (target autosuficiente).
- MMU es un requisito típico de CPU para correr Linux "completo" (a diferencia de uClinux, pensado para CPUs sin MMU).
- Flash **NOR** se mapea en memoria directamente; **NAND** no — requiere *bounce buffers*.
- Watchdog = recuperación ante fallas por hardware/software bloqueado; lm_sensors = monitoreo de estado físico (temperatura, voltaje).
- Toolchain propio/cruzado se recomienda **siempre**, incluso si host y target comparten arquitectura.
- uClibc y diet libc existen porque **glibc es demasiado grande** para la mayoría de los targets embebidos.
- Tendencia actual de la industria: **VS Code sobre Eclipse**, y **rebase local + squash-merge** como flujo de Git recomendado.
