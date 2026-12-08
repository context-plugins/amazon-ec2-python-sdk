from .address_transfer_api import AddressTransferApi, AsyncAddressTransferApi
from .allowed_images_setting import AllowedImagesSetting, AsyncAllowedImagesSetting
from .amis import Amis, AsyncAmis
from .application_status_check import ApplicationStatusCheck, AsyncApplicationStatusCheck
from .aws_network_performance_metric_subscription import (
    AsyncAwsNetworkPerformanceMetricSubscription,
    AwsNetworkPerformanceMetricSubscription,
)
from .capacity_manager_data_export import AsyncCapacityManagerDataExport, CapacityManagerDataExport
from .capacity_reservation_api import AsyncCapacityReservationApi, CapacityReservationApi
from .capacity_reservation_fleet_api import AsyncCapacityReservationFleetApi, CapacityReservationFleetApi
from .carrier_gateway_api import AsyncCarrierGatewayApi, CarrierGatewayApi
from .client_vpn_endpoint_api import AsyncClientVpnEndpointApi, ClientVpnEndpointApi
from .client_vpn_endpoint_authorization_policy import (
    AsyncClientVpnEndpointAuthorizationPolicy,
    ClientVpnEndpointAuthorizationPolicy,
)
from .client_vpn_route_api import AsyncClientVpnRouteApi, ClientVpnRouteApi
from .client_vpn_target_network import AsyncClientVpnTargetNetwork, ClientVpnTargetNetwork
from .coip_pool_api import AsyncCoipPoolApi, CoipPoolApi
from .customer_gateway_api import AsyncCustomerGatewayApi, CustomerGatewayApi
from .declarative_policies_report_api import AsyncDeclarativePoliciesReportApi, DeclarativePoliciesReportApi
from .dhcp_option import AsyncDhcpOption, DhcpOption
from .ebs_default_kms_key_id import AsyncEbsDefaultKmsKeyId, EbsDefaultKmsKeyId
from .ebs_encryption import AsyncEbsEncryption, EbsEncryption
from .egress_only_internet_gateway_api import AsyncEgressOnlyInternetGatewayApi, EgressOnlyInternetGatewayApi
from .elastic_ips import AsyncElasticIps, ElasticIps
from .fast_snapshot_restore import AsyncFastSnapshotRestore, FastSnapshotRestore
from .fleet import AsyncFleet, Fleet
from .flow_log_api import AsyncFlowLogApi, FlowLogApi
from .fpga_image_api import AsyncFpgaImageApi, FpgaImageApi
from .fpga_image_attribute_api import AsyncFpgaImageAttributeApi, FpgaImageAttributeApi
from .image_api import AsyncImageApi, ImageApi
from .image_attribute_api import AsyncImageAttributeApi, ImageAttributeApi
from .image_usage_report_api import AsyncImageUsageReportApi, ImageUsageReportApi
from .instance_attribute_api import AsyncInstanceAttributeApi, InstanceAttributeApi
from .instance_connect_endpoint import AsyncInstanceConnectEndpoint, InstanceConnectEndpoint
from .instance_event_notification_attribute import (
    AsyncInstanceEventNotificationAttribute,
    InstanceEventNotificationAttribute,
)
from .instance_event_window_api import AsyncInstanceEventWindowApi, InstanceEventWindowApi
from .instances import AsyncInstances, Instances
from .internet_gateway_api import AsyncInternetGatewayApi, InternetGatewayApi
from .ipam_api import AsyncIpamApi, IpamApi
from .ipam_byoasn import AsyncIpamByoasn, IpamByoasn
from .ipam_external_resource_verification_token_api import (
    AsyncIpamExternalResourceVerificationTokenApi,
    IpamExternalResourceVerificationTokenApi,
)
from .ipam_internet_registry_association_api import (
    AsyncIpamInternetRegistryAssociationApi,
    IpamInternetRegistryAssociationApi,
)
from .ipam_policy_api import AsyncIpamPolicyApi, IpamPolicyApi
from .ipam_pool_allocation_api import AsyncIpamPoolAllocationApi, IpamPoolAllocationApi
from .ipam_pool_api import AsyncIpamPoolApi, IpamPoolApi
from .ipam_prefix_list_resolver_api import AsyncIpamPrefixListResolverApi, IpamPrefixListResolverApi
from .ipam_prefix_list_resolver_target_api import AsyncIpamPrefixListResolverTargetApi, IpamPrefixListResolverTargetApi
from .ipam_resource_discovery_api import AsyncIpamResourceDiscoveryApi, IpamResourceDiscoveryApi
from .ipam_routing_policy_registration_api import (
    AsyncIpamRoutingPolicyRegistrationApi,
    IpamRoutingPolicyRegistrationApi,
)
from .ipam_scope_api import AsyncIpamScopeApi, IpamScopeApi
from .keypairs import AsyncKeypairs, Keypairs
from .launch_template_version_api import AsyncLaunchTemplateVersionApi, LaunchTemplateVersionApi
from .launch_templates import AsyncLaunchTemplates, LaunchTemplates
from .local_gateway_route_api import AsyncLocalGatewayRouteApi, LocalGatewayRouteApi
from .local_gateway_route_table_api import AsyncLocalGatewayRouteTableApi, LocalGatewayRouteTableApi
from .local_gateway_route_table_virtual_interface_group_association_api import (
    AsyncLocalGatewayRouteTableVirtualInterfaceGroupAssociationApi,
    LocalGatewayRouteTableVirtualInterfaceGroupAssociationApi,
)
from .local_gateway_route_table_vpc_association_api import (
    AsyncLocalGatewayRouteTableVpcAssociationApi,
    LocalGatewayRouteTableVpcAssociationApi,
)
from .local_gateway_virtual_interface_api import AsyncLocalGatewayVirtualInterfaceApi, LocalGatewayVirtualInterfaceApi
from .local_gateway_virtual_interface_group_api import (
    AsyncLocalGatewayVirtualInterfaceGroupApi,
    LocalGatewayVirtualInterfaceGroupApi,
)
from .managed_prefix_list_api import AsyncManagedPrefixListApi, ManagedPrefixListApi
from .nat_gateway_api import AsyncNatGatewayApi, NatGatewayApi
from .network_acl_api import AsyncNetworkAclApi, NetworkAclApi
from .network_insights_access_scope_api import AsyncNetworkInsightsAccessScopeApi, NetworkInsightsAccessScopeApi
from .network_insights_path_api import AsyncNetworkInsightsPathApi, NetworkInsightsPathApi
from .network_interface_api import AsyncNetworkInterfaceApi, NetworkInterfaceApi
from .network_interface_attribute import AsyncNetworkInterfaceAttribute, NetworkInterfaceAttribute
from .network_interface_permission_api import AsyncNetworkInterfacePermissionApi, NetworkInterfacePermissionApi
from .operations import AsyncOperations, Operations
from .placement_group_api import AsyncPlacementGroupApi, PlacementGroupApi
from .public_ipv4_pool_api import AsyncPublicIpv4PoolApi, PublicIpv4PoolApi
from .regions import AsyncRegions, Regions
from .reserved_instances_listing_api import AsyncReservedInstancesListingApi, ReservedInstancesListingApi
from .route_server_api import AsyncRouteServerApi, RouteServerApi
from .route_server_endpoint_api import AsyncRouteServerEndpointApi, RouteServerEndpointApi
from .route_server_peer_api import AsyncRouteServerPeerApi, RouteServerPeerApi
from .route_server_propagation_api import AsyncRouteServerPropagationApi, RouteServerPropagationApi
from .route_table_api import AsyncRouteTableApi, RouteTableApi
from .secondary_network_api import AsyncSecondaryNetworkApi, SecondaryNetworkApi
from .secondary_subnet_api import AsyncSecondarySubnetApi, SecondarySubnetApi
from .security_groups import AsyncSecurityGroups, SecurityGroups
from .snapshot_api import AsyncSnapshotApi, SnapshotApi
from .snapshot_attribute import AsyncSnapshotAttribute, SnapshotAttribute
from .spot_datafeed_subscription_api import AsyncSpotDatafeedSubscriptionApi, SpotDatafeedSubscriptionApi
from .spot_fleet_request import AsyncSpotFleetRequest, SpotFleetRequest
from .spot_instances import AsyncSpotInstances, SpotInstances
from .subnet_api import AsyncSubnetApi, SubnetApi
from .subnet_cidr_reservation_api import AsyncSubnetCidrReservationApi, SubnetCidrReservationApi
from .tag_api import AsyncTagApi, TagApi
from .traffic_mirror_filter_api import AsyncTrafficMirrorFilterApi, TrafficMirrorFilterApi
from .traffic_mirror_filter_rule_api import AsyncTrafficMirrorFilterRuleApi, TrafficMirrorFilterRuleApi
from .traffic_mirror_session_api import AsyncTrafficMirrorSessionApi, TrafficMirrorSessionApi
from .traffic_mirror_target_api import AsyncTrafficMirrorTargetApi, TrafficMirrorTargetApi
from .transit_gateway_api import AsyncTransitGatewayApi, TransitGatewayApi
from .transit_gateway_client_vpn_attachment_api import (
    AsyncTransitGatewayClientVpnAttachmentApi,
    TransitGatewayClientVpnAttachmentApi,
)
from .transit_gateway_connect_api import AsyncTransitGatewayConnectApi, TransitGatewayConnectApi
from .transit_gateway_connect_peer_api import AsyncTransitGatewayConnectPeerApi, TransitGatewayConnectPeerApi
from .transit_gateway_metering_policy_api import AsyncTransitGatewayMeteringPolicyApi, TransitGatewayMeteringPolicyApi
from .transit_gateway_metering_policy_entry_api import (
    AsyncTransitGatewayMeteringPolicyEntryApi,
    TransitGatewayMeteringPolicyEntryApi,
)
from .transit_gateway_multicast_domain_api import (
    AsyncTransitGatewayMulticastDomainApi,
    TransitGatewayMulticastDomainApi,
)
from .transit_gateway_multicast_domain_association_api import (
    AsyncTransitGatewayMulticastDomainAssociationApi,
    TransitGatewayMulticastDomainAssociationApi,
)
from .transit_gateway_peering_attachment_api import (
    AsyncTransitGatewayPeeringAttachmentApi,
    TransitGatewayPeeringAttachmentApi,
)
from .transit_gateway_policy_table_api import AsyncTransitGatewayPolicyTableApi, TransitGatewayPolicyTableApi
from .transit_gateway_policy_table_entry_api import (
    AsyncTransitGatewayPolicyTableEntryApi,
    TransitGatewayPolicyTableEntryApi,
)
from .transit_gateway_prefix_list_reference_api import (
    AsyncTransitGatewayPrefixListReferenceApi,
    TransitGatewayPrefixListReferenceApi,
)
from .transit_gateway_route_api import AsyncTransitGatewayRouteApi, TransitGatewayRouteApi
from .transit_gateway_route_table_announcement_api import (
    AsyncTransitGatewayRouteTableAnnouncementApi,
    TransitGatewayRouteTableAnnouncementApi,
)
from .transit_gateway_route_table_api import AsyncTransitGatewayRouteTableApi, TransitGatewayRouteTableApi
from .transit_gateway_route_table_propagation_api import (
    AsyncTransitGatewayRouteTablePropagationApi,
    TransitGatewayRouteTablePropagationApi,
)
from .transit_gateway_vpc_attachment_api import AsyncTransitGatewayVpcAttachmentApi, TransitGatewayVpcAttachmentApi
from .verified_access_endpoint_api import AsyncVerifiedAccessEndpointApi, VerifiedAccessEndpointApi
from .verified_access_group_api import AsyncVerifiedAccessGroupApi, VerifiedAccessGroupApi
from .verified_access_instance_api import AsyncVerifiedAccessInstanceApi, VerifiedAccessInstanceApi
from .verified_access_trust_provider_api import AsyncVerifiedAccessTrustProviderApi, VerifiedAccessTrustProviderApi
from .volume_api import AsyncVolumeApi, VolumeApi
from .vpc_api import AsyncVpcApi, VpcApi
from .vpc_block_public_access_exclusion_api import (
    AsyncVpcBlockPublicAccessExclusionApi,
    VpcBlockPublicAccessExclusionApi,
)
from .vpc_classic_link_api import AsyncVpcClassicLinkApi, VpcClassicLinkApi
from .vpc_classic_link_dns_support import AsyncVpcClassicLinkDnsSupport, VpcClassicLinkDnsSupport
from .vpc_encryption_control_api import AsyncVpcEncryptionControlApi, VpcEncryptionControlApi
from .vpc_endpoint_api import AsyncVpcEndpointApi, VpcEndpointApi
from .vpc_endpoint_connection_api import AsyncVpcEndpointConnectionApi, VpcEndpointConnectionApi
from .vpc_endpoint_connection_notification import (
    AsyncVpcEndpointConnectionNotification,
    VpcEndpointConnectionNotification,
)
from .vpc_endpoint_service_configuration import AsyncVpcEndpointServiceConfiguration, VpcEndpointServiceConfiguration
from .vpc_peering_connection_api import AsyncVpcPeeringConnectionApi, VpcPeeringConnectionApi
from .vpn_concentrator_api import AsyncVpnConcentratorApi, VpnConcentratorApi
from .vpn_connection_api import AsyncVpnConnectionApi, VpnConnectionApi
from .vpn_gateway_api import AsyncVpnGatewayApi, VpnGatewayApi

__all__ = [
    "AddressTransferApi",
    "AllowedImagesSetting",
    "Amis",
    "ApplicationStatusCheck",
    "AsyncAddressTransferApi",
    "AsyncAllowedImagesSetting",
    "AsyncAmis",
    "AsyncApplicationStatusCheck",
    "AsyncAwsNetworkPerformanceMetricSubscription",
    "AsyncCapacityManagerDataExport",
    "AsyncCapacityReservationApi",
    "AsyncCapacityReservationFleetApi",
    "AsyncCarrierGatewayApi",
    "AsyncClientVpnEndpointApi",
    "AsyncClientVpnEndpointAuthorizationPolicy",
    "AsyncClientVpnRouteApi",
    "AsyncClientVpnTargetNetwork",
    "AsyncCoipPoolApi",
    "AsyncCustomerGatewayApi",
    "AsyncDeclarativePoliciesReportApi",
    "AsyncDhcpOption",
    "AsyncEbsDefaultKmsKeyId",
    "AsyncEbsEncryption",
    "AsyncEgressOnlyInternetGatewayApi",
    "AsyncElasticIps",
    "AsyncFastSnapshotRestore",
    "AsyncFleet",
    "AsyncFlowLogApi",
    "AsyncFpgaImageApi",
    "AsyncFpgaImageAttributeApi",
    "AsyncImageApi",
    "AsyncImageAttributeApi",
    "AsyncImageUsageReportApi",
    "AsyncInstanceAttributeApi",
    "AsyncInstanceConnectEndpoint",
    "AsyncInstanceEventNotificationAttribute",
    "AsyncInstanceEventWindowApi",
    "AsyncInstances",
    "AsyncInternetGatewayApi",
    "AsyncIpamApi",
    "AsyncIpamByoasn",
    "AsyncIpamExternalResourceVerificationTokenApi",
    "AsyncIpamInternetRegistryAssociationApi",
    "AsyncIpamPolicyApi",
    "AsyncIpamPoolAllocationApi",
    "AsyncIpamPoolApi",
    "AsyncIpamPrefixListResolverApi",
    "AsyncIpamPrefixListResolverTargetApi",
    "AsyncIpamResourceDiscoveryApi",
    "AsyncIpamRoutingPolicyRegistrationApi",
    "AsyncIpamScopeApi",
    "AsyncKeypairs",
    "AsyncLaunchTemplateVersionApi",
    "AsyncLaunchTemplates",
    "AsyncLocalGatewayRouteApi",
    "AsyncLocalGatewayRouteTableApi",
    "AsyncLocalGatewayRouteTableVirtualInterfaceGroupAssociationApi",
    "AsyncLocalGatewayRouteTableVpcAssociationApi",
    "AsyncLocalGatewayVirtualInterfaceApi",
    "AsyncLocalGatewayVirtualInterfaceGroupApi",
    "AsyncManagedPrefixListApi",
    "AsyncNatGatewayApi",
    "AsyncNetworkAclApi",
    "AsyncNetworkInsightsAccessScopeApi",
    "AsyncNetworkInsightsPathApi",
    "AsyncNetworkInterfaceApi",
    "AsyncNetworkInterfaceAttribute",
    "AsyncNetworkInterfacePermissionApi",
    "AsyncOperations",
    "AsyncPlacementGroupApi",
    "AsyncPublicIpv4PoolApi",
    "AsyncRegions",
    "AsyncReservedInstancesListingApi",
    "AsyncRouteServerApi",
    "AsyncRouteServerEndpointApi",
    "AsyncRouteServerPeerApi",
    "AsyncRouteServerPropagationApi",
    "AsyncRouteTableApi",
    "AsyncSecondaryNetworkApi",
    "AsyncSecondarySubnetApi",
    "AsyncSecurityGroups",
    "AsyncSnapshotApi",
    "AsyncSnapshotAttribute",
    "AsyncSpotDatafeedSubscriptionApi",
    "AsyncSpotFleetRequest",
    "AsyncSpotInstances",
    "AsyncSubnetApi",
    "AsyncSubnetCidrReservationApi",
    "AsyncTagApi",
    "AsyncTrafficMirrorFilterApi",
    "AsyncTrafficMirrorFilterRuleApi",
    "AsyncTrafficMirrorSessionApi",
    "AsyncTrafficMirrorTargetApi",
    "AsyncTransitGatewayApi",
    "AsyncTransitGatewayClientVpnAttachmentApi",
    "AsyncTransitGatewayConnectApi",
    "AsyncTransitGatewayConnectPeerApi",
    "AsyncTransitGatewayMeteringPolicyApi",
    "AsyncTransitGatewayMeteringPolicyEntryApi",
    "AsyncTransitGatewayMulticastDomainApi",
    "AsyncTransitGatewayMulticastDomainAssociationApi",
    "AsyncTransitGatewayPeeringAttachmentApi",
    "AsyncTransitGatewayPolicyTableApi",
    "AsyncTransitGatewayPolicyTableEntryApi",
    "AsyncTransitGatewayPrefixListReferenceApi",
    "AsyncTransitGatewayRouteApi",
    "AsyncTransitGatewayRouteTableAnnouncementApi",
    "AsyncTransitGatewayRouteTableApi",
    "AsyncTransitGatewayRouteTablePropagationApi",
    "AsyncTransitGatewayVpcAttachmentApi",
    "AsyncVerifiedAccessEndpointApi",
    "AsyncVerifiedAccessGroupApi",
    "AsyncVerifiedAccessInstanceApi",
    "AsyncVerifiedAccessTrustProviderApi",
    "AsyncVolumeApi",
    "AsyncVpcApi",
    "AsyncVpcBlockPublicAccessExclusionApi",
    "AsyncVpcClassicLinkApi",
    "AsyncVpcClassicLinkDnsSupport",
    "AsyncVpcEncryptionControlApi",
    "AsyncVpcEndpointApi",
    "AsyncVpcEndpointConnectionApi",
    "AsyncVpcEndpointConnectionNotification",
    "AsyncVpcEndpointServiceConfiguration",
    "AsyncVpcPeeringConnectionApi",
    "AsyncVpnConcentratorApi",
    "AsyncVpnConnectionApi",
    "AsyncVpnGatewayApi",
    "AwsNetworkPerformanceMetricSubscription",
    "CapacityManagerDataExport",
    "CapacityReservationApi",
    "CapacityReservationFleetApi",
    "CarrierGatewayApi",
    "ClientVpnEndpointApi",
    "ClientVpnEndpointAuthorizationPolicy",
    "ClientVpnRouteApi",
    "ClientVpnTargetNetwork",
    "CoipPoolApi",
    "CustomerGatewayApi",
    "DeclarativePoliciesReportApi",
    "DhcpOption",
    "EbsDefaultKmsKeyId",
    "EbsEncryption",
    "EgressOnlyInternetGatewayApi",
    "ElasticIps",
    "FastSnapshotRestore",
    "Fleet",
    "FlowLogApi",
    "FpgaImageApi",
    "FpgaImageAttributeApi",
    "ImageApi",
    "ImageAttributeApi",
    "ImageUsageReportApi",
    "InstanceAttributeApi",
    "InstanceConnectEndpoint",
    "InstanceEventNotificationAttribute",
    "InstanceEventWindowApi",
    "Instances",
    "InternetGatewayApi",
    "IpamApi",
    "IpamByoasn",
    "IpamExternalResourceVerificationTokenApi",
    "IpamInternetRegistryAssociationApi",
    "IpamPolicyApi",
    "IpamPoolAllocationApi",
    "IpamPoolApi",
    "IpamPrefixListResolverApi",
    "IpamPrefixListResolverTargetApi",
    "IpamResourceDiscoveryApi",
    "IpamRoutingPolicyRegistrationApi",
    "IpamScopeApi",
    "Keypairs",
    "LaunchTemplateVersionApi",
    "LaunchTemplates",
    "LocalGatewayRouteApi",
    "LocalGatewayRouteTableApi",
    "LocalGatewayRouteTableVirtualInterfaceGroupAssociationApi",
    "LocalGatewayRouteTableVpcAssociationApi",
    "LocalGatewayVirtualInterfaceApi",
    "LocalGatewayVirtualInterfaceGroupApi",
    "ManagedPrefixListApi",
    "NatGatewayApi",
    "NetworkAclApi",
    "NetworkInsightsAccessScopeApi",
    "NetworkInsightsPathApi",
    "NetworkInterfaceApi",
    "NetworkInterfaceAttribute",
    "NetworkInterfacePermissionApi",
    "Operations",
    "PlacementGroupApi",
    "PublicIpv4PoolApi",
    "Regions",
    "ReservedInstancesListingApi",
    "RouteServerApi",
    "RouteServerEndpointApi",
    "RouteServerPeerApi",
    "RouteServerPropagationApi",
    "RouteTableApi",
    "SecondaryNetworkApi",
    "SecondarySubnetApi",
    "SecurityGroups",
    "SnapshotApi",
    "SnapshotAttribute",
    "SpotDatafeedSubscriptionApi",
    "SpotFleetRequest",
    "SpotInstances",
    "SubnetApi",
    "SubnetCidrReservationApi",
    "TagApi",
    "TrafficMirrorFilterApi",
    "TrafficMirrorFilterRuleApi",
    "TrafficMirrorSessionApi",
    "TrafficMirrorTargetApi",
    "TransitGatewayApi",
    "TransitGatewayClientVpnAttachmentApi",
    "TransitGatewayConnectApi",
    "TransitGatewayConnectPeerApi",
    "TransitGatewayMeteringPolicyApi",
    "TransitGatewayMeteringPolicyEntryApi",
    "TransitGatewayMulticastDomainApi",
    "TransitGatewayMulticastDomainAssociationApi",
    "TransitGatewayPeeringAttachmentApi",
    "TransitGatewayPolicyTableApi",
    "TransitGatewayPolicyTableEntryApi",
    "TransitGatewayPrefixListReferenceApi",
    "TransitGatewayRouteApi",
    "TransitGatewayRouteTableAnnouncementApi",
    "TransitGatewayRouteTableApi",
    "TransitGatewayRouteTablePropagationApi",
    "TransitGatewayVpcAttachmentApi",
    "VerifiedAccessEndpointApi",
    "VerifiedAccessGroupApi",
    "VerifiedAccessInstanceApi",
    "VerifiedAccessTrustProviderApi",
    "VolumeApi",
    "VpcApi",
    "VpcBlockPublicAccessExclusionApi",
    "VpcClassicLinkApi",
    "VpcClassicLinkDnsSupport",
    "VpcEncryptionControlApi",
    "VpcEndpointApi",
    "VpcEndpointConnectionApi",
    "VpcEndpointConnectionNotification",
    "VpcEndpointServiceConfiguration",
    "VpcPeeringConnectionApi",
    "VpnConcentratorApi",
    "VpnConnectionApi",
    "VpnGatewayApi",
]
