import os
import sys

# Forzar a Python a encontrar Graphviz en Windows
graphviz_path = r"C:\Program Files\Graphviz\bin"
if graphviz_path not in os.environ["PATH"]:
    os.environ["PATH"] += os.pathsep + graphviz_path

# Importar las herramientas principales de renderizado
from diagrams import Cluster, Diagram, Edge

# Importar componentes oficiales de AWS
from diagrams.aws.database import RDS
from diagrams.aws.network import TransitGateway
from diagrams.aws.storage import S3

# IMPORTACIÓN CORREGIDA PARA AZURE (Compatibilidad total de versiones)
from diagrams.azure.compute import VM
from diagrams.azure.network import TrafficManagerProfiles, VirtualNetworks

# Configurar el lienzo del diagrama
with Diagram("Multi-Cloud Architecture (AWS + Azure)", show=True, direction="LR"):
    
    # Entrada Global de Usuarios utilizando el componente correcto
    dns_routing = TrafficManagerProfiles("Azure Traffic Manager\n(Global Routing)")

    # Bloque de Infraestructura en Microsoft Azure
    with Cluster("Microsoft Azure Cloud (Front-End)"):
        # Contenedor de Red de Azure
        azure_network = VirtualNetworks("Azure VNet")
        
        with Cluster("Web App Pool"):
            azure_vms = [VM("Web UI Node 1"),
                         VM("Web UI Node 2")]
                
    # Bloque de Infraestructura en Amazon Web Services (AWS)
    with Cluster("Amazon Web Services (Back-End)"):
        with Cluster("AWS VPC"):
            with Cluster("Secure Data Subnet"):
                aws_rds = RDS("PostgreSQL Primary")
                
            aws_s3 = S3("Global Assets Storage")
            aws_tgw = TransitGateway("AWS Transit Gateway")

    # --- Flujo de Conexiones Automatizadas ---
    
    # 1. Tráfico externo llega a Azure Vms
    dns_routing >> azure_vms
    
    # 2. Conexión VPN/Inter-Cloud híbrida simulada
    inter_cloud_pipe = Edge(color="red", style="dashed", label="Secure VPN / ExpressRoute")
    
    # Las VMs de Azure mandan los datos al Gateway de AWS
    azure_vms >> inter_cloud_pipe >> aws_tgw
    
    # 3. El Gateway de AWS distribuye las peticiones internas
    aws_tgw >> aws_rds
    aws_tgw >> aws_s3
