# Resumen para Examen - Redes con Linux

## 📡 Modelo OSI (Open Systems Interconnection)

El modelo OSI es un marco de referencia que define cómo se comunican los sistemas de red a través de 7 capas:

### **Capa 1: Física (Physical)**
- **Función**: Transmisión de señales físicas
- **Componentes**:
  - **HUB**: Repite una señal a todos los dispositivos conectados
  - **Cable UTP trenzado**: Medio de transmisión común
- **Estándares**:
  - 802.3: Cable
  - 802.11: WiFi

### **Capa 2: Link Control Lógico y Control de Acceso al Medio (Data Link)**
- **Componentes**: SW (Switch) / AP (Access Point) / Bridge
- **Conceptos clave**:
  - **MAC Address (Medium Access Control)**
    - Dirección física única de cada dispositivo
    - Formato: MAC ORIGEN + MAC DESTINO
  - **Trama**: Unidad de datos en esta capa
  
- **Protocolos**:
  - **802.IEEE**: Estándar para redes locales
  - **CSMA/CD** (Carrier Sense Multiple Access with Collision Detection)
    - Método de acceso al medio
    - Detecta y maneja colisiones en la red
  
- **Error Correction**:
  - **CRC** (Cyclic Redundancy Check)
  |- Usa polinomios para detección de errores

- **VLAN** (Virtual LAN):
  - Tecnología que permite segmentar una red física en múltiples redes lógicas independientes
  - Implementada en switches

### **Capa 3: Red (Network / NET)**
- **Dispositivos**:
  - **Router**: Enruta paquetes entre redes
  - **NIC** (Network Interface Card): Tarjeta de interfaz de red

- **Protocolo IP** (Internet Protocol):
  - Dirección lógica para identificar dispositivos en la red
  - Configuración básica:
    - IP
    - MASK (Máscara de subred)
    - GATEWAY (Puerta de enlace)
    - DNS (Sistema de nombres de dominio)

- **Máscaras de subred**:
  - Compuestas por 1's y 0's
  - Parte de 1's = dirección de red
  - Parte de 0's = direcciones para nodos/hosts
  - **Notación CIDR**: Forma compacta (ej: /24)
  - Son locales a cada red

- **DNS**:
  - Ejemplo: Google → 8.8.8.8
  - Funciona como un directorio
  - Puerto 53

- **Protocolo ARP** (Address Resolution Protocol):
  - Resuelve direcciones IP a direcciones MAC
  - También existe Poison ARP (ataque de seguridad)

### **Capa 4: Transporte**
- **IP + Puerto** = Socket
- **Protocolos principales**:

#### **TCP** (Transmission Control Protocol)
  - **Orientado a conexión**
  - Requiere **Handshake** (establecimiento de conexión)
  - Confiable y ordenado
  
#### **UDP** (User Datagram Protocol)
  - **No orientado a conexión**
  - Más rápido pero menos confiable
  - Usa **Padding** para completar datos

- **Socket**: IP + Puerto + Tipo (UDP/TCP)
- **BGP** (Border Gateway Protocol):
  - Protocolo fundamental de enrutamiento en Internet
  - Gestiona intercambio de datos entre diferentes Sistemas Autónomos (AS)
  - Usa TCP (puerto 179)
  - Actúa como el "servicio postal" de Internet
  - Elige rutas basándose en atributos y políticas

### **Capa 5: Sesión**
- Establece, mantiene y termina sesiones entre aplicaciones

### **Capa 6: Presentación**
- Formatea y cifra datos
- Traduce entre diferentes formatos

### **Capa 7: Aplicación (APP)**
- **DNS**: Servicio en puerto 53
- **Web semántica**
- Aplicaciones de usuario final

---

## 🌐 Tipos de Redes

### Por Alcance
- **PAN** (Personal Area Network): Red personal (ej: Bluetooth)
- **LAN** (Local Area Network): Red de área local
- **WAN** (Wide Area Network): Red de área amplia

### Por Topología
- **Redes Directas**: Conexión punto a punto
  - Hipercubos: Fórmula $2^3$
- **Redes Indirectas**: Usan dispositivos intermediarios
  - Switches
  - Medio compartido

### Configuraciones de Redes
- **Bus de backplane**: Todas las conexiones comparten un bus común
- **Topología Serial**: Dispositivos conectados en serie

---

## 📶 Tecnologías de Conexión

### WiFi
- **Estándar 802.11**
- **Frecuencias**:
  - 2.4 GHz
  - 5 GHz
- **MIMO** (Multiple Input Multiple Output): Múltiples antenas para mejor rendimiento
- **WiFi Direct**: Conectar directamente 2 computadoras sin AP

### Cables
- **Cable UTP trenzado**
- **Estándar EIA/TIA 568A/B**: Normas de cableado estructurado

### Tipos de Transmisión
- **Voz**: Comunicación de audio
- **Video**: Transmisión de video
- **Datos**: Transferencia de información general

---

## 🔄 Modos de Comunicación

1. **Simplex**: 
   - Comunicación unidireccional
   - Solo un sentido (ej: radio FM)

2. **Half-Duplex**:
   - Bidireccional pero no simultánea
   - Un dispositivo transmite a la vez (ej: walkie-talkie)

3. **Full-Duplex**:
   - Bidireccional simultánea
   - Ambos pueden transmitir al mismo tiempo (ej: teléfono)

---

## 🐧 Sistemas Operativos y Linux

### Historia de Unix
- **ATT** (AT&T): Origen de Unix
- **BSD** (Berkeley Software Distribution)
- **System V**: Versión comercial
- **Minix**: SO educativo que inspiró Linux
- **GNU**: Proyecto de software libre
  - **GCC**: GNU Compiler Collection
  - **OpenSource**: Código abierto

### Linux
- **Kernel**: www.kernel.org
- **Versión**: Se especifica según CPU y arquitectura
- **Componentes**:
  - **Kernel**: Núcleo del sistema operativo
  - **Shell**: Interfaz de comandos
  - **Micro kernel**: Arquitectura modular

### Derivados
- **Darwin → macOS**: Base de Apple
- **Linux**: Múltiples distribuciones

---

## 💻 Conceptos de Sistemas Operativos

### Características
- **Mono Usuario vs Multi Usuario**
- **Mono Proceso vs Multi Proceso**
- **Tipos**:
  - Tiempo real (ej: sistemas ATM)
  - Tiempo compartido (sistemas comunes)

### Procesos
- **Proceso**: Programa en ejecución que está en CPU y memoria principal
  - Archivos .exe o ejecutables

### Estados de los Procesos
```
Ready → Running → Block → Ready
```

### Gestión de Recursos
- **Dispositivos**:
  - Interrupciones
  - Memoria

- **Memoria Swap**:
  - Proceso
  - Recursos
  - Usuarios

### Conceptos Avanzados
- **Tarea**: Son varios procesos relacionados
- **Procesos concurrentes**
- **Hilos (Threads) e Hijos**: Subprocesos de un proceso

### Paralelismo y Concurrencia
- **Paralelismo**: Ejecución simultánea real
- **Concurrencia**: Ejecución intercalada

### Sincronización
- **Race condition**: Condición de carrera cuando múltiples procesos acceden a recursos compartidos
- **Bloqueo**:
  - Activo
  - Pasivo

---

## 🖥️ CPU y Arquitecturas

### Tipos de CPU
- **RISC** (Reduced Instruction Set Computing):
  - Conjunto reducido de instrucciones
  - Más eficiente

- **CISC** (Complex Instruction Set Computing):
  - Intel usa esta arquitectura
  - Instrucciones complejas

### Red de Interconexión
- Conexión entre CPUs y otros componentes

---

## 🌐 Terminales

### Tipos de Terminales
1. **Terminales Tontas**: Sin procesamiento local
2. **Terminales INT**: Terminales inteligentes
3. **Terminal Virtual**: Emulación de terminal
4. **Cliente delgado**: Procesamiento mínimo, depende del servidor
5. **WWW**: Acceso vía navegador web

---

## 🔒 Seguridad y Configuraciones de Red

### NAT (Network Address Translation)
- Traduce direcciones IP privadas a públicas
- Permite que múltiples dispositivos compartan una IP pública

### Port Forwarding
- Redirige tráfico de un puerto específico a un dispositivo interno
- Útil para servidores y servicios

### DMZ (Zona Desmilitarizada)
- Subred física o lógica que actúa como red perimetral segura
- Se sitúa entre la LAN interna e Internet
- **Funciones**:
  - Alberga servidores públicos (web, correo, DNS, FTP)
  - Expone servicios al exterior sin comprometer la red interna
  - Aísla posibles ataques

---

## 📝 Conceptos Adicionales Importantes

### Configuración de Red
Para configurar correctamente una red necesitas:
1. **IP**: Dirección única del dispositivo
2. **MASK**: Define el rango de la red
3. **GATEWAY**: Router que conecta con otras redes (tiene asignada una dirección IP)
4. **DNS**: Resuelve nombres de dominio a IPs

### Protocolos y Estándares
- **802.IEEE**: Familia de estándares para redes
- **802.3**: Ethernet (cable)
- **802.11**: WiFi

### Sistema Operativo (Entre Hardware y Software)
- **Boster**: Cargador de arranque
- **PC**: Puede ejecutar DOS, Windows, Linux

---

## 🎯 Puntos Clave para el Examen

1. **Memoriza las 7 capas del modelo OSI** y sus funciones principales
2. **Diferencias entre TCP y UDP**: Orientado vs no orientado a conexión
3. **Componentes de una dirección IP completa**: IP, Mask, Gateway, DNS
4. **MAC vs IP**: Física vs lógica
5. **Tipos de comunicación**: Simplex, Half-Duplex, Full-Duplex
6. **Dispositivos por capa**:
   - Capa 1: HUB
   - Capa 2: Switch, Bridge, AP
   - Capa 3: Router
7. **BGP**: Protocolo de enrutamiento entre sistemas autónomos
8. **VLAN**: Segmentación lógica de redes
9. **DMZ**: Zona de seguridad para servidores públicos
10. **Estados de procesos**: Ready → Running → Block
11. **CSMA/CD**: Detección de colisiones en Ethernet
12. **DNS**: Puerto 53, convierte nombres a IPs

---

## ✅ Checklist de Estudio

- [ ] Modelo OSI completo (7 capas)
- [ ] Diferencia entre TCP y UDP
- [ ] Protocolos de capa 2 (CSMA/CD, MAC)
- [ ] Configuración IP (IP, Mask, Gateway, DNS)
- [ ] Tipos de redes (LAN, WAN, PAN)
- [ ] Dispositivos de red (Hub, Switch, Router)
- [ ] WiFi y estándares 802.11
- [ ] Conceptos de SO (procesos, threads, estados)
- [ ] Seguridad (NAT, DMZ, Port Forwarding)
- [ ] BGP y enrutamiento
- [ ] Historia de Unix/Linux
- [ ] Particiones de disco (MBR, GPT, tipos)
- [ ] Tema 4: Redes de Área Local completo
- [ ] Topologías LAN (bus, anillo, estrella, árbol)
- [ ] Ethernet, Token Ring, FDDI
- [ ] Interconexión de redes (repetidor, puente, switch, router)

---

## 💾 Particiones de Disco

### Tipos de Esquemas de Particionado

#### **MBR (Master Boot Record)**
- Esquema clásico, limitado a **4 particiones primarias**
- Soporta discos de hasta **2 TB**
- Puede tener particiones extendidas y lógicas para superar el límite de 4

#### **GPT (GUID Partition Table)**
- Esquema moderno (parte del estándar UEFI)
- Soporta hasta **128 particiones** (en Windows)
- Soporta discos de más de **2 TB**
- Más robusto: guarda múltiples copias de la tabla de particiones

### Tipos de Particiones (en MBR)

| Tipo | Descripción |
|------|-------------|
| **Primaria** | Máximo 4. Puede ser booteable. |
| **Extendida** | Solo 1 por disco. Contenedor de particiones lógicas. No almacena datos directamente. |
| **Lógica** | Viven dentro de la extendida. Se pueden crear ilimitadas (teóricamente). |

### Tipos de Particiones por Sistema de Archivos

| Sistema de archivos | SO | Características |
|---|---|---|
| **ext4** | Linux | Más usado en Linux. Journaling. |
| **ext3** | Linux | Versión anterior con journaling |
| **ext2** | Linux | Sin journaling |
| **NTFS** | Windows | Journaling, permisos, cifrado |
| **FAT32** | Universal | Compatible con todos los SO. Límite de 4 GB por archivo |
| **exFAT** | Universal | Sin límite de tamaño de archivo. Usado en USBs/SD |
| **swap** | Linux | Partición de intercambio (memoria virtual) |
| **XFS** | Linux | Alto rendimiento, usado en servidores |
| **Btrfs** | Linux | Moderno, snapshots, RAID integrado |

### Particiones Típicas en Linux

```
/         → Raíz del sistema (obligatoria)
/boot     → Archivos de arranque (kernel, grub)
/home     → Datos de usuarios
/var      → Logs, bases de datos, archivos variables
/tmp      → Archivos temporales
swap      → Memoria de intercambio
/usr      → Programas y librerías del sistema
/etc      → Archivos de configuración
```

### Comandos útiles en Linux

```bash
lsblk               # Lista dispositivos de bloque y particiones
fdisk -l            # Lista particiones (MBR)
gdisk -l            # Lista particiones (GPT)
df -h               # Espacio en disco usado/libre
mount               # Ver particiones montadas
blkid               # Ver UUID y tipo de cada partición
```

---

## 🌐 TEMA 4: Redes de Área Local (LAN)

### 1. Introducción

- Para conectar **n computadores** se puede usar una red de enlaces **punto a punto**
  - Requiere $\frac{n^2 - n}{2}$ conexiones (muy costoso al crecer)
- **Solución LAN**: uso de un **medio compartido** en entornos geográficos reducidos

#### Características de una LAN
- Alta velocidad
- Difusión
- Pocos usuarios
- Mayor fiabilidad
- Propiedad privada
- Inicialmente basadas en medio de transmisión compartido

#### Otros tipos de redes (WANs)
- Para largas distancias
- Usan canales de comunicación y elementos activos de conmutación
- Distintas características: velocidad, retardos, técnicas de conmutación, etc.

---

### 2. Topologías LAN

| Topología | Tipo | Descripción |
|-----------|------|-------------|
| **Bus** | Difusión | Todas las estaciones comparten un cable lineal |
| **Anillo** | Punto a punto | Estaciones conectadas en un anillo cerrado |
| **Árbol** | Difusión | Extensión del bus con ramificaciones |
| **Estrella** | Punto a punto | Todas conectadas a un nodo central (hub/switch) |

> ⚠️ **Importante**: La topología lógica puede diferir de la física.  
> Ej: lo que parece una estrella puede funcionar como un anillo o un bus.

![[Redes con Linux LAN Topologias-20260829004131.png]]

#### Cableado Estructurado
- Con independencia de la topología, tiende a una distribución en **árbol**
- A cada puesto de trabajo llega un cable con su conector

#### Ventajas y Desventajas por Topología

| Topología | Ventajas | Desventajas |
|-----------|----------|-------------|
| **Bus** | Cableado mínimo (barato), fácil de extender añadiendo estaciones | Un corte en el cable principal afecta a toda la red; un único dominio de colisión; difícil de localizar fallos |
| **Anillo** | Reparto equitativo del medio (cada estación tiene su turno); sin colisiones (token passing) | Fallo de una estación o repetidor puede romper el anillo completo (mitigable con anillo doble o bypass); latencia crece con el nº de estaciones |
| **Estrella** | Fallo de un enlace o estación no afecta al resto; fácil de gestionar y ampliar; fácil localización de fallos | Depende totalmente del nodo central (hub/switch): si falla, cae toda la red; más cableado que el bus |
| **Árbol** | Combina la simplicidad del bus con la escalabilidad jerárquica; permite segmentar tráfico por ramas | Si falla un nodo/enlace troncal, se pierden todas las ramas que dependen de él; más complejo de cablear que una estrella simple |

> 💡 En la práctica, **red directa** (punto a punto, ej. anillo, estrella) vs **red indirecta/de difusión** (medio compartido, ej. bus, árbol) determina si se necesita control de acceso al medio (difusión) o no (punto a punto).

---

### 3. Direccionamiento en las LAN

- Cada estación necesita un **identificador único** → **Dirección física o MAC**
- Se usan identificadores de **48 bits** (norma IEEE)
- Cada trama incluye campos de **origen** y **destino**

#### Direcciones IEEE de 48 bits
- Ejemplo: `00:20:AF:DC:A6:12`
  - `00:20:AF` → Fabricante (3Com)
  - `DC:A6:12` → Adaptador de red específico
- **Dirección de difusión (broadcast)**: `FF:FF:FF:FF:FF:FF`
- Únicas a nivel mundial (garantizadas por IEEE)

#### NIC (Network Interface Card / Adaptador de Red)
- Hardware específico para conectarse a una red local
- Se encarga de: transmisión, recepción, interfaces, cálculo de CRC
- **Ventajas**:
  - Independiza la velocidad de la red de la CPU central
  - Aísla el computador de la actividad de la red
- Son específicos para cada tecnología de red

---

### 4. Control de Acceso al Medio (MAC)

#### Arquitectura de las LAN (IEEE 802)

```
┌──────────────┐
│     LLC      │  ← Control de errores y flujo
├──────────────┤
│     MAC      │  ← Acceso al medio, direccionamiento, tramas
├──────────────┤
│  Nivel Físico│  ← Codificación, sincronización, transmisión
└──────────────┘
```

**LLC (Logical Link Control)**:
- Control de errores
- Control de flujo
- Interfaz con capas superiores
- En LANs de alta fiabilidad, a veces se delega a capas superiores

**MAC (Media Access Control)**:
- Ensamblado/desensamblado de tramas
- Gestión de acceso al medio
- Direccionamiento físico
- Delimitación de tramas
- Detección de errores

**Estándares IEEE 802**:
- `802.2` → LLC
- `802.3` → Ethernet (CSMA/CD)
- `802.4` → Token Bus
- `802.5` → Token Ring
- `802.6` → MAN
- `802.11` → WiFi (Wireless LAN)
- `802.15.1` → Bluetooth (WPAN)
- `802.15.4` → ZigBee (Sensor Networks)
- `802.16` → WiMAX (Wireless MAN)

#### Métodos de Control de Acceso

Todas las LAN/MAN deben resolver **dónde** y **cómo** se controla el acceso al medio compartido:

- **Dónde**: control **centralizado** (una estación decide) vs **distribuido** (cada estación decide)
- **Cómo**: depende de la topología; puede ser **síncrono** o **asíncrono**

| Método | Descripción |
|--------|-------------|
| **Competición/Contienda** | Las estaciones compiten por el medio (CSMA/CD) |
| **Reserva** | Se reserva tiempo para transmitir |
| **Rotación circular / Paso de testigo (Token)** | Solo transmite quien tiene el testigo |

> 📚 El temario se centra en las topologías de **bus** (competición) y **anillo** (paso de testigo).

---

### 4.2 CSMA/CD (Control de acceso en buses)

**Algoritmo CSMA/CD**:
1. Comprobar estado del canal
2. Si **libre** → transmitir inmediatamente
3. Si **ocupado** → esperar a que quede libre
4. Durante transmisión, detectar colisiones
5. Si hay colisión → interrumpir transmisión
6. Esperar tiempo aleatorio → reintentar

#### ¿Por qué hay colisiones?
- Existe un retardo de propagación de la señal
- Dos estaciones pueden "ver" el canal libre al mismo tiempo y transmitir simultáneamente

#### Binary Exponential Backoff
- Tras una colisión, cada estación espera un tiempo **pseudo-aleatorio**
- Fórmula: $\text{Espera} = 2 \times slot \times [0, 1, ..., 2^{N_{colisiones}} - 1]$
- La espera aumenta con cada colisión sucesiva

---

### 4.3 Ethernet (IEEE 802.3)

- Desarrollada en los años 70
- Gran éxito comercial
- Inicialmente usaba **cable coaxial** en bus
- Método de acceso: **CSMA/CD**
- Codificación: **Manchester**

#### Formato de Trama Ethernet

```
| Preámbulo (7) | IFD (1) | Dst (6) | Src (6) | Tipo/Long (2) | Datos (46-1500) | CRC (4) |
```

![[Redes con Linux LAN Trama Ethernet-20260829004132.png]]

- Total: **64 a 1518 bytes**
- Datos mínimos: **46 bytes** (se rellena con padding si es necesario)
- Campo **Tipo/Longitud**:
  - En Ethernet → tipo de paquete superior (IP, ARP...)
  - En 802.3 → longitud del campo de datos (trama LLC)

#### Tamaño mínimo de trama
- 64 bytes = 512 bits
- En Ethernet 10 Mbps → tiempo mínimo de transmisión = **51.2 µs**
- Garantiza que la colisión se detecte **durante** la transmisión
- Implica una separación máxima entre estaciones

#### Versiones de Ethernet

| Versión | Velocidad | Estándar | Medios |
|---------|-----------|----------|--------|
| Ethernet | 10 Mbps | 802.3 | Coaxial (10BASE-5, 10BASE-2), UTP (10BASE-T), Fibra (10BASE-F) |
| Fast Ethernet | 100 Mbps | 802.3u | UTP Cat 3/5, STP, Fibra |
| Gigabit Ethernet | 1 Gbps | 802.3z | Fibra, STP, UTP Cat 5 |

#### Comparación Ethernet vs Fast Ethernet

| Característica | Ethernet | Fast Ethernet |
|---------------|----------|---------------|
| Velocidad | 10 Mbps | 100 Mbps |
| Long. máxima | 2.5 km | 200 m |
| Repetidores | 4 | 2 |
| Dist. rep-PC | 500m/200m/100m | 100m |

#### Rangos y velocidades Ethernet

| Estándar | Velocidad | UTP | Coaxial | Fibra MM | Fibra MM |
|----------|-----------|-----|---------|----------|----------|
| 10Base5 / 10BaseT | 10 Mbps | 100 m | 500 m | 2000 m | 25000 m |
| 100BaseT | 100 Mbps | 100 m | 500 m | 500 m | 20000 m |
| 1000BaseT | 1000 Mbps | 25 m | 25 m | 500 m | 2000 m |

#### Gigabit Ethernet (802.3z) — Detalles
- Medios físicos: fibra óptica, STP, UTP categoría 5 (4 pares)
- Distancia máxima: entre **500 m y 2.5 km** (según el medio)
- Sigue usando **CSMA/CD** como método de acceso
- **Uso principal**: interconectar conmutadores (switches) de redes Fast Ethernet, más que conectar estaciones finales directamente

---

### 4.4 Control de Acceso en Anillos (Token Passing)

- Método: **paso de testigo** (token)
- Control equitativo y flexible (con prioridades)

#### Estados del Repetidor en un Anillo

| Estado | Descripción |
|--------|-------------|
| **Escucha** | "Escucha" todo lo que circula por el anillo |
| **Transmisión** | Pone datos en el anillo |
| **Cortocircuito** | Desvía el tráfico en caso de fallo |

#### Funcionamiento del Token

1. En reposo: el **testigo** circula vacío por el anillo
2. Una estación que quiere transmitir **espera** a recibir el testigo
3. **Modifica** el testigo y lo convierte en comienzo de trama
4. Añade los campos de la trama y la envía
5. La trama da la **vuelta al anillo** y es copiada por el destino
6. La estación **emisora retira** la trama y emite un nuevo testigo

![[Redes con Linux LAN Token Passing-20260829004133.png]]

> ⚠️ Una estación solo puede retener el testigo por un **tiempo limitado**

#### Mantenimiento del Anillo
- Una estación actúa como **monitora**:
  - **Pérdida del testigo**: si pasa cierto tiempo sin testigo, genera uno nuevo
  - **Trama no retirada**: detectada mediante el **bit monitor**

---

### 4.5 Token Ring (IEEE 802.5)

- Método: **paso de testigo** en topología de **anillo**
- Medios: UTP, STP o fibra óptica
- Velocidades: **4, 16 o 100 Mbps**
- Algo ineficiente para **cargas bajas** (espera el testigo)
- Más **equitativo** para cargas altas
- Soporta **prioridades**

#### Formato de Trama IEEE 802.5

```
| SD(1) | Acceso(1) | Tipo(1) | Dst(6) | Src(6) | Datos(≥0) | CRC(4) | ED(1) | Estado(1) |
```

- **Campo de acceso**: `PPP T M RRR` (prioridad, testigo, monitor, reserva)
- **Campo de estado**: `A C rr A C rr`
- **Formato del testigo**: `SD | Acceso | ED`

---

### 4.6 FDDI (Fiber Distributed Data Interface)

- Paso de testigo en anillo a **100 Mbps**
- Hasta **200 km** de longitud del anillo
- Hasta **1000 estaciones**
- Usado habitualmente como **backbone** para interconectar LANs más lentas

#### Diferencias con Token Ring (802.5)

| Característica | Token Ring (802.5) | FDDI |
|---------------|-------------------|------|
| Al transmitir | Espera a recibir sus tramas | Libera testigo inmediatamente |
| Prioridades | Sí, con campos en trama | Sí, método diferente |
| Tráfico | Solo datos | Datos (asíncrono) + multimedia (síncrono: video, audio) |

---

### Resumen de Estándares LAN

| Estándar | Nombre | Velocidad |
|----------|--------|-----------|
| 802.3 | Ethernet | 10 Mbps |
| 802.3u | Fast Ethernet | 100 Mbps |
| 802.3z | Gigabit Ethernet | 1 Gbps |
| 802.5 | Token Ring | 4/16/100 Mbps |
| FDDI | Fiber Distributed Data Interface | 100 Mbps |
| 802.11 | WiFi | Variable |
| ATM | Asynchronous Transfer Mode | Variable |

---

### 5. Interconexión de Redes Locales

#### Conceptos Previos

- **Dominio de colisión**: conjunto de estaciones que se ven afectadas por una colisión
- **Dominio de difusión**: conjunto de estaciones que reciben un broadcast

#### Dispositivos de Interconexión

##### 🔁 Repetidor (Capa 1 - Física)
- Regenera la señal para que llegue más lejos
- Conecta segmentos de red
- **No entiende** el formato de trama ni las direcciones
- Copia cualquier señal eléctrica (incluyendo colisiones)
- **Mantiene un único dominio de colisión**

##### 🔀 Hub (Concentrador) (Capa 1 - Física)
- Repetidor **multi-puerto**
- Crea una topología física de estrella con lógica de bus/anillo
- Todos los dispositivos comparten el ancho de banda
- Mantiene un único dominio de colisión

##### 🌉 Puente / Bridge (Capa 2 - Enlace)
- Conecta segmentos de red con diferente MAC
- Almacena la trama y la retransmite si es necesario
- **Analiza solo direcciones físicas**
- **Establece dominios de colisión separados** → mejor rendimiento
- Mantiene **un único dominio de difusión**

**Tipos de puente**:
- **Transparente**: transparente para las estaciones. Construye tabla de encaminamiento aprendiendo las MACs
- **Source Routing**: la trama lleva el campo con la ruta completa. Usado en Token Ring. Requiere colaboración de los computadores

##### 🔃 Switch / Conmutador (Capa 2 - Enlace)
- Puente **multi-puerto** de alta prestación
- El tráfico se envía **solo al destino** (no por difusión)
- **Conmutación hardware** (más rápido que puentes)
- Permite **varias comunicaciones simultáneas**
- Puede conectar segmentos con distinto ancho de banda
- Más puertos y menor costo por puerto que los puentes
- **Reemplaza a los puentes** en la mayoría de instalaciones

##### 🗺️ Router (Capa 3 - Red)
- Interconecta redes con igual o **distinta tecnología** (LANs y WANs)
- Analiza **direcciones de red** (ej: IP) para enrutar paquetes
- Requiere esquemas de direccionamiento adicionales
- **Mantiene dominios de difusión separados** (uno por red)

#### Tabla Comparativa de Dispositivos

| Dispositivo | Capa OSI | Dom. Colisión | Dom. Difusión | Velocidad |
|------------|----------|--------------|--------------|-----------|
| Repetidor | 1 (Física) | Único | Único | Baja |
| Hub | 1 (Física) | Único | Único | Baja |
| Puente | 2 (Enlace) | Separa | Único | Media |
| Switch | 2 (Enlace) | Separa | Único | Alta |
| Router | 3 (Red) | Separa | Separa | Alta |

#### Tipos de Transmisión LAN

| Tipo | Descripción |
|------|-------------|
| **Unicast** | Un paquete de una fuente a un destino específico |
| **Multicast** | Un paquete copiado y enviado a un subconjunto de nodos |
| **Broadcast** | Un paquete copiado y enviado a **todos** los nodos de la red |

---

## ✅ Checklist de Estudio

- [ ] Modelo OSI completo (7 capas)
- [ ] Diferencia entre TCP y UDP
- [ ] Protocolos de capa 2 (CSMA/CD, MAC)
- [ ] Configuración IP (IP, Mask, Gateway, DNS)
- [ ] Tipos de redes (LAN, WAN, PAN)
- [ ] Dispositivos de red (Hub, Switch, Router)
- [ ] WiFi y estándares 802.11
- [ ] Conceptos de SO (procesos, threads, estados)
- [ ] Seguridad (NAT, DMZ, Port Forwarding)
- [ ] BGP y enrutamiento
- [ ] Historia de Unix/Linux
- [ ] Particiones de disco (MBR, GPT, tipos)
- [ ] Tema 4: Redes de Área Local completo
- [ ] Topologías LAN (bus, anillo, estrella, árbol)
- [ ] Ethernet, Token Ring, FDDI
- [ ] Interconexión de redes (repetidor, puente, switch, router)

---

**¡Buena suerte en tu examen de Redes con Linux! 🚀**
