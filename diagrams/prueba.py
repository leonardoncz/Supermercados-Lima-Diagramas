import os

# ============================================================
# CONFIGURACIÓN DE GRAPHVIZ
# ============================================================

graphviz_path = r"C:\Program Files\Graphviz\bin"

if graphviz_path not in os.environ["PATH"]:
    os.environ["PATH"] += os.pathsep + graphviz_path


# ============================================================
# IMPORTACIONES
# ============================================================

from diagrams import Diagram, Cluster, Edge

# ------------------------------------------------------------
# OCI
# ------------------------------------------------------------

from diagrams.onprem.compute import Server
from diagrams.onprem.database import Oracle


# ------------------------------------------------------------
# AZURE - IA / ML
# ------------------------------------------------------------

from diagrams.azure.ml import (
    MachineLearningServiceWorkspaces,
    CognitiveServices
)


# ------------------------------------------------------------
# AZURE - ANALYTICS
# ------------------------------------------------------------

from diagrams.azure.analytics import (
    AzureSynapseAnalytics,
    AzureDataExplorerClusters
)


# ------------------------------------------------------------
# AZURE - DISASTER RECOVERY
# ------------------------------------------------------------

from diagrams.azure.migration import (
    RecoveryServicesVaults
)

from diagrams.azure.storage import (
    BlobStorage
)


# ------------------------------------------------------------
# AZURE - NETWORKING
# ------------------------------------------------------------

from diagrams.azure.network import (
    ExpressrouteCircuits,
    VirtualNetworks,
    VirtualNetworkGateways
)


# ============================================================
# DIAGRAMA PRINCIPAL
# ============================================================

with Diagram(
    "Enterprise Multi-Cloud Architecture - OCI & Azure",
    show=True,
    direction="LR",
    graph_attr={
        "fontsize": "20",
        "pad": "0.5",
        "nodesep": "0.8",
        "ranksep": "1.2",
    },
):


    # ========================================================
    #
    #                    ORACLE CLOUD (OCI)
    #
    # ========================================================

    with Cluster(
        "Oracle Cloud Infrastructure (OCI)\n"
        "Core Empresarial & IaaS"
    ):


        # ====================================================
        # IAM
        # ====================================================

        oci_iam = Server(
            "IAM\nIdentity & Access"
        )


        # ====================================================
        # NETWORKING OCI
        # ====================================================

        with Cluster("Networking"):

            oci_network = Server(
                "VCN / Networking\nPrivate Network"
            )

            oci_connectivity = Server(
                "OCI Private Connectivity\n"
                "VPN / Interconnect"
            )


        # ====================================================
        # APPLICATION & API
        # ====================================================

        with Cluster("Application & API Layer"):

            oci_portal = Server(
                "Web Portal"
            )

            oci_api = Server(
                "API Gateway"
            )

            oci_app = Server(
                "Application\nServices"
            )


        # ====================================================
        # CORE EMPRESARIAL
        # ====================================================

        with Cluster("Core Empresarial"):

            oci_erp = Server(
                "ERP\nEnterprise Systems"
            )

            oci_legacy = Server(
                "Legacy Systems"
            )


        # ====================================================
        # BASES DE DATOS
        # ====================================================

        with Cluster("Databases"):

            oci_db = Oracle(
                "Transactional\nDatabases"
            )


        # ====================================================
        # DATA & STORAGE
        # ====================================================

        with Cluster("Data & Storage"):

            oci_lakehouse = Server(
                "Data Lakehouse"
            )

            oci_storage = Server(
                "Object / Block\nStorage"
            )


        # ====================================================
        # MONITORING
        # ====================================================

        oci_monitoring = Server(
            "Monitoring &\nObservability"
        )


        # ====================================================
        #
        #                FLUJOS INTERNOS OCI
        #
        # ====================================================

        # Portal → API
        oci_portal >> Edge(
            color="darkblue"
        ) >> oci_api


        # API → Application
        oci_api >> Edge(
            color="darkblue"
        ) >> oci_app


        # Application → ERP
        oci_app >> Edge(
            color="darkblue"
        ) >> oci_erp


        # Application → Legacy
        oci_app >> Edge(
            color="darkblue"
        ) >> oci_legacy


        # ERP → Database
        oci_erp >> Edge(
            color="darkblue"
        ) >> oci_db


        # Legacy → Storage
        oci_legacy >> Edge(
            color="darkblue"
        ) >> oci_storage


        # ERP + DB + Legacy → Lakehouse
        [
            oci_erp,
            oci_db,
            oci_legacy
        ] >> Edge(
            color="darkorange",
            label="ETL / Data Sync"
        ) >> oci_lakehouse


        # OCI Networking
        oci_network >> Edge(
            color="grey"
        ) >> [
            oci_portal,
            oci_api,
            oci_app,
            oci_erp,
            oci_legacy,
            oci_db,
            oci_storage
        ]


        # IAM
        oci_iam >> Edge(
            style="dotted",
            color="purple",
            label="Access Control"
        ) >> [
            oci_portal,
            oci_api,
            oci_app,
            oci_db,
            oci_storage
        ]


        # Monitoring
        oci_monitoring >> Edge(
            style="dotted",
            color="grey",
            label="Telemetry"
        ) >> [
            oci_app,
            oci_erp,
            oci_legacy,
            oci_db,
            oci_network
        ]


    # ========================================================
    #
    #                INTEGRACIÓN SEGURA
    #
    # ========================================================

    secure_integration = Server(
        "Secure Multi-Cloud\n"
        "Integration\n"
        "IPSec VPN / Private Interconnect"
    )


    # ========================================================
    #
    #                       AZURE
    #
    # ========================================================

    with Cluster(
        "Microsoft Azure\n"
        "AI, Analytics & Disaster Recovery"
    ):


        # ====================================================
        # AZURE NETWORKING
        # ====================================================

        with Cluster("Azure Networking"):

            azure_vnet = VirtualNetworks(
                "Azure VNet"
            )

            azure_vpn_gateway = VirtualNetworkGateways(
                "VPN Gateway"
            )

            azure_expressroute = ExpressrouteCircuits(
                "ExpressRoute\nPrivate Connectivity"
            )


        # ====================================================
        # INTELIGENCIA ARTIFICIAL
        # ====================================================

        with Cluster("Artificial Intelligence"):

            azure_ml = MachineLearningServiceWorkspaces(
                "Azure Machine Learning\n"
                "ML Models"
            )

            azure_vision = CognitiveServices(
                "Azure Cognitive Services\n"
                "Vision / AI"
            )


        # ====================================================
        # ANALÍTICA
        # ====================================================

        with Cluster("Advanced Analytics"):

            azure_analytics = AzureSynapseAnalytics(
                "Azure Synapse Analytics\n"
                "Big Data"
            )

            azure_heatmaps = AzureDataExplorerClusters(
                "Azure Data Explorer\n"
                "Telemetry / Heat Maps"
            )


        # ====================================================
        # DISASTER RECOVERY
        # ====================================================

        with Cluster("Disaster Recovery"):

            azure_dr_vault = RecoveryServicesVaults(
                "Recovery Services Vault\n"
                "Backup & Replica"
            )

            azure_dr_storage = BlobStorage(
                "Azure Blob Storage\n"
                "DR / Backup Storage"
            )


        # ====================================================
        #
        #                FLUJOS INTERNOS AZURE
        #
        # ====================================================

        # VNet → VPN Gateway
        azure_vnet >> Edge(
            color="grey"
        ) >> azure_vpn_gateway


        # VNet → ExpressRoute
        azure_vnet >> Edge(
            color="grey"
        ) >> azure_expressroute


        # ExpressRoute → Analytics
        azure_expressroute >> Edge(
            color="darkorange"
        ) >> azure_analytics


        # Analytics → Machine Learning
        azure_analytics >> Edge(
            color="darkblue",
            label="Data / Features"
        ) >> azure_ml


        # Analytics → Cognitive Services
        azure_analytics >> Edge(
            color="darkblue",
            label="AI / Image Data"
        ) >> azure_vision


        # Analytics → Heat Maps
        azure_analytics >> Edge(
            color="darkblue",
            label="Telemetry"
        ) >> azure_heatmaps


        # Recovery Vault → Blob Storage
        azure_dr_vault >> Edge(
            color="darkred",
            label="Backup / Replication"
        ) >> azure_dr_storage


    # ========================================================
    #
    #              CONEXIÓN MULTI-CLOUD
    #
    # ========================================================

    # OCI → Secure Integration
    oci_connectivity >> Edge(
        color="darkgreen",
        style="bold",
        label="Secure Connectivity"
    ) >> secure_integration


    # Secure Integration → Azure VPN Gateway
    secure_integration >> Edge(
        color="darkgreen",
        style="bold",
        label="IPSec VPN"
    ) >> azure_vpn_gateway


    # Secure Integration → ExpressRoute
    secure_integration >> Edge(
        color="darkgreen",
        style="bold",
        label="Private Interconnect"
    ) >> azure_expressroute


    # ========================================================
    #
    #              FLUJO DE DATOS OCI → AZURE
    #
    # ========================================================

    oci_lakehouse >> Edge(
        color="darkorange",
        style="bold",
        label="Analytics Data"
    ) >> secure_integration


    # ========================================================
    #
    #              DISASTER RECOVERY OCI → AZURE
    #
    # ========================================================

    oci_storage >> Edge(
        color="darkred",
        style="dashed",
        label="Backup / Replication"
    ) >> secure_integration


    secure_integration >> Edge(
        color="darkred",
        style="dashed",
        label="DR Data"
    ) >> azure_dr_vault