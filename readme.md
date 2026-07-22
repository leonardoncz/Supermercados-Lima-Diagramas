# Arquitecturas Cloud con Python

Repositorio para diseñar y generar diagramas de arquitectura cloud mediante **Python**, **Diagrams** y **Graphviz**.

El objetivo es mantener diagramas de arquitectura claros, reproducibles y fáciles de actualizar para los proyectos de **Supermercados Lima**.

---

## 1. Requisitos

Antes de ejecutar cualquier diagrama, instalar:

* Python 3.10 o superior
* Diagrams
* Graphviz

### Instalar Diagrams

Desde la raíz del repositorio:

```bash
pip install diagrams
```

### Instalar Graphviz

En Windows, abrir PowerShell y ejecutar:

```powershell
winget install graphviz
```

Si Graphviz se instala manualmente, verificar que durante la instalación esté habilitada la opción:

```text
Add Graphviz to the system PATH
```

---

## 2. Configuración de Graphviz en Windows

Para evitar errores como:

```text
ExecutableNotFound: failed to execute 'dot'
```

se recomienda agregar Graphviz al `PATH` desde el propio script.

Utilizar esta configuración al inicio de los archivos `.py`:

```python
import os

graphviz_path = r"C:\Program Files\Graphviz\bin"

if graphviz_path not in os.environ["PATH"]:
    os.environ["PATH"] += os.pathsep + graphviz_path
```

Luego importar `diagrams`:

```python
from diagrams import Diagram, Cluster, Edge
```

> Si Graphviz está instalado en otra ubicación, actualizar `graphviz_path` con la ruta correcta.

---

## 3. Estructura básica

Ejemplo mínimo:

```python
import os

# Graphviz
graphviz_path = r"C:\Program Files\Graphviz\bin"

if graphviz_path not in os.environ["PATH"]:
    os.environ["PATH"] += os.pathsep + graphviz_path


from diagrams import Diagram, Cluster

from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS


with Diagram(
    "Mi Arquitectura",
    show=True,
    direction="LR"
):

    with Cluster("VPC"):

        web = EC2("Servidor Web")
        db = RDS("Base de Datos")

        web >> db
```

---

## 4. Ejecutar un diagrama

Desde la terminal, ubicarse en la carpeta donde está el archivo y ejecutar:

```bash
python mi_diagrama.py
```

El proceso generará el archivo gráfico correspondiente, normalmente en formato `.png`, y lo abrirá automáticamente si se utiliza:

```python
show=True
```

---

## 5. Estructura recomendada de arquitectura

Los diagramas deben representar la arquitectura lógica y de red de forma clara.

Siempre que corresponda, organizar los componentes mediante:

```text
Cloud / Región
│
├── VPC / VCN / VNet
│   │
│   ├── Public / Edge Subnet
│   │
│   ├── Private Application Subnet
│   │
│   ├── Private Database Subnet
│   │
│   └── Private Data Subnet
│
├── Security / IAM
│
├── Monitoring / Observability
│
└── Connectivity / DR
```

### Reglas generales

* Usar `Cluster` para representar límites lógicos o de red.
* Agrupar componentes dentro de su `VPC`, `VCN` o `VNet` cuando corresponda.
* Separar visualmente redes públicas y privadas.
* Diferenciar Application, Database, Data, Security y DR.
* Utilizar nombres de servicios reales cuando exista un ícono disponible.
* Evitar utilizar componentes genéricos si existe un ícono oficial del proveedor.
* Mantener los flujos de comunicación explícitos.
* Evitar conexiones innecesarias que generen líneas cruzadas.
* Utilizar colores y estilos de línea únicamente cuando aporten significado.

Ejemplo:

```text
Azul      → Flujo de aplicación
Naranja   → Flujo de datos / Analytics
Verde     → Conectividad entre nubes
Rojo      → Backup / Disaster Recovery
Gris      → Monitoring / Security / Control
```

---

# 6. ¿Qué hacer si un módulo o componente falla?

Este es el procedimiento obligatorio antes de modificar el código.

## Paso 1: Identificar el error

Ejemplo:

```text
ImportError: cannot import name 'ExpressRoute'
```

No asumir que el nombre de la clase es correcto.

Las clases disponibles pueden cambiar según la versión instalada de `diagrams`.

---

## Paso 2: Consultar las clases disponibles

Usar Python para inspeccionar el módulo.

Ejemplo:

```powershell
python -c "import diagrams.azure.network as m; print([x for x in dir(m) if not x.startswith('_')])"
```

Para OCI:

```powershell
python -c "import diagrams.oci.network as m; print([x for x in dir(m) if not x.startswith('_')])"
```

El resultado muestra las clases realmente disponibles en la instalación local.

---

## Paso 3: Buscar el equivalente correcto

Por ejemplo, si se intentó importar:

```python
from diagrams.azure.network import ExpressRoute
```

pero aparece:

```text
ImportError
```

y la inspección devuelve:

```text
ExpressrouteCircuits
```

entonces utilizar:

```python
from diagrams.azure.network import ExpressrouteCircuits
```

No inventar nombres de clases.

---

## Paso 4: Verificar el módulo correcto

Si aparece:

```text
ModuleNotFoundError
```

por ejemplo:

```text
No module named 'diagrams.azure.ai'
```

verificar los módulos disponibles y consultar la documentación de la versión instalada.

Ejemplo:

```powershell
python -c "import diagrams.azure as a; print([x for x in dir(a) if not x.startswith('_')])"
```

También se puede inspeccionar un módulo específico:

```powershell
python -c "import diagrams.azure.ml as m; print([x for x in dir(m) if not x.startswith('_')])"
```

---

## Paso 5: Usar un componente equivalente

Si el servicio que se necesita no tiene un ícono disponible en la versión instalada:

1. Buscar un servicio equivalente disponible.
2. Si no existe, utilizar temporalmente un componente genérico.
3. Mantener el nombre real del servicio en la etiqueta.
4. Documentar el reemplazo en el código.

Ejemplo:

```python
from diagrams.onprem.compute import Server

api_gateway = Server("API Gateway")
```

Esto permite mantener la arquitectura funcional aunque la librería no disponga del ícono específico.

> El componente genérico debe utilizarse como último recurso, no como primera opción.

---

# 7. Verificar la instalación

Para comprobar que Diagrams está instalado:

```powershell
pip show diagrams
```

Para comprobar Graphviz:

```powershell
dot -V
```

Para comprobar Python:

```powershell
python --version
```

Si `dot -V` falla, Graphviz no está correctamente configurado en el `PATH`.

Si `pip show diagrams` no devuelve información, instalar:

```powershell
pip install diagrams
```

---

# 8. Buenas prácticas

### Antes de hacer commit

Verificar:

```bash
python archivo.py
```

El script debe ejecutarse sin errores.

Además:

* Confirmar que el diagrama generado representa correctamente la arquitectura.
* Verificar que los componentes están dentro del `VPC`, `VCN` o `VNet` correspondiente.
* Revisar que las conexiones sean lógicas.
* Evitar componentes duplicados.
* No incluir archivos temporales innecesarios.
* Mantener nombres de archivos descriptivos.

Ejemplo:

```text
oci_azure_multicloud.py
aws_network_architecture.py
azure_data_platform.py
```

---

# 9. Flujo de trabajo recomendado

```text
1. Crear o actualizar el script Python
              │
              ▼
2. Verificar los módulos e íconos disponibles
              │
              ▼
3. Ejecutar el script
              │
              ▼
4. Revisar visualmente el diagrama
              │
              ▼
5. Validar arquitectura y conexiones
              │
              ▼
6. Corregir errores
              │
              ▼
7. Ejecutar nuevamente
              │
              ▼
8. Hacer commit y push
```

---

# 10. Comandos rápidos

### Instalar dependencias

```bash
pip install diagrams
```

### Ver versión de Diagrams

```bash
pip show diagrams
```

### Verificar Graphviz

```bash
dot -V
```

### Ejecutar un diagrama

```bash
python nombre_archivo.py
```

### Consultar clases disponibles

```powershell
python -c "import diagrams.azure.network as m; print([x for x in dir(m) if not x.startswith('_')])"
```

Cambiar el módulo según el proveedor y servicio que se necesite consultar.

---

## Recursos

* Documentación de Diagrams: https://diagrams.mingrammer.com/
* Repositorio de Diagrams: https://github.com/mingrammer/diagrams
* Graphviz: https://graphviz.org/

---

## About

Diagramas de arquitectura cloud para **Supermercados Lima**.

Tecnologías principales:

* Python
* Diagrams
* Graphviz
* AWS
* Microsoft Azure
* Oracle Cloud Infrastructure (OCI)
* Arquitecturas Multi-Cloud
