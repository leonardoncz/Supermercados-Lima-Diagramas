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


# ============================================================
# OCI - COMPUTE
# ============================================================

from diagrams.oci.compute import VM


# ============================================================
# OCI - DATABASE
# ============================================================

from diagrams.oci.database import (
    Autonomous
)


# ============================================================
# OCI - NETWORKING
# ============================================================

from diagrams.oci.network import (
    Vcn,
    LoadBalancer,
    Drg,
    InternetGateway,
    ServiceGateway,
    Firewall,
    SecurityLists
)


# ============================================================
# OCI - STORAGE
# ============================================================

from diagrams.oci.storage import (
    ObjectStorage,
    BlockStorage,
    BackupRestore
)


# ============================================================
# OCI - SECURITY
# ============================================================

from diagrams.oci.security import (
    IDAccess
)


# ============================================================
# COMPONENTE GENÉRICO
# ============================================================

from diagrams.onprem.compute import Server


# ============================================================
# AZURE - AI / MACHINE LEARNING
# ============================================================

from diagrams.azure.ml import (
    MachineLearningServiceWorkspaces,
    CognitiveServices
)


# ============================================================
# AZURE - ANALYTICS
# ============================================================

from diagrams.azure.analytics import (
    AzureSynapseAnalytics,
    AzureDataExplorerClusters
)


# ============================================================
# AZURE - DISASTER RECOVERY
# ============================================================

from diagrams.azure.migration import (
    RecoveryServicesVaults
)

from diagrams.azure.storage import (
    BlobStorage
)


# ============================================================
# AZURE - NETWORKING
# ============================================================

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
    filename="enterprise_multicloud_oci_azure",
    graph_attr={
        "fontsize": "22",
        "fontname": "Arial",
        "pad": "0.5",
        "nodesep": "0.7",
        "ranksep": "1.3",
        "splines": "ortho",
        "compound": "true",
        "newrank": "true",
    },
):


    # ========================================================
    #
    #                     USUARIOS
    #
    # ========================================================

    users = Server(
        "Enterprise Users"
    )


    # ========================================================
    #
    #                    OCI REGION
    #
    # ========================================================

    with Cluster(
        "OCI Region\nEnterprise Core"
    ):


        # ====================================================
        #
        #                      OCI VCN
        #
        # ====================================================

        with Cluster(
            "OCI VCN\nVirtual Cloud Network"
        ):


            # =================================================
            #
            #                PUBLIC EDGE SUBNET
            #
            # =================================================

            with Cluster(
                "Public / Edge Subnet"
            ):

                oci_api = Server(
                    "API Gateway"
                )

                oci_lb = LoadBalancer(
                    "OCI Load Balancer"
                )


            # =================================================
            #
            #             PRIVATE APPLICATION SUBNET
            #
            # =================================================

            with Cluster(
                "Private Application Subnet"
            ):

                oci_app = VM(
                    "Application\nVMs"
                )

                oci_erp = VM(
                    "ERP"
                )

                oci_legacy = VM(
                    "Legacy\nSystems"
                )


            # =================================================
            #
            #               PRIVATE DATABASE SUBNET
            #
            # =================================================

            with Cluster(
                "Private Database Subnet"
            ):

                oci_db = Autonomous(
                    "Autonomous\nDatabase"
                )


            # =================================================
            #
            #                  PRIVATE DATA SUBNET
            #
            # =================================================

            with Cluster(
                "Private Data Subnet"
            ):

                oci_lakehouse = ObjectStorage(
                    "Data Lakehouse\nObject Storage"
                )

                oci_block = BlockStorage(
                    "Block Storage"
                )


            # =================================================
            #
            #               OCI NETWORK SERVICES
            #
            # =================================================

            oci_firewall = Firewall(
                "OCI Firewall"
            )

            oci_security = SecurityLists(
                "Security Lists"
            )

            oci_service_gateway = ServiceGateway(
                "Service Gateway"
            )


        # ====================================================
        #
        #            OCI MULTI-CLOUD CONNECTIVITY
        #
        # ====================================================

        oci_drg = Drg(
            "Dynamic Routing\nGateway"
        )


        # ====================================================
        #
        #              OCI TRANSVERSAL SERVICES
        #
        # ====================================================

        oci_iam = IDAccess(
            "OCI IAM"
        )

        oci_backup = BackupRestore(
            "OCI Backup"
        )


    # ========================================================
    #
    #              SECURE MULTI-CLOUD CONNECTIVITY
    #
    # ========================================================

    with Cluster(
        "Secure Multi-Cloud Connectivity"
    ):

        secure_link = Server(
            "Private Multi-Cloud\nConnectivity\n"
            "VPN / Interconnect"
        )


    # ========================================================
    #
    #                    AZURE REGION
    #
    # ========================================================

    with Cluster(
        "Azure Region\nAI, Analytics & DR"
    ):


        # ====================================================
        #
        #                     AZURE VNET
        #
        # ====================================================

        with Cluster(
            "Azure VNet\nVirtual Network"
        ):


            # =================================================
            #
            #       PRIVATE DATA & ANALYTICS SUBNET
            #
            # =================================================

            with Cluster(
                "Private Data & Analytics Subnet"
            ):

                azure_synapse = AzureSynapseAnalytics(
                    "Azure Synapse\nAnalytics"
                )

                azure_ml = MachineLearningServiceWorkspaces(
                    "Azure Machine Learning"
                )

                azure_vision = CognitiveServices(
                    "Cognitive Services\nVision / AI"
                )

                azure_heatmaps = AzureDataExplorerClusters(
                    "Azure Data Explorer\nTelemetry / Heat Maps"
                )


            # =================================================
            #
            #             PRIVATE DR SUBNET
            #
            # =================================================

            with Cluster(
                "Private Disaster Recovery Subnet"
            ):

                azure_dr_vault = RecoveryServicesVaults(
                    "Recovery Services\nVault"
                )

                azure_dr_storage = BlobStorage(
                    "Azure Blob Storage\nDR / Backup"
                )


        # ====================================================
        #
        #              AZURE CONNECTIVITY
        #
        # ====================================================

        azure_vpn_gateway = VirtualNetworkGateways(
            "VPN Gateway"
        )

        azure_expressroute = ExpressrouteCircuits(
            "ExpressRoute"
        )


    # ========================================================
    #
    #                     USUARIOS → OCI
    #
    # ========================================================

    users >> Edge(
        color="darkblue",
        label="HTTPS"
    ) >> oci_api


    # ========================================================
    #
    #                OCI EDGE → APPLICATION
    #
    # ========================================================

    oci_api >> Edge(
        color="darkblue"
    ) >> oci_lb


    oci_lb >> Edge(
        color="darkblue",
        label="Application Traffic"
    ) >> oci_app


    # ========================================================
    #
    #               APPLICATION → ERP / LEGACY
    #
    # ========================================================

    oci_app >> Edge(
        color="darkblue"
    ) >> oci_erp


    oci_app >> Edge(
        color="darkblue"
    ) >> oci_legacy


    # ========================================================
    #
    #                APPLICATION → DATABASE
    #
    # ========================================================

    oci_erp >> Edge(
        color="darkblue",
        label="Transactional Data"
    ) >> oci_db


    # ========================================================
    #
    #                LEGACY → STORAGE
    #
    # ========================================================

    oci_legacy >> Edge(
        color="darkblue"
    ) >> oci_block


    # ========================================================
    #
    #             DATABASE → DATA LAKEHOUSE
    #
    # ========================================================

    oci_db >> Edge(
        color="darkorange",
        label="ETL / Data Sync"
    ) >> oci_lakehouse


    oci_erp >> Edge(
        color="darkorange",
        label="Business Data"
    ) >> oci_lakehouse


    oci_legacy >> Edge(
        color="darkorange"
    ) >> oci_lakehouse


    # ========================================================
    #
    #                   OCI NETWORK FLOW
    #
    # ========================================================

    oci_firewall >> Edge(
        color="grey",
        style="dotted",
        label="Traffic Inspection"
    ) >> oci_lb


    oci_security >> Edge(
        color="grey",
        style="dotted",
        label="Network Security"
    ) >> [
        oci_app,
        oci_erp,
        oci_legacy,
        oci_db
    ]


    oci_service_gateway >> Edge(
        color="grey",
        style="dotted",
        label="Private OCI Services"
    ) >> oci_lakehouse


    # ========================================================
    #
    #                      OCI IAM
    #
    # ========================================================

    oci_iam >> Edge(
        color="purple",
        style="dotted",
        label="Identity & Access"
    ) >> [
        oci_api,
        oci_app,
        oci_db,
        oci_lakehouse
    ]


    # ========================================================
    #
    #                  OCI BACKUP
    #
    # ========================================================

    oci_db >> Edge(
        color="darkred",
        style="dashed",
        label="Database Backup"
    ) >> oci_backup


    oci_block >> Edge(
        color="darkred",
        style="dashed",
        label="Storage Backup"
    ) >> oci_backup


    # ========================================================
    #
    #               OCI → DRG
    #
    # ========================================================

    oci_lakehouse >> Edge(
        color="darkorange",
        label="Analytics Data"
    ) >> oci_drg


    oci_backup >> Edge(
        color="darkred",
        label="DR / Backup Data"
    ) >> oci_drg


    # ========================================================
    #
    #              OCI → MULTI-CLOUD LINK
    #
    # ========================================================

    oci_drg >> Edge(
        color="darkgreen",
        style="bold",
        label="Private Connectivity"
    ) >> secure_link


    # ========================================================
    #
    #             MULTI-CLOUD → AZURE
    #
    # ========================================================

    secure_link >> Edge(
        color="darkgreen",
        style="bold"
    ) >> azure_vpn_gateway


    secure_link >> Edge(
        color="darkgreen",
        style="bold"
    ) >> azure_expressroute


    # ========================================================
    #
    #                AZURE DATA PIPELINE
    #
    # ========================================================

    azure_vpn_gateway >> Edge(
        color="grey"
    ) >> azure_synapse


    azure_expressroute >> Edge(
        color="grey"
    ) >> azure_synapse


    # ========================================================
    #
    #              SYNAPSE → AI / ANALYTICS
    #
    # ========================================================

    azure_synapse >> Edge(
        color="darkblue",
        label="ML Features"
    ) >> azure_ml


    azure_synapse >> Edge(
        color="darkblue",
        label="AI / Image Data"
    ) >> azure_vision


    azure_synapse >> Edge(
        color="darkblue",
        label="Telemetry"
    ) >> azure_heatmaps


    # ========================================================
    #
    #             OCI DATA → AZURE ANALYTICS
    #
    # ========================================================

    oci_lakehouse >> Edge(
        color="darkorange",
        style="bold",
        label="Cross-Cloud Analytics"
    ) >> secure_link


    secure_link >> Edge(
        color="darkorange",
        style="bold"
    ) >> azure_synapse


    # ========================================================
    #
    #              OCI BACKUP → AZURE DR
    #
    # ========================================================

    oci_backup >> Edge(
        color="darkred",
        style="dashed",
        label="Cross-Cloud Backup"
    ) >> secure_link


    secure_link >> Edge(
        color="darkred",
        style="dashed"
    ) >> azure_dr_vault


    # ========================================================
    #
    #              AZURE DR → BLOB STORAGE
    #
    # ========================================================

    azure_dr_vault >> Edge(
        color="darkred",
        label="Backup / Replica"
    ) >> azure_dr_storage