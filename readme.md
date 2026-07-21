# Arquitecturas en la Nube con Python

## Requisitos e Instalacion rapida

### 1. Instalar la libreria de Python
Abre tu terminal en la carpeta raiz y ejecuta:
```bash
pip install diagrams
```

### 2. Instalar el motor de diseño (Graphviz)
La libreria necesita Graphviz instalado en tu sistema operativo para renderizar las imagenes. Abre PowerShell como Administrador e instalalo con el siguiente comando:
```powershell
winget install graphviz
```
Nota: Si lo instalas de forma manual con el instalador ejecutable de su web oficial, asegurate de marcar la casilla "Add Graphviz to the system PATH" durante el asistente de instalacion.

---

## Como crear o ejecutar un diagrama

1. Estructura base del codigo: Para evitar errores de rutas de Windows (ExecutableNotFound), todos tus scripts deben forzar la ruta de Graphviz en las primeras lineas. Usa esta plantilla base:

```python
import os
from diagrams import Cluster, Diagram, Edge
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS

# 1. Parche obligatorio para Windows (Graphviz PATH)
graphviz_path = r"C:\Program Files\Graphviz\bin"
if graphviz_path not in os.environ["PATH"]:
    os.environ["PATH"] += os.pathsep + graphviz_path

# 2. Definicion del diagrama
with Diagram("Mi Arquitectura", show=True, direction="LR"):
    with Cluster("VPC"):
        web = EC2("Servidor Web")
        db = RDS("Base de Datos")
        
    web >> db  # Conexion directa automatica
```

2. Ejecucion: Ejecuta el archivo en tu consola:
   ```bash
   python mi_diagrama.py
   ```
   Al finalizar el proceso, se generara una imagen .png en la misma carpeta y se abrira automaticamente en tu pantalla.

---

## Recursos Utiles
* Catalogo de Iconos: Revisa la Documentacion Oficial de Diagrams (https://mingrammer.com) para ver como importar elementos especificos de Azure, AWS, GCP, Kubernetes o Programacion.
* Flujos avanzados: Puedes usar operadores como >> (flujo a la derecha), << (flujo a la izquierda) o - (conexion neutral sin flechas) para controlar las conexiones de tu topologia.