from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.address_transfer_api import AsyncAddressTransferApi
from .apis.allowed_images_setting import AsyncAllowedImagesSetting
from .apis.amis import AsyncAmis
from .apis.application_status_check import AsyncApplicationStatusCheck
from .apis.aws_network_performance_metric_subscription import AsyncAwsNetworkPerformanceMetricSubscription
from .apis.capacity_manager_data_export import AsyncCapacityManagerDataExport
from .apis.capacity_reservation_api import AsyncCapacityReservationApi
from .apis.capacity_reservation_fleet_api import AsyncCapacityReservationFleetApi
from .apis.carrier_gateway_api import AsyncCarrierGatewayApi
from .apis.client_vpn_endpoint_api import AsyncClientVpnEndpointApi
from .apis.client_vpn_endpoint_authorization_policy import AsyncClientVpnEndpointAuthorizationPolicy
from .apis.client_vpn_route_api import AsyncClientVpnRouteApi
from .apis.client_vpn_target_network import AsyncClientVpnTargetNetwork
from .apis.coip_pool_api import AsyncCoipPoolApi
from .apis.customer_gateway_api import AsyncCustomerGatewayApi
from .apis.declarative_policies_report_api import AsyncDeclarativePoliciesReportApi
from .apis.dhcp_option import AsyncDhcpOption
from .apis.ebs_default_kms_key_id import AsyncEbsDefaultKmsKeyId
from .apis.ebs_encryption import AsyncEbsEncryption
from .apis.egress_only_internet_gateway_api import AsyncEgressOnlyInternetGatewayApi
from .apis.elastic_ips import AsyncElasticIps
from .apis.fast_snapshot_restore import AsyncFastSnapshotRestore
from .apis.fleet import AsyncFleet
from .apis.flow_log_api import AsyncFlowLogApi
from .apis.fpga_image_api import AsyncFpgaImageApi
from .apis.fpga_image_attribute_api import AsyncFpgaImageAttributeApi
from .apis.image_api import AsyncImageApi
from .apis.image_attribute_api import AsyncImageAttributeApi
from .apis.image_usage_report_api import AsyncImageUsageReportApi
from .apis.instance_attribute_api import AsyncInstanceAttributeApi
from .apis.instance_connect_endpoint import AsyncInstanceConnectEndpoint
from .apis.instance_event_notification_attribute import AsyncInstanceEventNotificationAttribute
from .apis.instance_event_window_api import AsyncInstanceEventWindowApi
from .apis.instances import AsyncInstances
from .apis.internet_gateway_api import AsyncInternetGatewayApi
from .apis.ipam_api import AsyncIpamApi
from .apis.ipam_byoasn import AsyncIpamByoasn
from .apis.ipam_external_resource_verification_token_api import AsyncIpamExternalResourceVerificationTokenApi
from .apis.ipam_internet_registry_association_api import AsyncIpamInternetRegistryAssociationApi
from .apis.ipam_policy_api import AsyncIpamPolicyApi
from .apis.ipam_pool_allocation_api import AsyncIpamPoolAllocationApi
from .apis.ipam_pool_api import AsyncIpamPoolApi
from .apis.ipam_prefix_list_resolver_api import AsyncIpamPrefixListResolverApi
from .apis.ipam_prefix_list_resolver_target_api import AsyncIpamPrefixListResolverTargetApi
from .apis.ipam_resource_discovery_api import AsyncIpamResourceDiscoveryApi
from .apis.ipam_routing_policy_registration_api import AsyncIpamRoutingPolicyRegistrationApi
from .apis.ipam_scope_api import AsyncIpamScopeApi
from .apis.keypairs import AsyncKeypairs
from .apis.launch_template_version_api import AsyncLaunchTemplateVersionApi
from .apis.launch_templates import AsyncLaunchTemplates
from .apis.local_gateway_route_api import AsyncLocalGatewayRouteApi
from .apis.local_gateway_route_table_api import AsyncLocalGatewayRouteTableApi
from .apis.local_gateway_route_table_virtual_interface_group_association_api import (
    AsyncLocalGatewayRouteTableVirtualInterfaceGroupAssociationApi,
)
from .apis.local_gateway_route_table_vpc_association_api import AsyncLocalGatewayRouteTableVpcAssociationApi
from .apis.local_gateway_virtual_interface_api import AsyncLocalGatewayVirtualInterfaceApi
from .apis.local_gateway_virtual_interface_group_api import AsyncLocalGatewayVirtualInterfaceGroupApi
from .apis.managed_prefix_list_api import AsyncManagedPrefixListApi
from .apis.nat_gateway_api import AsyncNatGatewayApi
from .apis.network_acl_api import AsyncNetworkAclApi
from .apis.network_insights_access_scope_api import AsyncNetworkInsightsAccessScopeApi
from .apis.network_insights_path_api import AsyncNetworkInsightsPathApi
from .apis.network_interface_api import AsyncNetworkInterfaceApi
from .apis.network_interface_attribute import AsyncNetworkInterfaceAttribute
from .apis.network_interface_permission_api import AsyncNetworkInterfacePermissionApi
from .apis.operations import AsyncOperations
from .apis.placement_group_api import AsyncPlacementGroupApi
from .apis.public_ipv4_pool_api import AsyncPublicIpv4PoolApi
from .apis.regions import AsyncRegions
from .apis.reserved_instances_listing_api import AsyncReservedInstancesListingApi
from .apis.route_server_api import AsyncRouteServerApi
from .apis.route_server_endpoint_api import AsyncRouteServerEndpointApi
from .apis.route_server_peer_api import AsyncRouteServerPeerApi
from .apis.route_server_propagation_api import AsyncRouteServerPropagationApi
from .apis.route_table_api import AsyncRouteTableApi
from .apis.secondary_network_api import AsyncSecondaryNetworkApi
from .apis.secondary_subnet_api import AsyncSecondarySubnetApi
from .apis.security_groups import AsyncSecurityGroups
from .apis.snapshot_api import AsyncSnapshotApi
from .apis.snapshot_attribute import AsyncSnapshotAttribute
from .apis.spot_datafeed_subscription_api import AsyncSpotDatafeedSubscriptionApi
from .apis.spot_fleet_request import AsyncSpotFleetRequest
from .apis.spot_instances import AsyncSpotInstances
from .apis.subnet_api import AsyncSubnetApi
from .apis.subnet_cidr_reservation_api import AsyncSubnetCidrReservationApi
from .apis.tag_api import AsyncTagApi
from .apis.traffic_mirror_filter_api import AsyncTrafficMirrorFilterApi
from .apis.traffic_mirror_filter_rule_api import AsyncTrafficMirrorFilterRuleApi
from .apis.traffic_mirror_session_api import AsyncTrafficMirrorSessionApi
from .apis.traffic_mirror_target_api import AsyncTrafficMirrorTargetApi
from .apis.transit_gateway_api import AsyncTransitGatewayApi
from .apis.transit_gateway_client_vpn_attachment_api import AsyncTransitGatewayClientVpnAttachmentApi
from .apis.transit_gateway_connect_api import AsyncTransitGatewayConnectApi
from .apis.transit_gateway_connect_peer_api import AsyncTransitGatewayConnectPeerApi
from .apis.transit_gateway_metering_policy_api import AsyncTransitGatewayMeteringPolicyApi
from .apis.transit_gateway_metering_policy_entry_api import AsyncTransitGatewayMeteringPolicyEntryApi
from .apis.transit_gateway_multicast_domain_api import AsyncTransitGatewayMulticastDomainApi
from .apis.transit_gateway_multicast_domain_association_api import AsyncTransitGatewayMulticastDomainAssociationApi
from .apis.transit_gateway_peering_attachment_api import AsyncTransitGatewayPeeringAttachmentApi
from .apis.transit_gateway_policy_table_api import AsyncTransitGatewayPolicyTableApi
from .apis.transit_gateway_policy_table_entry_api import AsyncTransitGatewayPolicyTableEntryApi
from .apis.transit_gateway_prefix_list_reference_api import AsyncTransitGatewayPrefixListReferenceApi
from .apis.transit_gateway_route_api import AsyncTransitGatewayRouteApi
from .apis.transit_gateway_route_table_announcement_api import AsyncTransitGatewayRouteTableAnnouncementApi
from .apis.transit_gateway_route_table_api import AsyncTransitGatewayRouteTableApi
from .apis.transit_gateway_route_table_propagation_api import AsyncTransitGatewayRouteTablePropagationApi
from .apis.transit_gateway_vpc_attachment_api import AsyncTransitGatewayVpcAttachmentApi
from .apis.verified_access_endpoint_api import AsyncVerifiedAccessEndpointApi
from .apis.verified_access_group_api import AsyncVerifiedAccessGroupApi
from .apis.verified_access_instance_api import AsyncVerifiedAccessInstanceApi
from .apis.verified_access_trust_provider_api import AsyncVerifiedAccessTrustProviderApi
from .apis.volume_api import AsyncVolumeApi
from .apis.vpc_api import AsyncVpcApi
from .apis.vpc_block_public_access_exclusion_api import AsyncVpcBlockPublicAccessExclusionApi
from .apis.vpc_classic_link_api import AsyncVpcClassicLinkApi
from .apis.vpc_classic_link_dns_support import AsyncVpcClassicLinkDnsSupport
from .apis.vpc_encryption_control_api import AsyncVpcEncryptionControlApi
from .apis.vpc_endpoint_api import AsyncVpcEndpointApi
from .apis.vpc_endpoint_connection_api import AsyncVpcEndpointConnectionApi
from .apis.vpc_endpoint_connection_notification import AsyncVpcEndpointConnectionNotification
from .apis.vpc_endpoint_service_configuration import AsyncVpcEndpointServiceConfiguration
from .apis.vpc_peering_connection_api import AsyncVpcPeeringConnectionApi
from .apis.vpn_concentrator_api import AsyncVpnConcentratorApi
from .apis.vpn_connection_api import AsyncVpnConnectionApi
from .apis.vpn_gateway_api import AsyncVpnGatewayApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEc2Client
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonEc2Client(BaseAmazonEc2Client[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def address_transfer_api(self) -> AsyncAddressTransferApi:
        return AsyncAddressTransferApi(self._raw_client, self._server, self._auth)

    @cached_property
    def allowed_images_setting(self) -> AsyncAllowedImagesSetting:
        return AsyncAllowedImagesSetting(self._raw_client, self._server, self._auth)

    @cached_property
    def amis(self) -> AsyncAmis:
        return AsyncAmis(self._raw_client, self._server, self._auth)

    @cached_property
    def application_status_check(self) -> AsyncApplicationStatusCheck:
        return AsyncApplicationStatusCheck(self._raw_client, self._server, self._auth)

    @cached_property
    def aws_network_performance_metric_subscription(self) -> AsyncAwsNetworkPerformanceMetricSubscription:
        return AsyncAwsNetworkPerformanceMetricSubscription(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_manager_data_export(self) -> AsyncCapacityManagerDataExport:
        return AsyncCapacityManagerDataExport(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_reservation_api(self) -> AsyncCapacityReservationApi:
        return AsyncCapacityReservationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_reservation_fleet_api(self) -> AsyncCapacityReservationFleetApi:
        return AsyncCapacityReservationFleetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def carrier_gateway_api(self) -> AsyncCarrierGatewayApi:
        return AsyncCarrierGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def client_vpn_endpoint_api(self) -> AsyncClientVpnEndpointApi:
        return AsyncClientVpnEndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def client_vpn_endpoint_authorization_policy(self) -> AsyncClientVpnEndpointAuthorizationPolicy:
        return AsyncClientVpnEndpointAuthorizationPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def client_vpn_route_api(self) -> AsyncClientVpnRouteApi:
        return AsyncClientVpnRouteApi(self._raw_client, self._server, self._auth)

    @cached_property
    def client_vpn_target_network(self) -> AsyncClientVpnTargetNetwork:
        return AsyncClientVpnTargetNetwork(self._raw_client, self._server, self._auth)

    @cached_property
    def coip_pool_api(self) -> AsyncCoipPoolApi:
        return AsyncCoipPoolApi(self._raw_client, self._server, self._auth)

    @cached_property
    def customer_gateway_api(self) -> AsyncCustomerGatewayApi:
        return AsyncCustomerGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def declarative_policies_report_api(self) -> AsyncDeclarativePoliciesReportApi:
        return AsyncDeclarativePoliciesReportApi(self._raw_client, self._server, self._auth)

    @cached_property
    def dhcp_option(self) -> AsyncDhcpOption:
        return AsyncDhcpOption(self._raw_client, self._server, self._auth)

    @cached_property
    def ebs_default_kms_key_id(self) -> AsyncEbsDefaultKmsKeyId:
        return AsyncEbsDefaultKmsKeyId(self._raw_client, self._server, self._auth)

    @cached_property
    def ebs_encryption(self) -> AsyncEbsEncryption:
        return AsyncEbsEncryption(self._raw_client, self._server, self._auth)

    @cached_property
    def egress_only_internet_gateway_api(self) -> AsyncEgressOnlyInternetGatewayApi:
        return AsyncEgressOnlyInternetGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def elastic_ips(self) -> AsyncElasticIps:
        return AsyncElasticIps(self._raw_client, self._server, self._auth)

    @cached_property
    def fast_snapshot_restore(self) -> AsyncFastSnapshotRestore:
        return AsyncFastSnapshotRestore(self._raw_client, self._server, self._auth)

    @cached_property
    def fleet(self) -> AsyncFleet:
        return AsyncFleet(self._raw_client, self._server, self._auth)

    @cached_property
    def flow_log_api(self) -> AsyncFlowLogApi:
        return AsyncFlowLogApi(self._raw_client, self._server, self._auth)

    @cached_property
    def fpga_image_api(self) -> AsyncFpgaImageApi:
        return AsyncFpgaImageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def fpga_image_attribute_api(self) -> AsyncFpgaImageAttributeApi:
        return AsyncFpgaImageAttributeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def image_api(self) -> AsyncImageApi:
        return AsyncImageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def image_attribute_api(self) -> AsyncImageAttributeApi:
        return AsyncImageAttributeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def image_usage_report_api(self) -> AsyncImageUsageReportApi:
        return AsyncImageUsageReportApi(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_attribute_api(self) -> AsyncInstanceAttributeApi:
        return AsyncInstanceAttributeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_connect_endpoint(self) -> AsyncInstanceConnectEndpoint:
        return AsyncInstanceConnectEndpoint(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_event_notification_attribute(self) -> AsyncInstanceEventNotificationAttribute:
        return AsyncInstanceEventNotificationAttribute(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_event_window_api(self) -> AsyncInstanceEventWindowApi:
        return AsyncInstanceEventWindowApi(self._raw_client, self._server, self._auth)

    @cached_property
    def instances(self) -> AsyncInstances:
        return AsyncInstances(self._raw_client, self._server, self._auth)

    @cached_property
    def internet_gateway_api(self) -> AsyncInternetGatewayApi:
        return AsyncInternetGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_api(self) -> AsyncIpamApi:
        return AsyncIpamApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_byoasn(self) -> AsyncIpamByoasn:
        return AsyncIpamByoasn(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_external_resource_verification_token_api(self) -> AsyncIpamExternalResourceVerificationTokenApi:
        return AsyncIpamExternalResourceVerificationTokenApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_internet_registry_association_api(self) -> AsyncIpamInternetRegistryAssociationApi:
        return AsyncIpamInternetRegistryAssociationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_policy_api(self) -> AsyncIpamPolicyApi:
        return AsyncIpamPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_pool_api(self) -> AsyncIpamPoolApi:
        return AsyncIpamPoolApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_pool_allocation_api(self) -> AsyncIpamPoolAllocationApi:
        return AsyncIpamPoolAllocationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_prefix_list_resolver_api(self) -> AsyncIpamPrefixListResolverApi:
        return AsyncIpamPrefixListResolverApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_prefix_list_resolver_target_api(self) -> AsyncIpamPrefixListResolverTargetApi:
        return AsyncIpamPrefixListResolverTargetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_resource_discovery_api(self) -> AsyncIpamResourceDiscoveryApi:
        return AsyncIpamResourceDiscoveryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_routing_policy_registration_api(self) -> AsyncIpamRoutingPolicyRegistrationApi:
        return AsyncIpamRoutingPolicyRegistrationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ipam_scope_api(self) -> AsyncIpamScopeApi:
        return AsyncIpamScopeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def keypairs(self) -> AsyncKeypairs:
        return AsyncKeypairs(self._raw_client, self._server, self._auth)

    @cached_property
    def launch_template_version_api(self) -> AsyncLaunchTemplateVersionApi:
        return AsyncLaunchTemplateVersionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def launch_templates(self) -> AsyncLaunchTemplates:
        return AsyncLaunchTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def local_gateway_route_api(self) -> AsyncLocalGatewayRouteApi:
        return AsyncLocalGatewayRouteApi(self._raw_client, self._server, self._auth)

    @cached_property
    def local_gateway_route_table_api(self) -> AsyncLocalGatewayRouteTableApi:
        return AsyncLocalGatewayRouteTableApi(self._raw_client, self._server, self._auth)

    @cached_property
    def local_gateway_route_table_virtual_interface_group_association_api(
        self
    ) -> AsyncLocalGatewayRouteTableVirtualInterfaceGroupAssociationApi:
        return AsyncLocalGatewayRouteTableVirtualInterfaceGroupAssociationApi(
            self._raw_client, self._server, self._auth
        )

    @cached_property
    def local_gateway_route_table_vpc_association_api(self) -> AsyncLocalGatewayRouteTableVpcAssociationApi:
        return AsyncLocalGatewayRouteTableVpcAssociationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def local_gateway_virtual_interface_api(self) -> AsyncLocalGatewayVirtualInterfaceApi:
        return AsyncLocalGatewayVirtualInterfaceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def local_gateway_virtual_interface_group_api(self) -> AsyncLocalGatewayVirtualInterfaceGroupApi:
        return AsyncLocalGatewayVirtualInterfaceGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def managed_prefix_list_api(self) -> AsyncManagedPrefixListApi:
        return AsyncManagedPrefixListApi(self._raw_client, self._server, self._auth)

    @cached_property
    def nat_gateway_api(self) -> AsyncNatGatewayApi:
        return AsyncNatGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def network_acl_api(self) -> AsyncNetworkAclApi:
        return AsyncNetworkAclApi(self._raw_client, self._server, self._auth)

    @cached_property
    def network_insights_access_scope_api(self) -> AsyncNetworkInsightsAccessScopeApi:
        return AsyncNetworkInsightsAccessScopeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def network_insights_path_api(self) -> AsyncNetworkInsightsPathApi:
        return AsyncNetworkInsightsPathApi(self._raw_client, self._server, self._auth)

    @cached_property
    def network_interface_api(self) -> AsyncNetworkInterfaceApi:
        return AsyncNetworkInterfaceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def network_interface_attribute(self) -> AsyncNetworkInterfaceAttribute:
        return AsyncNetworkInterfaceAttribute(self._raw_client, self._server, self._auth)

    @cached_property
    def network_interface_permission_api(self) -> AsyncNetworkInterfacePermissionApi:
        return AsyncNetworkInterfacePermissionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def placement_group_api(self) -> AsyncPlacementGroupApi:
        return AsyncPlacementGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def public_ipv4_pool_api(self) -> AsyncPublicIpv4PoolApi:
        return AsyncPublicIpv4PoolApi(self._raw_client, self._server, self._auth)

    @cached_property
    def regions(self) -> AsyncRegions:
        return AsyncRegions(self._raw_client, self._server, self._auth)

    @cached_property
    def reserved_instances_listing_api(self) -> AsyncReservedInstancesListingApi:
        return AsyncReservedInstancesListingApi(self._raw_client, self._server, self._auth)

    @cached_property
    def route_server_api(self) -> AsyncRouteServerApi:
        return AsyncRouteServerApi(self._raw_client, self._server, self._auth)

    @cached_property
    def route_server_endpoint_api(self) -> AsyncRouteServerEndpointApi:
        return AsyncRouteServerEndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def route_server_peer_api(self) -> AsyncRouteServerPeerApi:
        return AsyncRouteServerPeerApi(self._raw_client, self._server, self._auth)

    @cached_property
    def route_server_propagation_api(self) -> AsyncRouteServerPropagationApi:
        return AsyncRouteServerPropagationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def route_table_api(self) -> AsyncRouteTableApi:
        return AsyncRouteTableApi(self._raw_client, self._server, self._auth)

    @cached_property
    def secondary_network_api(self) -> AsyncSecondaryNetworkApi:
        return AsyncSecondaryNetworkApi(self._raw_client, self._server, self._auth)

    @cached_property
    def secondary_subnet_api(self) -> AsyncSecondarySubnetApi:
        return AsyncSecondarySubnetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def security_groups(self) -> AsyncSecurityGroups:
        return AsyncSecurityGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def snapshot_api(self) -> AsyncSnapshotApi:
        return AsyncSnapshotApi(self._raw_client, self._server, self._auth)

    @cached_property
    def snapshot_attribute(self) -> AsyncSnapshotAttribute:
        return AsyncSnapshotAttribute(self._raw_client, self._server, self._auth)

    @cached_property
    def spot_datafeed_subscription_api(self) -> AsyncSpotDatafeedSubscriptionApi:
        return AsyncSpotDatafeedSubscriptionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def spot_fleet_request(self) -> AsyncSpotFleetRequest:
        return AsyncSpotFleetRequest(self._raw_client, self._server, self._auth)

    @cached_property
    def spot_instances(self) -> AsyncSpotInstances:
        return AsyncSpotInstances(self._raw_client, self._server, self._auth)

    @cached_property
    def subnet_api(self) -> AsyncSubnetApi:
        return AsyncSubnetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def subnet_cidr_reservation_api(self) -> AsyncSubnetCidrReservationApi:
        return AsyncSubnetCidrReservationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tag_api(self) -> AsyncTagApi:
        return AsyncTagApi(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_mirror_filter_api(self) -> AsyncTrafficMirrorFilterApi:
        return AsyncTrafficMirrorFilterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_mirror_filter_rule_api(self) -> AsyncTrafficMirrorFilterRuleApi:
        return AsyncTrafficMirrorFilterRuleApi(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_mirror_session_api(self) -> AsyncTrafficMirrorSessionApi:
        return AsyncTrafficMirrorSessionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def traffic_mirror_target_api(self) -> AsyncTrafficMirrorTargetApi:
        return AsyncTrafficMirrorTargetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_api(self) -> AsyncTransitGatewayApi:
        return AsyncTransitGatewayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_client_vpn_attachment_api(self) -> AsyncTransitGatewayClientVpnAttachmentApi:
        return AsyncTransitGatewayClientVpnAttachmentApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_connect_api(self) -> AsyncTransitGatewayConnectApi:
        return AsyncTransitGatewayConnectApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_connect_peer_api(self) -> AsyncTransitGatewayConnectPeerApi:
        return AsyncTransitGatewayConnectPeerApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_metering_policy_api(self) -> AsyncTransitGatewayMeteringPolicyApi:
        return AsyncTransitGatewayMeteringPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_metering_policy_entry_api(self) -> AsyncTransitGatewayMeteringPolicyEntryApi:
        return AsyncTransitGatewayMeteringPolicyEntryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_multicast_domain_api(self) -> AsyncTransitGatewayMulticastDomainApi:
        return AsyncTransitGatewayMulticastDomainApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_multicast_domain_association_api(self) -> AsyncTransitGatewayMulticastDomainAssociationApi:
        return AsyncTransitGatewayMulticastDomainAssociationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_peering_attachment_api(self) -> AsyncTransitGatewayPeeringAttachmentApi:
        return AsyncTransitGatewayPeeringAttachmentApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_policy_table_api(self) -> AsyncTransitGatewayPolicyTableApi:
        return AsyncTransitGatewayPolicyTableApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_policy_table_entry_api(self) -> AsyncTransitGatewayPolicyTableEntryApi:
        return AsyncTransitGatewayPolicyTableEntryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_prefix_list_reference_api(self) -> AsyncTransitGatewayPrefixListReferenceApi:
        return AsyncTransitGatewayPrefixListReferenceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_route_api(self) -> AsyncTransitGatewayRouteApi:
        return AsyncTransitGatewayRouteApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_route_table_api(self) -> AsyncTransitGatewayRouteTableApi:
        return AsyncTransitGatewayRouteTableApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_route_table_announcement_api(self) -> AsyncTransitGatewayRouteTableAnnouncementApi:
        return AsyncTransitGatewayRouteTableAnnouncementApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_route_table_propagation_api(self) -> AsyncTransitGatewayRouteTablePropagationApi:
        return AsyncTransitGatewayRouteTablePropagationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def transit_gateway_vpc_attachment_api(self) -> AsyncTransitGatewayVpcAttachmentApi:
        return AsyncTransitGatewayVpcAttachmentApi(self._raw_client, self._server, self._auth)

    @cached_property
    def verified_access_endpoint_api(self) -> AsyncVerifiedAccessEndpointApi:
        return AsyncVerifiedAccessEndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def verified_access_group_api(self) -> AsyncVerifiedAccessGroupApi:
        return AsyncVerifiedAccessGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def verified_access_instance_api(self) -> AsyncVerifiedAccessInstanceApi:
        return AsyncVerifiedAccessInstanceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def verified_access_trust_provider_api(self) -> AsyncVerifiedAccessTrustProviderApi:
        return AsyncVerifiedAccessTrustProviderApi(self._raw_client, self._server, self._auth)

    @cached_property
    def volume_api(self) -> AsyncVolumeApi:
        return AsyncVolumeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_api(self) -> AsyncVpcApi:
        return AsyncVpcApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_block_public_access_exclusion_api(self) -> AsyncVpcBlockPublicAccessExclusionApi:
        return AsyncVpcBlockPublicAccessExclusionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_classic_link_api(self) -> AsyncVpcClassicLinkApi:
        return AsyncVpcClassicLinkApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_classic_link_dns_support(self) -> AsyncVpcClassicLinkDnsSupport:
        return AsyncVpcClassicLinkDnsSupport(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_encryption_control_api(self) -> AsyncVpcEncryptionControlApi:
        return AsyncVpcEncryptionControlApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_endpoint_api(self) -> AsyncVpcEndpointApi:
        return AsyncVpcEndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_endpoint_connection_api(self) -> AsyncVpcEndpointConnectionApi:
        return AsyncVpcEndpointConnectionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_endpoint_connection_notification(self) -> AsyncVpcEndpointConnectionNotification:
        return AsyncVpcEndpointConnectionNotification(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_endpoint_service_configuration(self) -> AsyncVpcEndpointServiceConfiguration:
        return AsyncVpcEndpointServiceConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def vpc_peering_connection_api(self) -> AsyncVpcPeeringConnectionApi:
        return AsyncVpcPeeringConnectionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpn_concentrator_api(self) -> AsyncVpnConcentratorApi:
        return AsyncVpnConcentratorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpn_connection_api(self) -> AsyncVpnConnectionApi:
        return AsyncVpnConnectionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpn_gateway_api(self) -> AsyncVpnGatewayApi:
        return AsyncVpnGatewayApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonEc2Client
