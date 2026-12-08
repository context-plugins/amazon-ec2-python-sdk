from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.address_transfer_api import AddressTransferApi
from .apis.allowed_images_setting import AllowedImagesSetting
from .apis.amis import Amis
from .apis.application_status_check import ApplicationStatusCheck
from .apis.aws_network_performance_metric_subscription import AwsNetworkPerformanceMetricSubscription
from .apis.capacity_manager_data_export import CapacityManagerDataExport
from .apis.capacity_reservation_api import CapacityReservationApi
from .apis.capacity_reservation_fleet_api import CapacityReservationFleetApi
from .apis.carrier_gateway_api import CarrierGatewayApi
from .apis.client_vpn_endpoint_api import ClientVpnEndpointApi
from .apis.client_vpn_endpoint_authorization_policy import ClientVpnEndpointAuthorizationPolicy
from .apis.client_vpn_route_api import ClientVpnRouteApi
from .apis.client_vpn_target_network import ClientVpnTargetNetwork
from .apis.coip_pool_api import CoipPoolApi
from .apis.customer_gateway_api import CustomerGatewayApi
from .apis.declarative_policies_report_api import DeclarativePoliciesReportApi
from .apis.dhcp_option import DhcpOption
from .apis.ebs_default_kms_key_id import EbsDefaultKmsKeyId
from .apis.ebs_encryption import EbsEncryption
from .apis.egress_only_internet_gateway_api import EgressOnlyInternetGatewayApi
from .apis.elastic_ips import ElasticIps
from .apis.fast_snapshot_restore import FastSnapshotRestore
from .apis.fleet import Fleet
from .apis.flow_log_api import FlowLogApi
from .apis.fpga_image_api import FpgaImageApi
from .apis.fpga_image_attribute_api import FpgaImageAttributeApi
from .apis.image_api import ImageApi
from .apis.image_attribute_api import ImageAttributeApi
from .apis.image_usage_report_api import ImageUsageReportApi
from .apis.instance_attribute_api import InstanceAttributeApi
from .apis.instance_connect_endpoint import InstanceConnectEndpoint
from .apis.instance_event_notification_attribute import InstanceEventNotificationAttribute
from .apis.instance_event_window_api import InstanceEventWindowApi
from .apis.instances import Instances
from .apis.internet_gateway_api import InternetGatewayApi
from .apis.ipam_api import IpamApi
from .apis.ipam_byoasn import IpamByoasn
from .apis.ipam_external_resource_verification_token_api import IpamExternalResourceVerificationTokenApi
from .apis.ipam_internet_registry_association_api import IpamInternetRegistryAssociationApi
from .apis.ipam_policy_api import IpamPolicyApi
from .apis.ipam_pool_allocation_api import IpamPoolAllocationApi
from .apis.ipam_pool_api import IpamPoolApi
from .apis.ipam_prefix_list_resolver_api import IpamPrefixListResolverApi
from .apis.ipam_prefix_list_resolver_target_api import IpamPrefixListResolverTargetApi
from .apis.ipam_resource_discovery_api import IpamResourceDiscoveryApi
from .apis.ipam_routing_policy_registration_api import IpamRoutingPolicyRegistrationApi
from .apis.ipam_scope_api import IpamScopeApi
from .apis.keypairs import Keypairs
from .apis.launch_template_version_api import LaunchTemplateVersionApi
from .apis.launch_templates import LaunchTemplates
from .apis.local_gateway_route_api import LocalGatewayRouteApi
from .apis.local_gateway_route_table_api import LocalGatewayRouteTableApi
from .apis.local_gateway_route_table_virtual_interface_group_association_api import (
    LocalGatewayRouteTableVirtualInterfaceGroupAssociationApi,
)
from .apis.local_gateway_route_table_vpc_association_api import LocalGatewayRouteTableVpcAssociationApi
from .apis.local_gateway_virtual_interface_api import LocalGatewayVirtualInterfaceApi
from .apis.local_gateway_virtual_interface_group_api import LocalGatewayVirtualInterfaceGroupApi
from .apis.managed_prefix_list_api import ManagedPrefixListApi
from .apis.nat_gateway_api import NatGatewayApi
from .apis.network_acl_api import NetworkAclApi
from .apis.network_insights_access_scope_api import NetworkInsightsAccessScopeApi
from .apis.network_insights_path_api import NetworkInsightsPathApi
from .apis.network_interface_api import NetworkInterfaceApi
from .apis.network_interface_attribute import NetworkInterfaceAttribute
from .apis.network_interface_permission_api import NetworkInterfacePermissionApi
from .apis.operations import Operations
from .apis.placement_group_api import PlacementGroupApi
from .apis.public_ipv4_pool_api import PublicIpv4PoolApi
from .apis.regions import Regions
from .apis.reserved_instances_listing_api import ReservedInstancesListingApi
from .apis.route_server_api import RouteServerApi
from .apis.route_server_endpoint_api import RouteServerEndpointApi
from .apis.route_server_peer_api import RouteServerPeerApi
from .apis.route_server_propagation_api import RouteServerPropagationApi
from .apis.route_table_api import RouteTableApi
from .apis.secondary_network_api import SecondaryNetworkApi
from .apis.secondary_subnet_api import SecondarySubnetApi
from .apis.security_groups import SecurityGroups
from .apis.snapshot_api import SnapshotApi
from .apis.snapshot_attribute import SnapshotAttribute
from .apis.spot_datafeed_subscription_api import SpotDatafeedSubscriptionApi
from .apis.spot_fleet_request import SpotFleetRequest
from .apis.spot_instances import SpotInstances
from .apis.subnet_api import SubnetApi
from .apis.subnet_cidr_reservation_api import SubnetCidrReservationApi
from .apis.tag_api import TagApi
from .apis.traffic_mirror_filter_api import TrafficMirrorFilterApi
from .apis.traffic_mirror_filter_rule_api import TrafficMirrorFilterRuleApi
from .apis.traffic_mirror_session_api import TrafficMirrorSessionApi
from .apis.traffic_mirror_target_api import TrafficMirrorTargetApi
from .apis.transit_gateway_api import TransitGatewayApi
from .apis.transit_gateway_client_vpn_attachment_api import TransitGatewayClientVpnAttachmentApi
from .apis.transit_gateway_connect_api import TransitGatewayConnectApi
from .apis.transit_gateway_connect_peer_api import TransitGatewayConnectPeerApi
from .apis.transit_gateway_metering_policy_api import TransitGatewayMeteringPolicyApi
from .apis.transit_gateway_metering_policy_entry_api import TransitGatewayMeteringPolicyEntryApi
from .apis.transit_gateway_multicast_domain_api import TransitGatewayMulticastDomainApi
from .apis.transit_gateway_multicast_domain_association_api import TransitGatewayMulticastDomainAssociationApi
from .apis.transit_gateway_peering_attachment_api import TransitGatewayPeeringAttachmentApi
from .apis.transit_gateway_policy_table_api import TransitGatewayPolicyTableApi
from .apis.transit_gateway_policy_table_entry_api import TransitGatewayPolicyTableEntryApi
from .apis.transit_gateway_prefix_list_reference_api import TransitGatewayPrefixListReferenceApi
from .apis.transit_gateway_route_api import TransitGatewayRouteApi
from .apis.transit_gateway_route_table_announcement_api import TransitGatewayRouteTableAnnouncementApi
from .apis.transit_gateway_route_table_api import TransitGatewayRouteTableApi
from .apis.transit_gateway_route_table_propagation_api import TransitGatewayRouteTablePropagationApi
from .apis.transit_gateway_vpc_attachment_api import TransitGatewayVpcAttachmentApi
from .apis.verified_access_endpoint_api import VerifiedAccessEndpointApi
from .apis.verified_access_group_api import VerifiedAccessGroupApi
from .apis.verified_access_instance_api import VerifiedAccessInstanceApi
from .apis.verified_access_trust_provider_api import VerifiedAccessTrustProviderApi
from .apis.volume_api import VolumeApi
from .apis.vpc_api import VpcApi
from .apis.vpc_block_public_access_exclusion_api import VpcBlockPublicAccessExclusionApi
from .apis.vpc_classic_link_api import VpcClassicLinkApi
from .apis.vpc_classic_link_dns_support import VpcClassicLinkDnsSupport
from .apis.vpc_encryption_control_api import VpcEncryptionControlApi
from .apis.vpc_endpoint_api import VpcEndpointApi
from .apis.vpc_endpoint_connection_api import VpcEndpointConnectionApi
from .apis.vpc_endpoint_connection_notification import VpcEndpointConnectionNotification
from .apis.vpc_endpoint_service_configuration import VpcEndpointServiceConfiguration
from .apis.vpc_peering_connection_api import VpcPeeringConnectionApi
from .apis.vpn_concentrator_api import VpnConcentratorApi
from .apis.vpn_connection_api import VpnConnectionApi
from .apis.vpn_gateway_api import VpnGatewayApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEc2Client
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonEc2Client(BaseAmazonEc2Client[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonEc2Client/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_EC2_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def address_transfer_api(self) -> AddressTransferApi:
        return AddressTransferApi(self._raw_client, self._server, self._auth)

    @cached_property
    def allowed_images_setting(self) -> AllowedImagesSetting:
        return AllowedImagesSetting(self._raw_client, self._server, self._auth)

    @cached_property
    def amis(self) -> Amis:
        return Amis(self._raw_client, self._server, self._auth)

    @cached_property
    def application_status_check(self) -> ApplicationStatusCheck:
        return ApplicationStatusCheck(self._raw_client, self._server, self._auth)

    @cached_property
    def aws_network_performance_metric_subscription(self) -> AwsNetworkPerformanceMetricSubscription:
        return AwsNetworkPerformanceMetricSubscription(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_manager_data_export(self) -> CapacityManagerDataExport:
        return CapacityManagerDataExport(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_reservation_api(self) -> CapacityReservationApi:
        return CapacityReservationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_reservation_fleet_api(self) -> CapacityReservationFleetApi:
        return CapacityReservationFleetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def carrier_gateway_api(self) -> CarrierGatewayApi:
        return CarrierGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def client_vpn_endpoint_api(self) -> ClientVpnEndpointApi:
        return ClientVpnEndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def client_vpn_endpoint_authorization_policy(self) -> ClientVpnEndpointAuthorizationPolicy:
        return ClientVpnEndpointAuthorizationPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def client_vpn_route_api(self) -> ClientVpnRouteApi:
        return ClientVpnRouteApi(self._raw_client, self._server, self._auth)

    @cached_property
    def client_vpn_target_network(self) -> ClientVpnTargetNetwork:
        return ClientVpnTargetNetwork(self._raw_client, self._server, self._auth)

    @cached_property
    def coip_pool_api(self) -> CoipPoolApi:
        return CoipPoolApi(self._raw_client, self._server, self._auth)

    @cached_property
    def customer_gateway_api(self) -> CustomerGatewayApi:
        return CustomerGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def declarative_policies_report_api(self) -> DeclarativePoliciesReportApi:
        return DeclarativePoliciesReportApi(self._raw_client, self._server, self._auth)

    @cached_property
    def dhcp_option(self) -> DhcpOption:
        return DhcpOption(self._raw_client, self._server, self._auth)

    @cached_property
    def ebs_default_kms_key_id(self) -> EbsDefaultKmsKeyId:
        return EbsDefaultKmsKeyId(self._raw_client, self._server, self._auth)

    @cached_property
    def ebs_encryption(self) -> EbsEncryption:
        return EbsEncryption(self._raw_client, self._server, self._auth)

    @cached_property
    def egress_only_internet_gateway_api(self) -> EgressOnlyInternetGatewayApi:
        return EgressOnlyInternetGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def elastic_ips(self) -> ElasticIps:
        return ElasticIps(self._raw_client, self._server, self._auth)

    @cached_property
    def fast_snapshot_restore(self) -> FastSnapshotRestore:
        return FastSnapshotRestore(self._raw_client, self._server, self._auth)

    @cached_property
    def fleet(self) -> Fleet:
        return Fleet(self._raw_client, self._server, self._auth)

    @cached_property
    def flow_log_api(self) -> FlowLogApi:
        return FlowLogApi(self._raw_client, self._server, self._auth)

    @cached_property
    def fpga_image_api(self) -> FpgaImageApi:
        return FpgaImageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def fpga_image_attribute_api(self) -> FpgaImageAttributeApi:
        return FpgaImageAttributeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def image_api(self) -> ImageApi:
        return ImageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def image_attribute_api(self) -> ImageAttributeApi:
        return ImageAttributeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def image_usage_report_api(self) -> ImageUsageReportApi:
        return ImageUsageReportApi(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_attribute_api(self) -> InstanceAttributeApi:
        return InstanceAttributeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_connect_endpoint(self) -> InstanceConnectEndpoint:
        return InstanceConnectEndpoint(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_event_notification_attribute(self) -> InstanceEventNotificationAttribute:
        return InstanceEventNotificationAttribute(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_event_window_api(self) -> InstanceEventWindowApi:
        return InstanceEventWindowApi(self._raw_client, self._server, self._auth)

    @cached_property
    def instances(self) -> Instances:
        return Instances(self._raw_client, self._server, self._auth)

    @cached_property
    def internet_gateway_api(self) -> InternetGatewayApi:
        return InternetGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_api(self) -> IpamApi:
        return IpamApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_byoasn(self) -> IpamByoasn:
        return IpamByoasn(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_external_resource_verification_token_api(self) -> IpamExternalResourceVerificationTokenApi:
        return IpamExternalResourceVerificationTokenApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_internet_registry_association_api(self) -> IpamInternetRegistryAssociationApi:
        return IpamInternetRegistryAssociationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_policy_api(self) -> IpamPolicyApi:
        return IpamPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_pool_api(self) -> IpamPoolApi:
        return IpamPoolApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_pool_allocation_api(self) -> IpamPoolAllocationApi:
        return IpamPoolAllocationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_prefix_list_resolver_api(self) -> IpamPrefixListResolverApi:
        return IpamPrefixListResolverApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_prefix_list_resolver_target_api(self) -> IpamPrefixListResolverTargetApi:
        return IpamPrefixListResolverTargetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_resource_discovery_api(self) -> IpamResourceDiscoveryApi:
        return IpamResourceDiscoveryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_routing_policy_registration_api(self) -> IpamRoutingPolicyRegistrationApi:
        return IpamRoutingPolicyRegistrationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_scope_api(self) -> IpamScopeApi:
        return IpamScopeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def keypairs(self) -> Keypairs:
        return Keypairs(self._raw_client, self._server, self._auth)

    @cached_property
    def launch_template_version_api(self) -> LaunchTemplateVersionApi:
        return LaunchTemplateVersionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def launch_templates(self) -> LaunchTemplates:
        return LaunchTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def local_gateway_route_api(self) -> LocalGatewayRouteApi:
        return LocalGatewayRouteApi(self._raw_client, self._server, self._auth)

    @cached_property
    def local_gateway_route_table_api(self) -> LocalGatewayRouteTableApi:
        return LocalGatewayRouteTableApi(self._raw_client, self._server, self._auth)

    @cached_property
    def local_gateway_route_table_virtual_interface_group_association_api(
        self
    ) -> LocalGatewayRouteTableVirtualInterfaceGroupAssociationApi:
        return LocalGatewayRouteTableVirtualInterfaceGroupAssociationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def local_gateway_route_table_vpc_association_api(self) -> LocalGatewayRouteTableVpcAssociationApi:
        return LocalGatewayRouteTableVpcAssociationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def local_gateway_virtual_interface_api(self) -> LocalGatewayVirtualInterfaceApi:
        return LocalGatewayVirtualInterfaceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def local_gateway_virtual_interface_group_api(self) -> LocalGatewayVirtualInterfaceGroupApi:
        return LocalGatewayVirtualInterfaceGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def managed_prefix_list_api(self) -> ManagedPrefixListApi:
        return ManagedPrefixListApi(self._raw_client, self._server, self._auth)

    @cached_property
    def nat_gateway_api(self) -> NatGatewayApi:
        return NatGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def network_acl_api(self) -> NetworkAclApi:
        return NetworkAclApi(self._raw_client, self._server, self._auth)

    @cached_property
    def network_insights_access_scope_api(self) -> NetworkInsightsAccessScopeApi:
        return NetworkInsightsAccessScopeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def network_insights_path_api(self) -> NetworkInsightsPathApi:
        return NetworkInsightsPathApi(self._raw_client, self._server, self._auth)

    @cached_property
    def network_interface_api(self) -> NetworkInterfaceApi:
        return NetworkInterfaceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def network_interface_attribute(self) -> NetworkInterfaceAttribute:
        return NetworkInterfaceAttribute(self._raw_client, self._server, self._auth)

    @cached_property
    def network_interface_permission_api(self) -> NetworkInterfacePermissionApi:
        return NetworkInterfacePermissionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def placement_group_api(self) -> PlacementGroupApi:
        return PlacementGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def public_ipv4_pool_api(self) -> PublicIpv4PoolApi:
        return PublicIpv4PoolApi(self._raw_client, self._server, self._auth)

    @cached_property
    def regions(self) -> Regions:
        return Regions(self._raw_client, self._server, self._auth)

    @cached_property
    def reserved_instances_listing_api(self) -> ReservedInstancesListingApi:
        return ReservedInstancesListingApi(self._raw_client, self._server, self._auth)

    @cached_property
    def route_server_api(self) -> RouteServerApi:
        return RouteServerApi(self._raw_client, self._server, self._auth)

    @cached_property
    def route_server_endpoint_api(self) -> RouteServerEndpointApi:
        return RouteServerEndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def route_server_peer_api(self) -> RouteServerPeerApi:
        return RouteServerPeerApi(self._raw_client, self._server, self._auth)

    @cached_property
    def route_server_propagation_api(self) -> RouteServerPropagationApi:
        return RouteServerPropagationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def route_table_api(self) -> RouteTableApi:
        return RouteTableApi(self._raw_client, self._server, self._auth)

    @cached_property
    def secondary_network_api(self) -> SecondaryNetworkApi:
        return SecondaryNetworkApi(self._raw_client, self._server, self._auth)

    @cached_property
    def secondary_subnet_api(self) -> SecondarySubnetApi:
        return SecondarySubnetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def security_groups(self) -> SecurityGroups:
        return SecurityGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def snapshot_api(self) -> SnapshotApi:
        return SnapshotApi(self._raw_client, self._server, self._auth)

    @cached_property
    def snapshot_attribute(self) -> SnapshotAttribute:
        return SnapshotAttribute(self._raw_client, self._server, self._auth)

    @cached_property
    def spot_datafeed_subscription_api(self) -> SpotDatafeedSubscriptionApi:
        return SpotDatafeedSubscriptionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def spot_fleet_request(self) -> SpotFleetRequest:
        return SpotFleetRequest(self._raw_client, self._server, self._auth)

    @cached_property
    def spot_instances(self) -> SpotInstances:
        return SpotInstances(self._raw_client, self._server, self._auth)

    @cached_property
    def subnet_api(self) -> SubnetApi:
        return SubnetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def subnet_cidr_reservation_api(self) -> SubnetCidrReservationApi:
        return SubnetCidrReservationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tag_api(self) -> TagApi:
        return TagApi(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_mirror_filter_api(self) -> TrafficMirrorFilterApi:
        return TrafficMirrorFilterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_mirror_filter_rule_api(self) -> TrafficMirrorFilterRuleApi:
        return TrafficMirrorFilterRuleApi(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_mirror_session_api(self) -> TrafficMirrorSessionApi:
        return TrafficMirrorSessionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_mirror_target_api(self) -> TrafficMirrorTargetApi:
        return TrafficMirrorTargetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_api(self) -> TransitGatewayApi:
        return TransitGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_client_vpn_attachment_api(self) -> TransitGatewayClientVpnAttachmentApi:
        return TransitGatewayClientVpnAttachmentApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_connect_api(self) -> TransitGatewayConnectApi:
        return TransitGatewayConnectApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_connect_peer_api(self) -> TransitGatewayConnectPeerApi:
        return TransitGatewayConnectPeerApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_metering_policy_api(self) -> TransitGatewayMeteringPolicyApi:
        return TransitGatewayMeteringPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_metering_policy_entry_api(self) -> TransitGatewayMeteringPolicyEntryApi:
        return TransitGatewayMeteringPolicyEntryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_multicast_domain_api(self) -> TransitGatewayMulticastDomainApi:
        return TransitGatewayMulticastDomainApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_multicast_domain_association_api(self) -> TransitGatewayMulticastDomainAssociationApi:
        return TransitGatewayMulticastDomainAssociationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_peering_attachment_api(self) -> TransitGatewayPeeringAttachmentApi:
        return TransitGatewayPeeringAttachmentApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_policy_table_api(self) -> TransitGatewayPolicyTableApi:
        return TransitGatewayPolicyTableApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_policy_table_entry_api(self) -> TransitGatewayPolicyTableEntryApi:
        return TransitGatewayPolicyTableEntryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_prefix_list_reference_api(self) -> TransitGatewayPrefixListReferenceApi:
        return TransitGatewayPrefixListReferenceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_route_api(self) -> TransitGatewayRouteApi:
        return TransitGatewayRouteApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_route_table_api(self) -> TransitGatewayRouteTableApi:
        return TransitGatewayRouteTableApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_route_table_announcement_api(self) -> TransitGatewayRouteTableAnnouncementApi:
        return TransitGatewayRouteTableAnnouncementApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_route_table_propagation_api(self) -> TransitGatewayRouteTablePropagationApi:
        return TransitGatewayRouteTablePropagationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_vpc_attachment_api(self) -> TransitGatewayVpcAttachmentApi:
        return TransitGatewayVpcAttachmentApi(self._raw_client, self._server, self._auth)

    @cached_property
    def verified_access_endpoint_api(self) -> VerifiedAccessEndpointApi:
        return VerifiedAccessEndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def verified_access_group_api(self) -> VerifiedAccessGroupApi:
        return VerifiedAccessGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def verified_access_instance_api(self) -> VerifiedAccessInstanceApi:
        return VerifiedAccessInstanceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def verified_access_trust_provider_api(self) -> VerifiedAccessTrustProviderApi:
        return VerifiedAccessTrustProviderApi(self._raw_client, self._server, self._auth)

    @cached_property
    def volume_api(self) -> VolumeApi:
        return VolumeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_api(self) -> VpcApi:
        return VpcApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_block_public_access_exclusion_api(self) -> VpcBlockPublicAccessExclusionApi:
        return VpcBlockPublicAccessExclusionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_classic_link_api(self) -> VpcClassicLinkApi:
        return VpcClassicLinkApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_classic_link_dns_support(self) -> VpcClassicLinkDnsSupport:
        return VpcClassicLinkDnsSupport(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_encryption_control_api(self) -> VpcEncryptionControlApi:
        return VpcEncryptionControlApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_endpoint_api(self) -> VpcEndpointApi:
        return VpcEndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_endpoint_connection_api(self) -> VpcEndpointConnectionApi:
        return VpcEndpointConnectionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_endpoint_connection_notification(self) -> VpcEndpointConnectionNotification:
        return VpcEndpointConnectionNotification(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_endpoint_service_configuration(self) -> VpcEndpointServiceConfiguration:
        return VpcEndpointServiceConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_peering_connection_api(self) -> VpcPeeringConnectionApi:
        return VpcPeeringConnectionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpn_concentrator_api(self) -> VpnConcentratorApi:
        return VpnConcentratorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpn_connection_api(self) -> VpnConnectionApi:
        return VpnConnectionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpn_gateway_api(self) -> VpnGatewayApi:
        return VpnGatewayApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonEc2Client
