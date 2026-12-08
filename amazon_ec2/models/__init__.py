from . import enums
from .accelerator_count import AcceleratorCount, AcceleratorCountDict
from .accelerator_count_request import AcceleratorCountRequest, AcceleratorCountRequestDict
from .accelerator_total_memory_mi_b import AcceleratorTotalMemoryMiB, AcceleratorTotalMemoryMiBDict
from .accelerator_total_memory_mi_b_request import (
    AcceleratorTotalMemoryMiBRequest,
    AcceleratorTotalMemoryMiBRequestDict,
)
from .accept_address_transfer_request import AcceptAddressTransferRequest, AcceptAddressTransferRequestDict
from .accept_address_transfer_result import AcceptAddressTransferResult, AcceptAddressTransferResultDict
from .accept_capacity_reservation_billing_ownership_request import (
    AcceptCapacityReservationBillingOwnershipRequest,
    AcceptCapacityReservationBillingOwnershipRequestDict,
)
from .accept_capacity_reservation_billing_ownership_result import (
    AcceptCapacityReservationBillingOwnershipResult,
    AcceptCapacityReservationBillingOwnershipResultDict,
)
from .accept_reserved_instances_exchange_quote_request import (
    AcceptReservedInstancesExchangeQuoteRequest,
    AcceptReservedInstancesExchangeQuoteRequestDict,
)
from .accept_reserved_instances_exchange_quote_result import (
    AcceptReservedInstancesExchangeQuoteResult,
    AcceptReservedInstancesExchangeQuoteResultDict,
)
from .accept_transit_gateway_client_vpn_attachment_request import (
    AcceptTransitGatewayClientVpnAttachmentRequest,
    AcceptTransitGatewayClientVpnAttachmentRequestDict,
)
from .accept_transit_gateway_client_vpn_attachment_result import (
    AcceptTransitGatewayClientVpnAttachmentResult,
    AcceptTransitGatewayClientVpnAttachmentResultDict,
)
from .accept_transit_gateway_multicast_domain_associations_request import (
    AcceptTransitGatewayMulticastDomainAssociationsRequest,
    AcceptTransitGatewayMulticastDomainAssociationsRequestDict,
)
from .accept_transit_gateway_multicast_domain_associations_result import (
    AcceptTransitGatewayMulticastDomainAssociationsResult,
    AcceptTransitGatewayMulticastDomainAssociationsResultDict,
)
from .accept_transit_gateway_peering_attachment_request import (
    AcceptTransitGatewayPeeringAttachmentRequest,
    AcceptTransitGatewayPeeringAttachmentRequestDict,
)
from .accept_transit_gateway_peering_attachment_result import (
    AcceptTransitGatewayPeeringAttachmentResult,
    AcceptTransitGatewayPeeringAttachmentResultDict,
)
from .accept_transit_gateway_vpc_attachment_request import (
    AcceptTransitGatewayVpcAttachmentRequest,
    AcceptTransitGatewayVpcAttachmentRequestDict,
)
from .accept_transit_gateway_vpc_attachment_result import (
    AcceptTransitGatewayVpcAttachmentResult,
    AcceptTransitGatewayVpcAttachmentResultDict,
)
from .accept_vpc_endpoint_connections_request import (
    AcceptVpcEndpointConnectionsRequest,
    AcceptVpcEndpointConnectionsRequestDict,
)
from .accept_vpc_endpoint_connections_result import (
    AcceptVpcEndpointConnectionsResult,
    AcceptVpcEndpointConnectionsResultDict,
)
from .accept_vpc_peering_connection_request import (
    AcceptVpcPeeringConnectionRequest,
    AcceptVpcPeeringConnectionRequestDict,
)
from .accept_vpc_peering_connection_result import AcceptVpcPeeringConnectionResult, AcceptVpcPeeringConnectionResultDict
from .access_scope_analysis_finding import AccessScopeAnalysisFinding, AccessScopeAnalysisFindingDict
from .access_scope_path import AccessScopePath, AccessScopePathDict
from .access_scope_path_request import AccessScopePathRequest, AccessScopePathRequestDict
from .account_attribute import AccountAttribute, AccountAttributeDict
from .account_attribute_value import AccountAttributeValue, AccountAttributeValueDict
from .account_vpc_encryption_control import AccountVpcEncryptionControl, AccountVpcEncryptionControlDict
from .account_vpc_encryption_control_exclusions import (
    AccountVpcEncryptionControlExclusions,
    AccountVpcEncryptionControlExclusionsDict,
)
from .action_accept_address_transfer_request import (
    ActionAcceptAddressTransferRequest,
    ActionAcceptAddressTransferRequestDict,
)
from .action_accept_capacity_reservation_billing_ownership_request import (
    ActionAcceptCapacityReservationBillingOwnershipRequest,
    ActionAcceptCapacityReservationBillingOwnershipRequestDict,
)
from .action_accept_reserved_instances_exchange_quote_request import (
    ActionAcceptReservedInstancesExchangeQuoteRequest,
    ActionAcceptReservedInstancesExchangeQuoteRequestDict,
)
from .action_accept_transit_gateway_client_vpn_attachment_request import (
    ActionAcceptTransitGatewayClientVpnAttachmentRequest,
    ActionAcceptTransitGatewayClientVpnAttachmentRequestDict,
)
from .action_accept_transit_gateway_multicast_domain_associations_request import (
    ActionAcceptTransitGatewayMulticastDomainAssociationsRequest,
    ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict,
)
from .action_accept_transit_gateway_peering_attachment_request import (
    ActionAcceptTransitGatewayPeeringAttachmentRequest,
    ActionAcceptTransitGatewayPeeringAttachmentRequestDict,
)
from .action_accept_transit_gateway_vpc_attachment_request import (
    ActionAcceptTransitGatewayVpcAttachmentRequest,
    ActionAcceptTransitGatewayVpcAttachmentRequestDict,
)
from .action_accept_vpc_endpoint_connections_request import (
    ActionAcceptVpcEndpointConnectionsRequest,
    ActionAcceptVpcEndpointConnectionsRequestDict,
)
from .action_accept_vpc_peering_connection_request import (
    ActionAcceptVpcPeeringConnectionRequest,
    ActionAcceptVpcPeeringConnectionRequestDict,
)
from .action_advertise_byoip_cidr_request import ActionAdvertiseByoipCidrRequest, ActionAdvertiseByoipCidrRequestDict
from .action_allocate_address_request import ActionAllocateAddressRequest, ActionAllocateAddressRequestDict
from .action_allocate_hosts_request import ActionAllocateHostsRequest, ActionAllocateHostsRequestDict
from .action_allocate_ipam_pool_cidr_request import (
    ActionAllocateIpamPoolCidrRequest,
    ActionAllocateIpamPoolCidrRequestDict,
)
from .action_apply_security_groups_to_client_vpn_target_network_request import (
    ActionApplySecurityGroupsToClientVpnTargetNetworkRequest,
    ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict,
)
from .action_assign_ipv6_addresses_request import ActionAssignIpv6AddressesRequest, ActionAssignIpv6AddressesRequestDict
from .action_assign_private_ip_addresses_request import (
    ActionAssignPrivateIpAddressesRequest,
    ActionAssignPrivateIpAddressesRequestDict,
)
from .action_assign_private_nat_gateway_address_request import (
    ActionAssignPrivateNatGatewayAddressRequest,
    ActionAssignPrivateNatGatewayAddressRequestDict,
)
from .action_associate_address_request import ActionAssociateAddressRequest, ActionAssociateAddressRequestDict
from .action_associate_application_status_check_request import (
    ActionAssociateApplicationStatusCheckRequest,
    ActionAssociateApplicationStatusCheckRequestDict,
)
from .action_associate_capacity_reservation_billing_owner_request import (
    ActionAssociateCapacityReservationBillingOwnerRequest,
    ActionAssociateCapacityReservationBillingOwnerRequestDict,
)
from .action_associate_client_vpn_target_network_request import (
    ActionAssociateClientVpnTargetNetworkRequest,
    ActionAssociateClientVpnTargetNetworkRequestDict,
)
from .action_associate_dhcp_options_request import (
    ActionAssociateDhcpOptionsRequest,
    ActionAssociateDhcpOptionsRequestDict,
)
from .action_associate_enclave_certificate_iam_role_request import (
    ActionAssociateEnclaveCertificateIamRoleRequest,
    ActionAssociateEnclaveCertificateIamRoleRequestDict,
)
from .action_associate_iam_instance_profile_request import (
    ActionAssociateIamInstanceProfileRequest,
    ActionAssociateIamInstanceProfileRequestDict,
)
from .action_associate_instance_event_window_request import (
    ActionAssociateInstanceEventWindowRequest,
    ActionAssociateInstanceEventWindowRequestDict,
)
from .action_associate_ipam_byoasn_request import ActionAssociateIpamByoasnRequest, ActionAssociateIpamByoasnRequestDict
from .action_associate_ipam_resource_discovery_request import (
    ActionAssociateIpamResourceDiscoveryRequest,
    ActionAssociateIpamResourceDiscoveryRequestDict,
)
from .action_associate_nat_gateway_address_request import (
    ActionAssociateNatGatewayAddressRequest,
    ActionAssociateNatGatewayAddressRequestDict,
)
from .action_associate_route_server_request import (
    ActionAssociateRouteServerRequest,
    ActionAssociateRouteServerRequestDict,
)
from .action_associate_route_table_request import ActionAssociateRouteTableRequest, ActionAssociateRouteTableRequestDict
from .action_associate_security_group_vpc_request import (
    ActionAssociateSecurityGroupVpcRequest,
    ActionAssociateSecurityGroupVpcRequestDict,
)
from .action_associate_subnet_cidr_block_request import (
    ActionAssociateSubnetCidrBlockRequest,
    ActionAssociateSubnetCidrBlockRequestDict,
)
from .action_associate_transit_gateway_multicast_domain_request import (
    ActionAssociateTransitGatewayMulticastDomainRequest,
    ActionAssociateTransitGatewayMulticastDomainRequestDict,
)
from .action_associate_transit_gateway_policy_table_request import (
    ActionAssociateTransitGatewayPolicyTableRequest,
    ActionAssociateTransitGatewayPolicyTableRequestDict,
)
from .action_associate_transit_gateway_route_table_request import (
    ActionAssociateTransitGatewayRouteTableRequest,
    ActionAssociateTransitGatewayRouteTableRequestDict,
)
from .action_associate_trunk_interface_request import (
    ActionAssociateTrunkInterfaceRequest,
    ActionAssociateTrunkInterfaceRequestDict,
)
from .action_associate_vpc_cidr_block_request import (
    ActionAssociateVpcCidrBlockRequest,
    ActionAssociateVpcCidrBlockRequestDict,
)
from .action_attach_classic_link_vpc_request import (
    ActionAttachClassicLinkVpcRequest,
    ActionAttachClassicLinkVpcRequestDict,
)
from .action_attach_image_watermark_request import (
    ActionAttachImageWatermarkRequest,
    ActionAttachImageWatermarkRequestDict,
)
from .action_attach_internet_gateway_request import (
    ActionAttachInternetGatewayRequest,
    ActionAttachInternetGatewayRequestDict,
)
from .action_attach_network_interface_request import (
    ActionAttachNetworkInterfaceRequest,
    ActionAttachNetworkInterfaceRequestDict,
)
from .action_attach_verified_access_trust_provider_request import (
    ActionAttachVerifiedAccessTrustProviderRequest,
    ActionAttachVerifiedAccessTrustProviderRequestDict,
)
from .action_attach_volume_request import ActionAttachVolumeRequest, ActionAttachVolumeRequestDict
from .action_attach_vpn_gateway_request import ActionAttachVpnGatewayRequest, ActionAttachVpnGatewayRequestDict
from .action_authorize_client_vpn_ingress_request import (
    ActionAuthorizeClientVpnIngressRequest,
    ActionAuthorizeClientVpnIngressRequestDict,
)
from .action_authorize_security_group_egress_request import (
    ActionAuthorizeSecurityGroupEgressRequest,
    ActionAuthorizeSecurityGroupEgressRequestDict,
)
from .action_authorize_security_group_ingress_request import (
    ActionAuthorizeSecurityGroupIngressRequest,
    ActionAuthorizeSecurityGroupIngressRequestDict,
)
from .action_batch_modify_ipam_routing_policy_registrations_request import (
    ActionBatchModifyIpamRoutingPolicyRegistrationsRequest,
    ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict,
)
from .action_bundle_instance_request import ActionBundleInstanceRequest, ActionBundleInstanceRequestDict
from .action_cancel_bundle_task_request import ActionCancelBundleTaskRequest, ActionCancelBundleTaskRequestDict
from .action_cancel_capacity_reservation_fleets_request import (
    ActionCancelCapacityReservationFleetsRequest,
    ActionCancelCapacityReservationFleetsRequestDict,
)
from .action_cancel_capacity_reservation_request import (
    ActionCancelCapacityReservationRequest,
    ActionCancelCapacityReservationRequestDict,
)
from .action_cancel_conversion_task_request import (
    ActionCancelConversionTaskRequest,
    ActionCancelConversionTaskRequestDict,
)
from .action_cancel_declarative_policies_report_request import (
    ActionCancelDeclarativePoliciesReportRequest,
    ActionCancelDeclarativePoliciesReportRequestDict,
)
from .action_cancel_export_task_request import ActionCancelExportTaskRequest, ActionCancelExportTaskRequestDict
from .action_cancel_image_launch_permission_request import (
    ActionCancelImageLaunchPermissionRequest,
    ActionCancelImageLaunchPermissionRequestDict,
)
from .action_cancel_import_task_request import ActionCancelImportTaskRequest, ActionCancelImportTaskRequestDict
from .action_cancel_reserved_instances_listing_request import (
    ActionCancelReservedInstancesListingRequest,
    ActionCancelReservedInstancesListingRequestDict,
)
from .action_cancel_spot_fleet_requests_request import (
    ActionCancelSpotFleetRequestsRequest,
    ActionCancelSpotFleetRequestsRequestDict,
)
from .action_cancel_spot_instance_requests_request import (
    ActionCancelSpotInstanceRequestsRequest,
    ActionCancelSpotInstanceRequestsRequestDict,
)
from .action_confirm_product_instance_request import (
    ActionConfirmProductInstanceRequest,
    ActionConfirmProductInstanceRequestDict,
)
from .action_copy_fpga_image_request import ActionCopyFpgaImageRequest, ActionCopyFpgaImageRequestDict
from .action_copy_image_request import ActionCopyImageRequest, ActionCopyImageRequestDict
from .action_copy_snapshot_request import ActionCopySnapshotRequest, ActionCopySnapshotRequestDict
from .action_copy_volumes_request import ActionCopyVolumesRequest, ActionCopyVolumesRequestDict
from .action_create_application_status_check_request import (
    ActionCreateApplicationStatusCheckRequest,
    ActionCreateApplicationStatusCheckRequestDict,
)
from .action_create_capacity_manager_data_export_request import (
    ActionCreateCapacityManagerDataExportRequest,
    ActionCreateCapacityManagerDataExportRequestDict,
)
from .action_create_capacity_reservation_by_splitting_request import (
    ActionCreateCapacityReservationBySplittingRequest,
    ActionCreateCapacityReservationBySplittingRequestDict,
)
from .action_create_capacity_reservation_cancellation_quote_request import (
    ActionCreateCapacityReservationCancellationQuoteRequest,
    ActionCreateCapacityReservationCancellationQuoteRequestDict,
)
from .action_create_capacity_reservation_date_change_quote_request import (
    ActionCreateCapacityReservationDateChangeQuoteRequest,
    ActionCreateCapacityReservationDateChangeQuoteRequestDict,
)
from .action_create_capacity_reservation_fleet_request import (
    ActionCreateCapacityReservationFleetRequest,
    ActionCreateCapacityReservationFleetRequestDict,
)
from .action_create_capacity_reservation_request import (
    ActionCreateCapacityReservationRequest,
    ActionCreateCapacityReservationRequestDict,
)
from .action_create_carrier_gateway_request import (
    ActionCreateCarrierGatewayRequest,
    ActionCreateCarrierGatewayRequestDict,
)
from .action_create_client_vpn_endpoint_request import (
    ActionCreateClientVpnEndpointRequest,
    ActionCreateClientVpnEndpointRequestDict,
)
from .action_create_client_vpn_route_request import (
    ActionCreateClientVpnRouteRequest,
    ActionCreateClientVpnRouteRequestDict,
)
from .action_create_coip_cidr_request import ActionCreateCoipCidrRequest, ActionCreateCoipCidrRequestDict
from .action_create_coip_pool_request import ActionCreateCoipPoolRequest, ActionCreateCoipPoolRequestDict
from .action_create_customer_gateway_request import (
    ActionCreateCustomerGatewayRequest,
    ActionCreateCustomerGatewayRequestDict,
)
from .action_create_default_subnet_request import ActionCreateDefaultSubnetRequest, ActionCreateDefaultSubnetRequestDict
from .action_create_default_vpc_request import ActionCreateDefaultVpcRequest, ActionCreateDefaultVpcRequestDict
from .action_create_delegate_mac_volume_ownership_task_request import (
    ActionCreateDelegateMacVolumeOwnershipTaskRequest,
    ActionCreateDelegateMacVolumeOwnershipTaskRequestDict,
)
from .action_create_dhcp_options_request import ActionCreateDhcpOptionsRequest, ActionCreateDhcpOptionsRequestDict
from .action_create_egress_only_internet_gateway_request import (
    ActionCreateEgressOnlyInternetGatewayRequest,
    ActionCreateEgressOnlyInternetGatewayRequestDict,
)
from .action_create_fleet_request import ActionCreateFleetRequest, ActionCreateFleetRequestDict
from .action_create_flow_logs_request import ActionCreateFlowLogsRequest, ActionCreateFlowLogsRequestDict
from .action_create_fpga_image_request import ActionCreateFpgaImageRequest, ActionCreateFpgaImageRequestDict
from .action_create_image_request import ActionCreateImageRequest, ActionCreateImageRequestDict
from .action_create_image_usage_report_request import (
    ActionCreateImageUsageReportRequest,
    ActionCreateImageUsageReportRequestDict,
)
from .action_create_instance_connect_endpoint_request import (
    ActionCreateInstanceConnectEndpointRequest,
    ActionCreateInstanceConnectEndpointRequestDict,
)
from .action_create_instance_event_window_request import (
    ActionCreateInstanceEventWindowRequest,
    ActionCreateInstanceEventWindowRequestDict,
)
from .action_create_instance_export_task_request import (
    ActionCreateInstanceExportTaskRequest,
    ActionCreateInstanceExportTaskRequestDict,
)
from .action_create_internet_gateway_request import (
    ActionCreateInternetGatewayRequest,
    ActionCreateInternetGatewayRequestDict,
)
from .action_create_interruptible_capacity_reservation_allocation_request import (
    ActionCreateInterruptibleCapacityReservationAllocationRequest,
    ActionCreateInterruptibleCapacityReservationAllocationRequestDict,
)
from .action_create_ipam_external_resource_verification_token_request import (
    ActionCreateIpamExternalResourceVerificationTokenRequest,
    ActionCreateIpamExternalResourceVerificationTokenRequestDict,
)
from .action_create_ipam_internet_registry_association_request import (
    ActionCreateIpamInternetRegistryAssociationRequest,
    ActionCreateIpamInternetRegistryAssociationRequestDict,
)
from .action_create_ipam_policy_request import ActionCreateIpamPolicyRequest, ActionCreateIpamPolicyRequestDict
from .action_create_ipam_pool_request import ActionCreateIpamPoolRequest, ActionCreateIpamPoolRequestDict
from .action_create_ipam_prefix_list_resolver_request import (
    ActionCreateIpamPrefixListResolverRequest,
    ActionCreateIpamPrefixListResolverRequestDict,
)
from .action_create_ipam_prefix_list_resolver_target_request import (
    ActionCreateIpamPrefixListResolverTargetRequest,
    ActionCreateIpamPrefixListResolverTargetRequestDict,
)
from .action_create_ipam_request import ActionCreateIpamRequest, ActionCreateIpamRequestDict
from .action_create_ipam_resource_discovery_request import (
    ActionCreateIpamResourceDiscoveryRequest,
    ActionCreateIpamResourceDiscoveryRequestDict,
)
from .action_create_ipam_routing_policy_registration_request import (
    ActionCreateIpamRoutingPolicyRegistrationRequest,
    ActionCreateIpamRoutingPolicyRegistrationRequestDict,
)
from .action_create_ipam_scope_request import ActionCreateIpamScopeRequest, ActionCreateIpamScopeRequestDict
from .action_create_key_pair_request import ActionCreateKeyPairRequest, ActionCreateKeyPairRequestDict
from .action_create_launch_template_request import (
    ActionCreateLaunchTemplateRequest,
    ActionCreateLaunchTemplateRequestDict,
)
from .action_create_launch_template_version_request import (
    ActionCreateLaunchTemplateVersionRequest,
    ActionCreateLaunchTemplateVersionRequestDict,
)
from .action_create_local_gateway_route_request import (
    ActionCreateLocalGatewayRouteRequest,
    ActionCreateLocalGatewayRouteRequestDict,
)
from .action_create_local_gateway_route_table_request import (
    ActionCreateLocalGatewayRouteTableRequest,
    ActionCreateLocalGatewayRouteTableRequestDict,
)
from .action_create_local_gateway_route_table_virtual_interface_group_association_request import (
    ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest,
    ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict,
)
from .action_create_local_gateway_route_table_vpc_association_request import (
    ActionCreateLocalGatewayRouteTableVpcAssociationRequest,
    ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict,
)
from .action_create_local_gateway_virtual_interface_group_request import (
    ActionCreateLocalGatewayVirtualInterfaceGroupRequest,
    ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict,
)
from .action_create_local_gateway_virtual_interface_request import (
    ActionCreateLocalGatewayVirtualInterfaceRequest,
    ActionCreateLocalGatewayVirtualInterfaceRequestDict,
)
from .action_create_mac_system_integrity_protection_modification_task_request import (
    ActionCreateMacSystemIntegrityProtectionModificationTaskRequest,
    ActionCreateMacSystemIntegrityProtectionModificationTaskRequestDict,
)
from .action_create_managed_prefix_list_request import (
    ActionCreateManagedPrefixListRequest,
    ActionCreateManagedPrefixListRequestDict,
)
from .action_create_nat_gateway_request import ActionCreateNatGatewayRequest, ActionCreateNatGatewayRequestDict
from .action_create_network_acl_entry_request import (
    ActionCreateNetworkAclEntryRequest,
    ActionCreateNetworkAclEntryRequestDict,
)
from .action_create_network_acl_request import ActionCreateNetworkAclRequest, ActionCreateNetworkAclRequestDict
from .action_create_network_insights_access_scope_request import (
    ActionCreateNetworkInsightsAccessScopeRequest,
    ActionCreateNetworkInsightsAccessScopeRequestDict,
)
from .action_create_network_insights_path_request import (
    ActionCreateNetworkInsightsPathRequest,
    ActionCreateNetworkInsightsPathRequestDict,
)
from .action_create_network_interface_permission_request import (
    ActionCreateNetworkInterfacePermissionRequest,
    ActionCreateNetworkInterfacePermissionRequestDict,
)
from .action_create_network_interface_request import (
    ActionCreateNetworkInterfaceRequest,
    ActionCreateNetworkInterfaceRequestDict,
)
from .action_create_placement_group_request import (
    ActionCreatePlacementGroupRequest,
    ActionCreatePlacementGroupRequestDict,
)
from .action_create_public_ipv4_pool_request import (
    ActionCreatePublicIpv4PoolRequest,
    ActionCreatePublicIpv4PoolRequestDict,
)
from .action_create_replace_root_volume_task_request import (
    ActionCreateReplaceRootVolumeTaskRequest,
    ActionCreateReplaceRootVolumeTaskRequestDict,
)
from .action_create_reserved_instances_listing_request import (
    ActionCreateReservedInstancesListingRequest,
    ActionCreateReservedInstancesListingRequestDict,
)
from .action_create_restore_image_task_request import (
    ActionCreateRestoreImageTaskRequest,
    ActionCreateRestoreImageTaskRequestDict,
)
from .action_create_route_request import ActionCreateRouteRequest, ActionCreateRouteRequestDict
from .action_create_route_server_endpoint_request import (
    ActionCreateRouteServerEndpointRequest,
    ActionCreateRouteServerEndpointRequestDict,
)
from .action_create_route_server_peer_request import (
    ActionCreateRouteServerPeerRequest,
    ActionCreateRouteServerPeerRequestDict,
)
from .action_create_route_server_request import ActionCreateRouteServerRequest, ActionCreateRouteServerRequestDict
from .action_create_route_table_request import ActionCreateRouteTableRequest, ActionCreateRouteTableRequestDict
from .action_create_secondary_network_request import (
    ActionCreateSecondaryNetworkRequest,
    ActionCreateSecondaryNetworkRequestDict,
)
from .action_create_secondary_subnet_request import (
    ActionCreateSecondarySubnetRequest,
    ActionCreateSecondarySubnetRequestDict,
)
from .action_create_security_group_request import ActionCreateSecurityGroupRequest, ActionCreateSecurityGroupRequestDict
from .action_create_snapshot_request import ActionCreateSnapshotRequest, ActionCreateSnapshotRequestDict
from .action_create_snapshots_request import ActionCreateSnapshotsRequest, ActionCreateSnapshotsRequestDict
from .action_create_spot_datafeed_subscription_request import (
    ActionCreateSpotDatafeedSubscriptionRequest,
    ActionCreateSpotDatafeedSubscriptionRequestDict,
)
from .action_create_store_image_task_request import (
    ActionCreateStoreImageTaskRequest,
    ActionCreateStoreImageTaskRequestDict,
)
from .action_create_subnet_cidr_reservation_request import (
    ActionCreateSubnetCidrReservationRequest,
    ActionCreateSubnetCidrReservationRequestDict,
)
from .action_create_subnet_request import ActionCreateSubnetRequest, ActionCreateSubnetRequestDict
from .action_create_tags_request import ActionCreateTagsRequest, ActionCreateTagsRequestDict
from .action_create_traffic_mirror_filter_request import (
    ActionCreateTrafficMirrorFilterRequest,
    ActionCreateTrafficMirrorFilterRequestDict,
)
from .action_create_traffic_mirror_filter_rule_request import (
    ActionCreateTrafficMirrorFilterRuleRequest,
    ActionCreateTrafficMirrorFilterRuleRequestDict,
)
from .action_create_traffic_mirror_session_request import (
    ActionCreateTrafficMirrorSessionRequest,
    ActionCreateTrafficMirrorSessionRequestDict,
)
from .action_create_traffic_mirror_target_request import (
    ActionCreateTrafficMirrorTargetRequest,
    ActionCreateTrafficMirrorTargetRequestDict,
)
from .action_create_transit_gateway_connect_peer_request import (
    ActionCreateTransitGatewayConnectPeerRequest,
    ActionCreateTransitGatewayConnectPeerRequestDict,
)
from .action_create_transit_gateway_connect_request import (
    ActionCreateTransitGatewayConnectRequest,
    ActionCreateTransitGatewayConnectRequestDict,
)
from .action_create_transit_gateway_metering_policy_entry_request import (
    ActionCreateTransitGatewayMeteringPolicyEntryRequest,
    ActionCreateTransitGatewayMeteringPolicyEntryRequestDict,
)
from .action_create_transit_gateway_metering_policy_request import (
    ActionCreateTransitGatewayMeteringPolicyRequest,
    ActionCreateTransitGatewayMeteringPolicyRequestDict,
)
from .action_create_transit_gateway_multicast_domain_request import (
    ActionCreateTransitGatewayMulticastDomainRequest,
    ActionCreateTransitGatewayMulticastDomainRequestDict,
)
from .action_create_transit_gateway_peering_attachment_request import (
    ActionCreateTransitGatewayPeeringAttachmentRequest,
    ActionCreateTransitGatewayPeeringAttachmentRequestDict,
)
from .action_create_transit_gateway_policy_table_entry_request import (
    ActionCreateTransitGatewayPolicyTableEntryRequest,
    ActionCreateTransitGatewayPolicyTableEntryRequestDict,
)
from .action_create_transit_gateway_policy_table_request import (
    ActionCreateTransitGatewayPolicyTableRequest,
    ActionCreateTransitGatewayPolicyTableRequestDict,
)
from .action_create_transit_gateway_prefix_list_reference_request import (
    ActionCreateTransitGatewayPrefixListReferenceRequest,
    ActionCreateTransitGatewayPrefixListReferenceRequestDict,
)
from .action_create_transit_gateway_request import (
    ActionCreateTransitGatewayRequest,
    ActionCreateTransitGatewayRequestDict,
)
from .action_create_transit_gateway_route_request import (
    ActionCreateTransitGatewayRouteRequest,
    ActionCreateTransitGatewayRouteRequestDict,
)
from .action_create_transit_gateway_route_table_announcement_request import (
    ActionCreateTransitGatewayRouteTableAnnouncementRequest,
    ActionCreateTransitGatewayRouteTableAnnouncementRequestDict,
)
from .action_create_transit_gateway_route_table_request import (
    ActionCreateTransitGatewayRouteTableRequest,
    ActionCreateTransitGatewayRouteTableRequestDict,
)
from .action_create_transit_gateway_vpc_attachment_request import (
    ActionCreateTransitGatewayVpcAttachmentRequest,
    ActionCreateTransitGatewayVpcAttachmentRequestDict,
)
from .action_create_verified_access_endpoint_request import (
    ActionCreateVerifiedAccessEndpointRequest,
    ActionCreateVerifiedAccessEndpointRequestDict,
)
from .action_create_verified_access_group_request import (
    ActionCreateVerifiedAccessGroupRequest,
    ActionCreateVerifiedAccessGroupRequestDict,
)
from .action_create_verified_access_instance_request import (
    ActionCreateVerifiedAccessInstanceRequest,
    ActionCreateVerifiedAccessInstanceRequestDict,
)
from .action_create_verified_access_trust_provider_request import (
    ActionCreateVerifiedAccessTrustProviderRequest,
    ActionCreateVerifiedAccessTrustProviderRequestDict,
)
from .action_create_volume_request import ActionCreateVolumeRequest, ActionCreateVolumeRequestDict
from .action_create_vpc_block_public_access_exclusion_request import (
    ActionCreateVpcBlockPublicAccessExclusionRequest,
    ActionCreateVpcBlockPublicAccessExclusionRequestDict,
)
from .action_create_vpc_encryption_control_request import (
    ActionCreateVpcEncryptionControlRequest,
    ActionCreateVpcEncryptionControlRequestDict,
)
from .action_create_vpc_endpoint_connection_notification_request import (
    ActionCreateVpcEndpointConnectionNotificationRequest,
    ActionCreateVpcEndpointConnectionNotificationRequestDict,
)
from .action_create_vpc_endpoint_request import ActionCreateVpcEndpointRequest, ActionCreateVpcEndpointRequestDict
from .action_create_vpc_endpoint_service_configuration_request import (
    ActionCreateVpcEndpointServiceConfigurationRequest,
    ActionCreateVpcEndpointServiceConfigurationRequestDict,
)
from .action_create_vpc_peering_connection_request import (
    ActionCreateVpcPeeringConnectionRequest,
    ActionCreateVpcPeeringConnectionRequestDict,
)
from .action_create_vpc_request import ActionCreateVpcRequest, ActionCreateVpcRequestDict
from .action_create_vpn_concentrator_request import (
    ActionCreateVpnConcentratorRequest,
    ActionCreateVpnConcentratorRequestDict,
)
from .action_create_vpn_connection_request import ActionCreateVpnConnectionRequest, ActionCreateVpnConnectionRequestDict
from .action_create_vpn_connection_route_request import (
    ActionCreateVpnConnectionRouteRequest,
    ActionCreateVpnConnectionRouteRequestDict,
)
from .action_create_vpn_gateway_request import ActionCreateVpnGatewayRequest, ActionCreateVpnGatewayRequestDict
from .action_delete_application_status_check_request import (
    ActionDeleteApplicationStatusCheckRequest,
    ActionDeleteApplicationStatusCheckRequestDict,
)
from .action_delete_capacity_manager_data_export_request import (
    ActionDeleteCapacityManagerDataExportRequest,
    ActionDeleteCapacityManagerDataExportRequestDict,
)
from .action_delete_carrier_gateway_request import (
    ActionDeleteCarrierGatewayRequest,
    ActionDeleteCarrierGatewayRequestDict,
)
from .action_delete_client_vpn_endpoint_authorization_policy_request import (
    ActionDeleteClientVpnEndpointAuthorizationPolicyRequest,
    ActionDeleteClientVpnEndpointAuthorizationPolicyRequestDict,
)
from .action_delete_client_vpn_endpoint_request import (
    ActionDeleteClientVpnEndpointRequest,
    ActionDeleteClientVpnEndpointRequestDict,
)
from .action_delete_client_vpn_route_request import (
    ActionDeleteClientVpnRouteRequest,
    ActionDeleteClientVpnRouteRequestDict,
)
from .action_delete_coip_cidr_request import ActionDeleteCoipCidrRequest, ActionDeleteCoipCidrRequestDict
from .action_delete_coip_pool_request import ActionDeleteCoipPoolRequest, ActionDeleteCoipPoolRequestDict
from .action_delete_customer_gateway_request import (
    ActionDeleteCustomerGatewayRequest,
    ActionDeleteCustomerGatewayRequestDict,
)
from .action_delete_dhcp_options_request import ActionDeleteDhcpOptionsRequest, ActionDeleteDhcpOptionsRequestDict
from .action_delete_egress_only_internet_gateway_request import (
    ActionDeleteEgressOnlyInternetGatewayRequest,
    ActionDeleteEgressOnlyInternetGatewayRequestDict,
)
from .action_delete_fleets_request import ActionDeleteFleetsRequest, ActionDeleteFleetsRequestDict
from .action_delete_flow_logs_request import ActionDeleteFlowLogsRequest, ActionDeleteFlowLogsRequestDict
from .action_delete_fpga_image_request import ActionDeleteFpgaImageRequest, ActionDeleteFpgaImageRequestDict
from .action_delete_image_usage_report_request import (
    ActionDeleteImageUsageReportRequest,
    ActionDeleteImageUsageReportRequestDict,
)
from .action_delete_instance_connect_endpoint_request import (
    ActionDeleteInstanceConnectEndpointRequest,
    ActionDeleteInstanceConnectEndpointRequestDict,
)
from .action_delete_instance_event_window_request import (
    ActionDeleteInstanceEventWindowRequest,
    ActionDeleteInstanceEventWindowRequestDict,
)
from .action_delete_internet_gateway_request import (
    ActionDeleteInternetGatewayRequest,
    ActionDeleteInternetGatewayRequestDict,
)
from .action_delete_ipam_external_resource_verification_token_request import (
    ActionDeleteIpamExternalResourceVerificationTokenRequest,
    ActionDeleteIpamExternalResourceVerificationTokenRequestDict,
)
from .action_delete_ipam_internet_registry_association_request import (
    ActionDeleteIpamInternetRegistryAssociationRequest,
    ActionDeleteIpamInternetRegistryAssociationRequestDict,
)
from .action_delete_ipam_policy_request import ActionDeleteIpamPolicyRequest, ActionDeleteIpamPolicyRequestDict
from .action_delete_ipam_pool_request import ActionDeleteIpamPoolRequest, ActionDeleteIpamPoolRequestDict
from .action_delete_ipam_prefix_list_resolver_request import (
    ActionDeleteIpamPrefixListResolverRequest,
    ActionDeleteIpamPrefixListResolverRequestDict,
)
from .action_delete_ipam_prefix_list_resolver_target_request import (
    ActionDeleteIpamPrefixListResolverTargetRequest,
    ActionDeleteIpamPrefixListResolverTargetRequestDict,
)
from .action_delete_ipam_request import ActionDeleteIpamRequest, ActionDeleteIpamRequestDict
from .action_delete_ipam_resource_discovery_request import (
    ActionDeleteIpamResourceDiscoveryRequest,
    ActionDeleteIpamResourceDiscoveryRequestDict,
)
from .action_delete_ipam_routing_policy_registration_request import (
    ActionDeleteIpamRoutingPolicyRegistrationRequest,
    ActionDeleteIpamRoutingPolicyRegistrationRequestDict,
)
from .action_delete_ipam_scope_request import ActionDeleteIpamScopeRequest, ActionDeleteIpamScopeRequestDict
from .action_delete_key_pair_request import ActionDeleteKeyPairRequest, ActionDeleteKeyPairRequestDict
from .action_delete_launch_template_request import (
    ActionDeleteLaunchTemplateRequest,
    ActionDeleteLaunchTemplateRequestDict,
)
from .action_delete_launch_template_versions_request import (
    ActionDeleteLaunchTemplateVersionsRequest,
    ActionDeleteLaunchTemplateVersionsRequestDict,
)
from .action_delete_local_gateway_route_request import (
    ActionDeleteLocalGatewayRouteRequest,
    ActionDeleteLocalGatewayRouteRequestDict,
)
from .action_delete_local_gateway_route_table_request import (
    ActionDeleteLocalGatewayRouteTableRequest,
    ActionDeleteLocalGatewayRouteTableRequestDict,
)
from .action_delete_local_gateway_route_table_virtual_interface_group_association_request import (
    ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest,
    ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict,
)
from .action_delete_local_gateway_route_table_vpc_association_request import (
    ActionDeleteLocalGatewayRouteTableVpcAssociationRequest,
    ActionDeleteLocalGatewayRouteTableVpcAssociationRequestDict,
)
from .action_delete_local_gateway_virtual_interface_group_request import (
    ActionDeleteLocalGatewayVirtualInterfaceGroupRequest,
    ActionDeleteLocalGatewayVirtualInterfaceGroupRequestDict,
)
from .action_delete_local_gateway_virtual_interface_request import (
    ActionDeleteLocalGatewayVirtualInterfaceRequest,
    ActionDeleteLocalGatewayVirtualInterfaceRequestDict,
)
from .action_delete_managed_prefix_list_request import (
    ActionDeleteManagedPrefixListRequest,
    ActionDeleteManagedPrefixListRequestDict,
)
from .action_delete_nat_gateway_request import ActionDeleteNatGatewayRequest, ActionDeleteNatGatewayRequestDict
from .action_delete_network_acl_entry_request import (
    ActionDeleteNetworkAclEntryRequest,
    ActionDeleteNetworkAclEntryRequestDict,
)
from .action_delete_network_acl_request import ActionDeleteNetworkAclRequest, ActionDeleteNetworkAclRequestDict
from .action_delete_network_insights_access_scope_analysis_request import (
    ActionDeleteNetworkInsightsAccessScopeAnalysisRequest,
    ActionDeleteNetworkInsightsAccessScopeAnalysisRequestDict,
)
from .action_delete_network_insights_access_scope_request import (
    ActionDeleteNetworkInsightsAccessScopeRequest,
    ActionDeleteNetworkInsightsAccessScopeRequestDict,
)
from .action_delete_network_insights_analysis_request import (
    ActionDeleteNetworkInsightsAnalysisRequest,
    ActionDeleteNetworkInsightsAnalysisRequestDict,
)
from .action_delete_network_insights_path_request import (
    ActionDeleteNetworkInsightsPathRequest,
    ActionDeleteNetworkInsightsPathRequestDict,
)
from .action_delete_network_interface_permission_request import (
    ActionDeleteNetworkInterfacePermissionRequest,
    ActionDeleteNetworkInterfacePermissionRequestDict,
)
from .action_delete_network_interface_request import (
    ActionDeleteNetworkInterfaceRequest,
    ActionDeleteNetworkInterfaceRequestDict,
)
from .action_delete_placement_group_request import (
    ActionDeletePlacementGroupRequest,
    ActionDeletePlacementGroupRequestDict,
)
from .action_delete_public_ipv4_pool_request import (
    ActionDeletePublicIpv4PoolRequest,
    ActionDeletePublicIpv4PoolRequestDict,
)
from .action_delete_queued_reserved_instances_request import (
    ActionDeleteQueuedReservedInstancesRequest,
    ActionDeleteQueuedReservedInstancesRequestDict,
)
from .action_delete_route_request import ActionDeleteRouteRequest, ActionDeleteRouteRequestDict
from .action_delete_route_server_endpoint_request import (
    ActionDeleteRouteServerEndpointRequest,
    ActionDeleteRouteServerEndpointRequestDict,
)
from .action_delete_route_server_peer_request import (
    ActionDeleteRouteServerPeerRequest,
    ActionDeleteRouteServerPeerRequestDict,
)
from .action_delete_route_server_request import ActionDeleteRouteServerRequest, ActionDeleteRouteServerRequestDict
from .action_delete_route_table_request import ActionDeleteRouteTableRequest, ActionDeleteRouteTableRequestDict
from .action_delete_secondary_network_request import (
    ActionDeleteSecondaryNetworkRequest,
    ActionDeleteSecondaryNetworkRequestDict,
)
from .action_delete_secondary_subnet_request import (
    ActionDeleteSecondarySubnetRequest,
    ActionDeleteSecondarySubnetRequestDict,
)
from .action_delete_security_group_request import ActionDeleteSecurityGroupRequest, ActionDeleteSecurityGroupRequestDict
from .action_delete_snapshot_request import ActionDeleteSnapshotRequest, ActionDeleteSnapshotRequestDict
from .action_delete_spot_datafeed_subscription_request import (
    ActionDeleteSpotDatafeedSubscriptionRequest,
    ActionDeleteSpotDatafeedSubscriptionRequestDict,
)
from .action_delete_subnet_cidr_reservation_request import (
    ActionDeleteSubnetCidrReservationRequest,
    ActionDeleteSubnetCidrReservationRequestDict,
)
from .action_delete_subnet_request import ActionDeleteSubnetRequest, ActionDeleteSubnetRequestDict
from .action_delete_tags_request import ActionDeleteTagsRequest, ActionDeleteTagsRequestDict
from .action_delete_traffic_mirror_filter_request import (
    ActionDeleteTrafficMirrorFilterRequest,
    ActionDeleteTrafficMirrorFilterRequestDict,
)
from .action_delete_traffic_mirror_filter_rule_request import (
    ActionDeleteTrafficMirrorFilterRuleRequest,
    ActionDeleteTrafficMirrorFilterRuleRequestDict,
)
from .action_delete_traffic_mirror_session_request import (
    ActionDeleteTrafficMirrorSessionRequest,
    ActionDeleteTrafficMirrorSessionRequestDict,
)
from .action_delete_traffic_mirror_target_request import (
    ActionDeleteTrafficMirrorTargetRequest,
    ActionDeleteTrafficMirrorTargetRequestDict,
)
from .action_delete_transit_gateway_client_vpn_attachment_request import (
    ActionDeleteTransitGatewayClientVpnAttachmentRequest,
    ActionDeleteTransitGatewayClientVpnAttachmentRequestDict,
)
from .action_delete_transit_gateway_connect_peer_request import (
    ActionDeleteTransitGatewayConnectPeerRequest,
    ActionDeleteTransitGatewayConnectPeerRequestDict,
)
from .action_delete_transit_gateway_connect_request import (
    ActionDeleteTransitGatewayConnectRequest,
    ActionDeleteTransitGatewayConnectRequestDict,
)
from .action_delete_transit_gateway_metering_policy_entry_request import (
    ActionDeleteTransitGatewayMeteringPolicyEntryRequest,
    ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict,
)
from .action_delete_transit_gateway_metering_policy_request import (
    ActionDeleteTransitGatewayMeteringPolicyRequest,
    ActionDeleteTransitGatewayMeteringPolicyRequestDict,
)
from .action_delete_transit_gateway_multicast_domain_request import (
    ActionDeleteTransitGatewayMulticastDomainRequest,
    ActionDeleteTransitGatewayMulticastDomainRequestDict,
)
from .action_delete_transit_gateway_peering_attachment_request import (
    ActionDeleteTransitGatewayPeeringAttachmentRequest,
    ActionDeleteTransitGatewayPeeringAttachmentRequestDict,
)
from .action_delete_transit_gateway_policy_table_entry_request import (
    ActionDeleteTransitGatewayPolicyTableEntryRequest,
    ActionDeleteTransitGatewayPolicyTableEntryRequestDict,
)
from .action_delete_transit_gateway_policy_table_request import (
    ActionDeleteTransitGatewayPolicyTableRequest,
    ActionDeleteTransitGatewayPolicyTableRequestDict,
)
from .action_delete_transit_gateway_prefix_list_reference_request import (
    ActionDeleteTransitGatewayPrefixListReferenceRequest,
    ActionDeleteTransitGatewayPrefixListReferenceRequestDict,
)
from .action_delete_transit_gateway_request import (
    ActionDeleteTransitGatewayRequest,
    ActionDeleteTransitGatewayRequestDict,
)
from .action_delete_transit_gateway_route_request import (
    ActionDeleteTransitGatewayRouteRequest,
    ActionDeleteTransitGatewayRouteRequestDict,
)
from .action_delete_transit_gateway_route_table_announcement_request import (
    ActionDeleteTransitGatewayRouteTableAnnouncementRequest,
    ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict,
)
from .action_delete_transit_gateway_route_table_request import (
    ActionDeleteTransitGatewayRouteTableRequest,
    ActionDeleteTransitGatewayRouteTableRequestDict,
)
from .action_delete_transit_gateway_vpc_attachment_request import (
    ActionDeleteTransitGatewayVpcAttachmentRequest,
    ActionDeleteTransitGatewayVpcAttachmentRequestDict,
)
from .action_delete_verified_access_endpoint_request import (
    ActionDeleteVerifiedAccessEndpointRequest,
    ActionDeleteVerifiedAccessEndpointRequestDict,
)
from .action_delete_verified_access_group_request import (
    ActionDeleteVerifiedAccessGroupRequest,
    ActionDeleteVerifiedAccessGroupRequestDict,
)
from .action_delete_verified_access_instance_request import (
    ActionDeleteVerifiedAccessInstanceRequest,
    ActionDeleteVerifiedAccessInstanceRequestDict,
)
from .action_delete_verified_access_trust_provider_request import (
    ActionDeleteVerifiedAccessTrustProviderRequest,
    ActionDeleteVerifiedAccessTrustProviderRequestDict,
)
from .action_delete_volume_request import ActionDeleteVolumeRequest, ActionDeleteVolumeRequestDict
from .action_delete_vpc_block_public_access_exclusion_request import (
    ActionDeleteVpcBlockPublicAccessExclusionRequest,
    ActionDeleteVpcBlockPublicAccessExclusionRequestDict,
)
from .action_delete_vpc_encryption_control_request import (
    ActionDeleteVpcEncryptionControlRequest,
    ActionDeleteVpcEncryptionControlRequestDict,
)
from .action_delete_vpc_endpoint_connection_notifications_request import (
    ActionDeleteVpcEndpointConnectionNotificationsRequest,
    ActionDeleteVpcEndpointConnectionNotificationsRequestDict,
)
from .action_delete_vpc_endpoint_service_configurations_request import (
    ActionDeleteVpcEndpointServiceConfigurationsRequest,
    ActionDeleteVpcEndpointServiceConfigurationsRequestDict,
)
from .action_delete_vpc_endpoints_request import ActionDeleteVpcEndpointsRequest, ActionDeleteVpcEndpointsRequestDict
from .action_delete_vpc_peering_connection_request import (
    ActionDeleteVpcPeeringConnectionRequest,
    ActionDeleteVpcPeeringConnectionRequestDict,
)
from .action_delete_vpc_request import ActionDeleteVpcRequest, ActionDeleteVpcRequestDict
from .action_delete_vpn_concentrator_request import (
    ActionDeleteVpnConcentratorRequest,
    ActionDeleteVpnConcentratorRequestDict,
)
from .action_delete_vpn_connection_request import ActionDeleteVpnConnectionRequest, ActionDeleteVpnConnectionRequestDict
from .action_delete_vpn_connection_route_request import (
    ActionDeleteVpnConnectionRouteRequest,
    ActionDeleteVpnConnectionRouteRequestDict,
)
from .action_delete_vpn_gateway_request import ActionDeleteVpnGatewayRequest, ActionDeleteVpnGatewayRequestDict
from .action_deprovision_byoip_cidr_request import (
    ActionDeprovisionByoipCidrRequest,
    ActionDeprovisionByoipCidrRequestDict,
)
from .action_deprovision_ipam_byoasn_request import (
    ActionDeprovisionIpamByoasnRequest,
    ActionDeprovisionIpamByoasnRequestDict,
)
from .action_deprovision_ipam_pool_cidr_request import (
    ActionDeprovisionIpamPoolCidrRequest,
    ActionDeprovisionIpamPoolCidrRequestDict,
)
from .action_deprovision_public_ipv4_pool_cidr_request import (
    ActionDeprovisionPublicIpv4PoolCidrRequest,
    ActionDeprovisionPublicIpv4PoolCidrRequestDict,
)
from .action_deregister_image_request import ActionDeregisterImageRequest, ActionDeregisterImageRequestDict
from .action_deregister_instance_event_notification_attributes_request import (
    ActionDeregisterInstanceEventNotificationAttributesRequest,
    ActionDeregisterInstanceEventNotificationAttributesRequestDict,
)
from .action_deregister_transit_gateway_multicast_group_members_request import (
    ActionDeregisterTransitGatewayMulticastGroupMembersRequest,
    ActionDeregisterTransitGatewayMulticastGroupMembersRequestDict,
)
from .action_deregister_transit_gateway_multicast_group_sources_request import (
    ActionDeregisterTransitGatewayMulticastGroupSourcesRequest,
    ActionDeregisterTransitGatewayMulticastGroupSourcesRequestDict,
)
from .action_describe_account_attributes_request import (
    ActionDescribeAccountAttributesRequest,
    ActionDescribeAccountAttributesRequestDict,
)
from .action_describe_account_vpc_encryption_control_request import (
    ActionDescribeAccountVpcEncryptionControlRequest,
    ActionDescribeAccountVpcEncryptionControlRequestDict,
)
from .action_describe_address_transfers_request import (
    ActionDescribeAddressTransfersRequest,
    ActionDescribeAddressTransfersRequestDict,
)
from .action_describe_addresses_attribute_request import (
    ActionDescribeAddressesAttributeRequest,
    ActionDescribeAddressesAttributeRequestDict,
)
from .action_describe_addresses_request import ActionDescribeAddressesRequest, ActionDescribeAddressesRequestDict
from .action_describe_aggregate_id_format_request import (
    ActionDescribeAggregateIdFormatRequest,
    ActionDescribeAggregateIdFormatRequestDict,
)
from .action_describe_application_status_check_associations_request import (
    ActionDescribeApplicationStatusCheckAssociationsRequest,
    ActionDescribeApplicationStatusCheckAssociationsRequestDict,
)
from .action_describe_application_status_checks_request import (
    ActionDescribeApplicationStatusChecksRequest,
    ActionDescribeApplicationStatusChecksRequestDict,
)
from .action_describe_application_status_request import (
    ActionDescribeApplicationStatusRequest,
    ActionDescribeApplicationStatusRequestDict,
)
from .action_describe_availability_zones_request import (
    ActionDescribeAvailabilityZonesRequest,
    ActionDescribeAvailabilityZonesRequestDict,
)
from .action_describe_aws_network_performance_metric_subscriptions_request import (
    ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequest,
    ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict,
)
from .action_describe_bundle_tasks_request import ActionDescribeBundleTasksRequest, ActionDescribeBundleTasksRequestDict
from .action_describe_byoip_cidrs_request import ActionDescribeByoipCidrsRequest, ActionDescribeByoipCidrsRequestDict
from .action_describe_capacity_block_extension_history_request import (
    ActionDescribeCapacityBlockExtensionHistoryRequest,
    ActionDescribeCapacityBlockExtensionHistoryRequestDict,
)
from .action_describe_capacity_block_extension_offerings_request import (
    ActionDescribeCapacityBlockExtensionOfferingsRequest,
    ActionDescribeCapacityBlockExtensionOfferingsRequestDict,
)
from .action_describe_capacity_block_offerings_request import (
    ActionDescribeCapacityBlockOfferingsRequest,
    ActionDescribeCapacityBlockOfferingsRequestDict,
)
from .action_describe_capacity_block_status_request import (
    ActionDescribeCapacityBlockStatusRequest,
    ActionDescribeCapacityBlockStatusRequestDict,
)
from .action_describe_capacity_blocks_request import (
    ActionDescribeCapacityBlocksRequest,
    ActionDescribeCapacityBlocksRequestDict,
)
from .action_describe_capacity_manager_data_exports_request import (
    ActionDescribeCapacityManagerDataExportsRequest,
    ActionDescribeCapacityManagerDataExportsRequestDict,
)
from .action_describe_capacity_reservation_billing_requests_request import (
    ActionDescribeCapacityReservationBillingRequestsRequest,
    ActionDescribeCapacityReservationBillingRequestsRequestDict,
)
from .action_describe_capacity_reservation_cancellation_quotes_request import (
    ActionDescribeCapacityReservationCancellationQuotesRequest,
    ActionDescribeCapacityReservationCancellationQuotesRequestDict,
)
from .action_describe_capacity_reservation_date_change_quotes_request import (
    ActionDescribeCapacityReservationDateChangeQuotesRequest,
    ActionDescribeCapacityReservationDateChangeQuotesRequestDict,
)
from .action_describe_capacity_reservation_fleets_request import (
    ActionDescribeCapacityReservationFleetsRequest,
    ActionDescribeCapacityReservationFleetsRequestDict,
)
from .action_describe_capacity_reservation_topology_request import (
    ActionDescribeCapacityReservationTopologyRequest,
    ActionDescribeCapacityReservationTopologyRequestDict,
)
from .action_describe_capacity_reservations_request import (
    ActionDescribeCapacityReservationsRequest,
    ActionDescribeCapacityReservationsRequestDict,
)
from .action_describe_carrier_gateways_request import (
    ActionDescribeCarrierGatewaysRequest,
    ActionDescribeCarrierGatewaysRequestDict,
)
from .action_describe_classic_link_instances_request import (
    ActionDescribeClassicLinkInstancesRequest,
    ActionDescribeClassicLinkInstancesRequestDict,
)
from .action_describe_client_vpn_authorization_rules_request import (
    ActionDescribeClientVpnAuthorizationRulesRequest,
    ActionDescribeClientVpnAuthorizationRulesRequestDict,
)
from .action_describe_client_vpn_connections_request import (
    ActionDescribeClientVpnConnectionsRequest,
    ActionDescribeClientVpnConnectionsRequestDict,
)
from .action_describe_client_vpn_endpoints_request import (
    ActionDescribeClientVpnEndpointsRequest,
    ActionDescribeClientVpnEndpointsRequestDict,
)
from .action_describe_client_vpn_routes_request import (
    ActionDescribeClientVpnRoutesRequest,
    ActionDescribeClientVpnRoutesRequestDict,
)
from .action_describe_client_vpn_target_networks_request import (
    ActionDescribeClientVpnTargetNetworksRequest,
    ActionDescribeClientVpnTargetNetworksRequestDict,
)
from .action_describe_coip_pools_request import ActionDescribeCoipPoolsRequest, ActionDescribeCoipPoolsRequestDict
from .action_describe_conversion_tasks_request import (
    ActionDescribeConversionTasksRequest,
    ActionDescribeConversionTasksRequestDict,
)
from .action_describe_customer_gateways_request import (
    ActionDescribeCustomerGatewaysRequest,
    ActionDescribeCustomerGatewaysRequestDict,
)
from .action_describe_declarative_policies_reports_request import (
    ActionDescribeDeclarativePoliciesReportsRequest,
    ActionDescribeDeclarativePoliciesReportsRequestDict,
)
from .action_describe_dhcp_options_request import ActionDescribeDhcpOptionsRequest, ActionDescribeDhcpOptionsRequestDict
from .action_describe_egress_only_internet_gateways_request import (
    ActionDescribeEgressOnlyInternetGatewaysRequest,
    ActionDescribeEgressOnlyInternetGatewaysRequestDict,
)
from .action_describe_elastic_gpus_request import ActionDescribeElasticGpusRequest, ActionDescribeElasticGpusRequestDict
from .action_describe_export_image_tasks_request import (
    ActionDescribeExportImageTasksRequest,
    ActionDescribeExportImageTasksRequestDict,
)
from .action_describe_export_tasks_request import ActionDescribeExportTasksRequest, ActionDescribeExportTasksRequestDict
from .action_describe_fast_launch_images_request import (
    ActionDescribeFastLaunchImagesRequest,
    ActionDescribeFastLaunchImagesRequestDict,
)
from .action_describe_fast_snapshot_restores_request import (
    ActionDescribeFastSnapshotRestoresRequest,
    ActionDescribeFastSnapshotRestoresRequestDict,
)
from .action_describe_fleet_history_request import (
    ActionDescribeFleetHistoryRequest,
    ActionDescribeFleetHistoryRequestDict,
)
from .action_describe_fleet_instances_request import (
    ActionDescribeFleetInstancesRequest,
    ActionDescribeFleetInstancesRequestDict,
)
from .action_describe_fleets_request import ActionDescribeFleetsRequest, ActionDescribeFleetsRequestDict
from .action_describe_flow_logs_request import ActionDescribeFlowLogsRequest, ActionDescribeFlowLogsRequestDict
from .action_describe_fpga_image_attribute_request import (
    ActionDescribeFpgaImageAttributeRequest,
    ActionDescribeFpgaImageAttributeRequestDict,
)
from .action_describe_fpga_images_request import ActionDescribeFpgaImagesRequest, ActionDescribeFpgaImagesRequestDict
from .action_describe_host_reservation_offerings_request import (
    ActionDescribeHostReservationOfferingsRequest,
    ActionDescribeHostReservationOfferingsRequestDict,
)
from .action_describe_host_reservations_request import (
    ActionDescribeHostReservationsRequest,
    ActionDescribeHostReservationsRequestDict,
)
from .action_describe_hosts_request import ActionDescribeHostsRequest, ActionDescribeHostsRequestDict
from .action_describe_iam_instance_profile_associations_request import (
    ActionDescribeIamInstanceProfileAssociationsRequest,
    ActionDescribeIamInstanceProfileAssociationsRequestDict,
)
from .action_describe_id_format_request import ActionDescribeIdFormatRequest, ActionDescribeIdFormatRequestDict
from .action_describe_identity_id_format_request import (
    ActionDescribeIdentityIdFormatRequest,
    ActionDescribeIdentityIdFormatRequestDict,
)
from .action_describe_image_attribute_request import (
    ActionDescribeImageAttributeRequest,
    ActionDescribeImageAttributeRequestDict,
)
from .action_describe_image_references_request import (
    ActionDescribeImageReferencesRequest,
    ActionDescribeImageReferencesRequestDict,
)
from .action_describe_image_usage_report_entries_request import (
    ActionDescribeImageUsageReportEntriesRequest,
    ActionDescribeImageUsageReportEntriesRequestDict,
)
from .action_describe_image_usage_reports_request import (
    ActionDescribeImageUsageReportsRequest,
    ActionDescribeImageUsageReportsRequestDict,
)
from .action_describe_images_request import ActionDescribeImagesRequest, ActionDescribeImagesRequestDict
from .action_describe_import_image_tasks_request import (
    ActionDescribeImportImageTasksRequest,
    ActionDescribeImportImageTasksRequestDict,
)
from .action_describe_import_snapshot_tasks_request import (
    ActionDescribeImportSnapshotTasksRequest,
    ActionDescribeImportSnapshotTasksRequestDict,
)
from .action_describe_instance_attribute_request import (
    ActionDescribeInstanceAttributeRequest,
    ActionDescribeInstanceAttributeRequestDict,
)
from .action_describe_instance_connect_endpoints_request import (
    ActionDescribeInstanceConnectEndpointsRequest,
    ActionDescribeInstanceConnectEndpointsRequestDict,
)
from .action_describe_instance_credit_specifications_request import (
    ActionDescribeInstanceCreditSpecificationsRequest,
    ActionDescribeInstanceCreditSpecificationsRequestDict,
)
from .action_describe_instance_event_notification_attributes_request import (
    ActionDescribeInstanceEventNotificationAttributesRequest,
    ActionDescribeInstanceEventNotificationAttributesRequestDict,
)
from .action_describe_instance_event_windows_request import (
    ActionDescribeInstanceEventWindowsRequest,
    ActionDescribeInstanceEventWindowsRequestDict,
)
from .action_describe_instance_image_metadata_request import (
    ActionDescribeInstanceImageMetadataRequest,
    ActionDescribeInstanceImageMetadataRequestDict,
)
from .action_describe_instance_sql_ha_history_states_request import (
    ActionDescribeInstanceSqlHaHistoryStatesRequest,
    ActionDescribeInstanceSqlHaHistoryStatesRequestDict,
)
from .action_describe_instance_sql_ha_states_request import (
    ActionDescribeInstanceSqlHaStatesRequest,
    ActionDescribeInstanceSqlHaStatesRequestDict,
)
from .action_describe_instance_status_request import (
    ActionDescribeInstanceStatusRequest,
    ActionDescribeInstanceStatusRequestDict,
)
from .action_describe_instance_topology_request import (
    ActionDescribeInstanceTopologyRequest,
    ActionDescribeInstanceTopologyRequestDict,
)
from .action_describe_instance_type_offerings_request import (
    ActionDescribeInstanceTypeOfferingsRequest,
    ActionDescribeInstanceTypeOfferingsRequestDict,
)
from .action_describe_instance_types_request import (
    ActionDescribeInstanceTypesRequest,
    ActionDescribeInstanceTypesRequestDict,
)
from .action_describe_instances_request import ActionDescribeInstancesRequest, ActionDescribeInstancesRequestDict
from .action_describe_internet_gateways_request import (
    ActionDescribeInternetGatewaysRequest,
    ActionDescribeInternetGatewaysRequestDict,
)
from .action_describe_ipam_byoasn_request import ActionDescribeIpamByoasnRequest, ActionDescribeIpamByoasnRequestDict
from .action_describe_ipam_external_resource_verification_tokens_request import (
    ActionDescribeIpamExternalResourceVerificationTokensRequest,
    ActionDescribeIpamExternalResourceVerificationTokensRequestDict,
)
from .action_describe_ipam_internet_registry_associations_request import (
    ActionDescribeIpamInternetRegistryAssociationsRequest,
    ActionDescribeIpamInternetRegistryAssociationsRequestDict,
)
from .action_describe_ipam_policies_request import (
    ActionDescribeIpamPoliciesRequest,
    ActionDescribeIpamPoliciesRequestDict,
)
from .action_describe_ipam_pool_allocations_request import (
    ActionDescribeIpamPoolAllocationsRequest,
    ActionDescribeIpamPoolAllocationsRequestDict,
)
from .action_describe_ipam_pools_request import ActionDescribeIpamPoolsRequest, ActionDescribeIpamPoolsRequestDict
from .action_describe_ipam_prefix_list_resolver_targets_request import (
    ActionDescribeIpamPrefixListResolverTargetsRequest,
    ActionDescribeIpamPrefixListResolverTargetsRequestDict,
)
from .action_describe_ipam_prefix_list_resolvers_request import (
    ActionDescribeIpamPrefixListResolversRequest,
    ActionDescribeIpamPrefixListResolversRequestDict,
)
from .action_describe_ipam_resource_discoveries_request import (
    ActionDescribeIpamResourceDiscoveriesRequest,
    ActionDescribeIpamResourceDiscoveriesRequestDict,
)
from .action_describe_ipam_resource_discovery_associations_request import (
    ActionDescribeIpamResourceDiscoveryAssociationsRequest,
    ActionDescribeIpamResourceDiscoveryAssociationsRequestDict,
)
from .action_describe_ipam_scopes_request import ActionDescribeIpamScopesRequest, ActionDescribeIpamScopesRequestDict
from .action_describe_ipams_request import ActionDescribeIpamsRequest, ActionDescribeIpamsRequestDict
from .action_describe_ipv6_pools_request import ActionDescribeIpv6PoolsRequest, ActionDescribeIpv6PoolsRequestDict
from .action_describe_key_pairs_request import ActionDescribeKeyPairsRequest, ActionDescribeKeyPairsRequestDict
from .action_describe_launch_template_versions_request import (
    ActionDescribeLaunchTemplateVersionsRequest,
    ActionDescribeLaunchTemplateVersionsRequestDict,
)
from .action_describe_launch_templates_request import (
    ActionDescribeLaunchTemplatesRequest,
    ActionDescribeLaunchTemplatesRequestDict,
)
from .action_describe_local_gateway_route_table_virtual_interface_group_associations_request import (
    ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest,
    ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict,
)
from .action_describe_local_gateway_route_table_vpc_associations_request import (
    ActionDescribeLocalGatewayRouteTableVpcAssociationsRequest,
    ActionDescribeLocalGatewayRouteTableVpcAssociationsRequestDict,
)
from .action_describe_local_gateway_route_tables_request import (
    ActionDescribeLocalGatewayRouteTablesRequest,
    ActionDescribeLocalGatewayRouteTablesRequestDict,
)
from .action_describe_local_gateway_virtual_interface_groups_request import (
    ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest,
    ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict,
)
from .action_describe_local_gateway_virtual_interfaces_request import (
    ActionDescribeLocalGatewayVirtualInterfacesRequest,
    ActionDescribeLocalGatewayVirtualInterfacesRequestDict,
)
from .action_describe_local_gateways_request import (
    ActionDescribeLocalGatewaysRequest,
    ActionDescribeLocalGatewaysRequestDict,
)
from .action_describe_locked_snapshots_request import (
    ActionDescribeLockedSnapshotsRequest,
    ActionDescribeLockedSnapshotsRequestDict,
)
from .action_describe_mac_hosts_request import ActionDescribeMacHostsRequest, ActionDescribeMacHostsRequestDict
from .action_describe_mac_modification_tasks_request import (
    ActionDescribeMacModificationTasksRequest,
    ActionDescribeMacModificationTasksRequestDict,
)
from .action_describe_managed_prefix_lists_request import (
    ActionDescribeManagedPrefixListsRequest,
    ActionDescribeManagedPrefixListsRequestDict,
)
from .action_describe_moving_addresses_request import (
    ActionDescribeMovingAddressesRequest,
    ActionDescribeMovingAddressesRequestDict,
)
from .action_describe_nat_gateways_request import ActionDescribeNatGatewaysRequest, ActionDescribeNatGatewaysRequestDict
from .action_describe_network_acls_request import ActionDescribeNetworkAclsRequest, ActionDescribeNetworkAclsRequestDict
from .action_describe_network_insights_access_scope_analyses_request import (
    ActionDescribeNetworkInsightsAccessScopeAnalysesRequest,
    ActionDescribeNetworkInsightsAccessScopeAnalysesRequestDict,
)
from .action_describe_network_insights_access_scopes_request import (
    ActionDescribeNetworkInsightsAccessScopesRequest,
    ActionDescribeNetworkInsightsAccessScopesRequestDict,
)
from .action_describe_network_insights_analyses_request import (
    ActionDescribeNetworkInsightsAnalysesRequest,
    ActionDescribeNetworkInsightsAnalysesRequestDict,
)
from .action_describe_network_insights_paths_request import (
    ActionDescribeNetworkInsightsPathsRequest,
    ActionDescribeNetworkInsightsPathsRequestDict,
)
from .action_describe_network_interface_attribute_request import (
    ActionDescribeNetworkInterfaceAttributeRequest,
    ActionDescribeNetworkInterfaceAttributeRequestDict,
)
from .action_describe_network_interface_permissions_request import (
    ActionDescribeNetworkInterfacePermissionsRequest,
    ActionDescribeNetworkInterfacePermissionsRequestDict,
)
from .action_describe_network_interfaces_request import (
    ActionDescribeNetworkInterfacesRequest,
    ActionDescribeNetworkInterfacesRequestDict,
)
from .action_describe_outpost_lags_request import ActionDescribeOutpostLagsRequest, ActionDescribeOutpostLagsRequestDict
from .action_describe_placement_groups_request import (
    ActionDescribePlacementGroupsRequest,
    ActionDescribePlacementGroupsRequestDict,
)
from .action_describe_prefix_lists_request import ActionDescribePrefixListsRequest, ActionDescribePrefixListsRequestDict
from .action_describe_principal_id_format_request import (
    ActionDescribePrincipalIdFormatRequest,
    ActionDescribePrincipalIdFormatRequestDict,
)
from .action_describe_public_ipv4_pools_request import (
    ActionDescribePublicIpv4PoolsRequest,
    ActionDescribePublicIpv4PoolsRequestDict,
)
from .action_describe_regions_request import ActionDescribeRegionsRequest, ActionDescribeRegionsRequestDict
from .action_describe_replace_root_volume_tasks_request import (
    ActionDescribeReplaceRootVolumeTasksRequest,
    ActionDescribeReplaceRootVolumeTasksRequestDict,
)
from .action_describe_reserved_instances_listings_request import (
    ActionDescribeReservedInstancesListingsRequest,
    ActionDescribeReservedInstancesListingsRequestDict,
)
from .action_describe_reserved_instances_modifications_request import (
    ActionDescribeReservedInstancesModificationsRequest,
    ActionDescribeReservedInstancesModificationsRequestDict,
)
from .action_describe_reserved_instances_offerings_request import (
    ActionDescribeReservedInstancesOfferingsRequest,
    ActionDescribeReservedInstancesOfferingsRequestDict,
)
from .action_describe_reserved_instances_request import (
    ActionDescribeReservedInstancesRequest,
    ActionDescribeReservedInstancesRequestDict,
)
from .action_describe_route_server_endpoints_request import (
    ActionDescribeRouteServerEndpointsRequest,
    ActionDescribeRouteServerEndpointsRequestDict,
)
from .action_describe_route_server_peers_request import (
    ActionDescribeRouteServerPeersRequest,
    ActionDescribeRouteServerPeersRequestDict,
)
from .action_describe_route_servers_request import (
    ActionDescribeRouteServersRequest,
    ActionDescribeRouteServersRequestDict,
)
from .action_describe_route_tables_request import ActionDescribeRouteTablesRequest, ActionDescribeRouteTablesRequestDict
from .action_describe_scheduled_instance_availability_request import (
    ActionDescribeScheduledInstanceAvailabilityRequest,
    ActionDescribeScheduledInstanceAvailabilityRequestDict,
)
from .action_describe_scheduled_instances_request import (
    ActionDescribeScheduledInstancesRequest,
    ActionDescribeScheduledInstancesRequestDict,
)
from .action_describe_secondary_interfaces_request import (
    ActionDescribeSecondaryInterfacesRequest,
    ActionDescribeSecondaryInterfacesRequestDict,
)
from .action_describe_secondary_networks_request import (
    ActionDescribeSecondaryNetworksRequest,
    ActionDescribeSecondaryNetworksRequestDict,
)
from .action_describe_secondary_subnets_request import (
    ActionDescribeSecondarySubnetsRequest,
    ActionDescribeSecondarySubnetsRequestDict,
)
from .action_describe_security_group_references_request import (
    ActionDescribeSecurityGroupReferencesRequest,
    ActionDescribeSecurityGroupReferencesRequestDict,
)
from .action_describe_security_group_rules_request import (
    ActionDescribeSecurityGroupRulesRequest,
    ActionDescribeSecurityGroupRulesRequestDict,
)
from .action_describe_security_group_vpc_associations_request import (
    ActionDescribeSecurityGroupVpcAssociationsRequest,
    ActionDescribeSecurityGroupVpcAssociationsRequestDict,
)
from .action_describe_security_groups_request import (
    ActionDescribeSecurityGroupsRequest,
    ActionDescribeSecurityGroupsRequestDict,
)
from .action_describe_service_link_virtual_interfaces_request import (
    ActionDescribeServiceLinkVirtualInterfacesRequest,
    ActionDescribeServiceLinkVirtualInterfacesRequestDict,
)
from .action_describe_snapshot_attribute_request import (
    ActionDescribeSnapshotAttributeRequest,
    ActionDescribeSnapshotAttributeRequestDict,
)
from .action_describe_snapshot_tier_status_request import (
    ActionDescribeSnapshotTierStatusRequest,
    ActionDescribeSnapshotTierStatusRequestDict,
)
from .action_describe_snapshots_request import ActionDescribeSnapshotsRequest, ActionDescribeSnapshotsRequestDict
from .action_describe_spot_datafeed_subscription_request import (
    ActionDescribeSpotDatafeedSubscriptionRequest,
    ActionDescribeSpotDatafeedSubscriptionRequestDict,
)
from .action_describe_spot_fleet_instances_request import (
    ActionDescribeSpotFleetInstancesRequest,
    ActionDescribeSpotFleetInstancesRequestDict,
)
from .action_describe_spot_fleet_request_history_request import (
    ActionDescribeSpotFleetRequestHistoryRequest,
    ActionDescribeSpotFleetRequestHistoryRequestDict,
)
from .action_describe_spot_fleet_requests_request import (
    ActionDescribeSpotFleetRequestsRequest,
    ActionDescribeSpotFleetRequestsRequestDict,
)
from .action_describe_spot_instance_requests_request import (
    ActionDescribeSpotInstanceRequestsRequest,
    ActionDescribeSpotInstanceRequestsRequestDict,
)
from .action_describe_spot_price_history_request import (
    ActionDescribeSpotPriceHistoryRequest,
    ActionDescribeSpotPriceHistoryRequestDict,
)
from .action_describe_stale_security_groups_request import (
    ActionDescribeStaleSecurityGroupsRequest,
    ActionDescribeStaleSecurityGroupsRequestDict,
)
from .action_describe_store_image_tasks_request import (
    ActionDescribeStoreImageTasksRequest,
    ActionDescribeStoreImageTasksRequestDict,
)
from .action_describe_subnets_request import ActionDescribeSubnetsRequest, ActionDescribeSubnetsRequestDict
from .action_describe_tags_request import ActionDescribeTagsRequest, ActionDescribeTagsRequestDict
from .action_describe_traffic_mirror_filter_rules_request import (
    ActionDescribeTrafficMirrorFilterRulesRequest,
    ActionDescribeTrafficMirrorFilterRulesRequestDict,
)
from .action_describe_traffic_mirror_filters_request import (
    ActionDescribeTrafficMirrorFiltersRequest,
    ActionDescribeTrafficMirrorFiltersRequestDict,
)
from .action_describe_traffic_mirror_sessions_request import (
    ActionDescribeTrafficMirrorSessionsRequest,
    ActionDescribeTrafficMirrorSessionsRequestDict,
)
from .action_describe_traffic_mirror_targets_request import (
    ActionDescribeTrafficMirrorTargetsRequest,
    ActionDescribeTrafficMirrorTargetsRequestDict,
)
from .action_describe_transit_gateway_attachments_request import (
    ActionDescribeTransitGatewayAttachmentsRequest,
    ActionDescribeTransitGatewayAttachmentsRequestDict,
)
from .action_describe_transit_gateway_connect_peers_request import (
    ActionDescribeTransitGatewayConnectPeersRequest,
    ActionDescribeTransitGatewayConnectPeersRequestDict,
)
from .action_describe_transit_gateway_connects_request import (
    ActionDescribeTransitGatewayConnectsRequest,
    ActionDescribeTransitGatewayConnectsRequestDict,
)
from .action_describe_transit_gateway_metering_policies_request import (
    ActionDescribeTransitGatewayMeteringPoliciesRequest,
    ActionDescribeTransitGatewayMeteringPoliciesRequestDict,
)
from .action_describe_transit_gateway_multicast_domains_request import (
    ActionDescribeTransitGatewayMulticastDomainsRequest,
    ActionDescribeTransitGatewayMulticastDomainsRequestDict,
)
from .action_describe_transit_gateway_peering_attachments_request import (
    ActionDescribeTransitGatewayPeeringAttachmentsRequest,
    ActionDescribeTransitGatewayPeeringAttachmentsRequestDict,
)
from .action_describe_transit_gateway_policy_tables_request import (
    ActionDescribeTransitGatewayPolicyTablesRequest,
    ActionDescribeTransitGatewayPolicyTablesRequestDict,
)
from .action_describe_transit_gateway_route_table_announcements_request import (
    ActionDescribeTransitGatewayRouteTableAnnouncementsRequest,
    ActionDescribeTransitGatewayRouteTableAnnouncementsRequestDict,
)
from .action_describe_transit_gateway_route_tables_request import (
    ActionDescribeTransitGatewayRouteTablesRequest,
    ActionDescribeTransitGatewayRouteTablesRequestDict,
)
from .action_describe_transit_gateway_vpc_attachments_request import (
    ActionDescribeTransitGatewayVpcAttachmentsRequest,
    ActionDescribeTransitGatewayVpcAttachmentsRequestDict,
)
from .action_describe_transit_gateways_request import (
    ActionDescribeTransitGatewaysRequest,
    ActionDescribeTransitGatewaysRequestDict,
)
from .action_describe_trunk_interface_associations_request import (
    ActionDescribeTrunkInterfaceAssociationsRequest,
    ActionDescribeTrunkInterfaceAssociationsRequestDict,
)
from .action_describe_verified_access_endpoints_request import (
    ActionDescribeVerifiedAccessEndpointsRequest,
    ActionDescribeVerifiedAccessEndpointsRequestDict,
)
from .action_describe_verified_access_groups_request import (
    ActionDescribeVerifiedAccessGroupsRequest,
    ActionDescribeVerifiedAccessGroupsRequestDict,
)
from .action_describe_verified_access_instance_logging_configurations_request import (
    ActionDescribeVerifiedAccessInstanceLoggingConfigurationsRequest,
    ActionDescribeVerifiedAccessInstanceLoggingConfigurationsRequestDict,
)
from .action_describe_verified_access_instances_request import (
    ActionDescribeVerifiedAccessInstancesRequest,
    ActionDescribeVerifiedAccessInstancesRequestDict,
)
from .action_describe_verified_access_trust_providers_request import (
    ActionDescribeVerifiedAccessTrustProvidersRequest,
    ActionDescribeVerifiedAccessTrustProvidersRequestDict,
)
from .action_describe_volume_attribute_request import (
    ActionDescribeVolumeAttributeRequest,
    ActionDescribeVolumeAttributeRequestDict,
)
from .action_describe_volume_status_request import (
    ActionDescribeVolumeStatusRequest,
    ActionDescribeVolumeStatusRequestDict,
)
from .action_describe_volumes_modifications_request import (
    ActionDescribeVolumesModificationsRequest,
    ActionDescribeVolumesModificationsRequestDict,
)
from .action_describe_volumes_request import ActionDescribeVolumesRequest, ActionDescribeVolumesRequestDict
from .action_describe_vpc_attribute_request import (
    ActionDescribeVpcAttributeRequest,
    ActionDescribeVpcAttributeRequestDict,
)
from .action_describe_vpc_block_public_access_exclusions_request import (
    ActionDescribeVpcBlockPublicAccessExclusionsRequest,
    ActionDescribeVpcBlockPublicAccessExclusionsRequestDict,
)
from .action_describe_vpc_block_public_access_options_request import (
    ActionDescribeVpcBlockPublicAccessOptionsRequest,
    ActionDescribeVpcBlockPublicAccessOptionsRequestDict,
)
from .action_describe_vpc_classic_link_dns_support_request import (
    ActionDescribeVpcClassicLinkDnsSupportRequest,
    ActionDescribeVpcClassicLinkDnsSupportRequestDict,
)
from .action_describe_vpc_classic_link_request import (
    ActionDescribeVpcClassicLinkRequest,
    ActionDescribeVpcClassicLinkRequestDict,
)
from .action_describe_vpc_encryption_controls_request import (
    ActionDescribeVpcEncryptionControlsRequest,
    ActionDescribeVpcEncryptionControlsRequestDict,
)
from .action_describe_vpc_endpoint_associations_request import (
    ActionDescribeVpcEndpointAssociationsRequest,
    ActionDescribeVpcEndpointAssociationsRequestDict,
)
from .action_describe_vpc_endpoint_connection_notifications_request import (
    ActionDescribeVpcEndpointConnectionNotificationsRequest,
    ActionDescribeVpcEndpointConnectionNotificationsRequestDict,
)
from .action_describe_vpc_endpoint_connections_request import (
    ActionDescribeVpcEndpointConnectionsRequest,
    ActionDescribeVpcEndpointConnectionsRequestDict,
)
from .action_describe_vpc_endpoint_service_configurations_request import (
    ActionDescribeVpcEndpointServiceConfigurationsRequest,
    ActionDescribeVpcEndpointServiceConfigurationsRequestDict,
)
from .action_describe_vpc_endpoint_service_permissions_request import (
    ActionDescribeVpcEndpointServicePermissionsRequest,
    ActionDescribeVpcEndpointServicePermissionsRequestDict,
)
from .action_describe_vpc_endpoint_services_request import (
    ActionDescribeVpcEndpointServicesRequest,
    ActionDescribeVpcEndpointServicesRequestDict,
)
from .action_describe_vpc_endpoints_request import (
    ActionDescribeVpcEndpointsRequest,
    ActionDescribeVpcEndpointsRequestDict,
)
from .action_describe_vpc_peering_connections_request import (
    ActionDescribeVpcPeeringConnectionsRequest,
    ActionDescribeVpcPeeringConnectionsRequestDict,
)
from .action_describe_vpcs_request import ActionDescribeVpcsRequest, ActionDescribeVpcsRequestDict
from .action_describe_vpn_concentrators_request import (
    ActionDescribeVpnConcentratorsRequest,
    ActionDescribeVpnConcentratorsRequestDict,
)
from .action_describe_vpn_connections_request import (
    ActionDescribeVpnConnectionsRequest,
    ActionDescribeVpnConnectionsRequestDict,
)
from .action_describe_vpn_gateways_request import ActionDescribeVpnGatewaysRequest, ActionDescribeVpnGatewaysRequestDict
from .action_detach_classic_link_vpc_request import (
    ActionDetachClassicLinkVpcRequest,
    ActionDetachClassicLinkVpcRequestDict,
)
from .action_detach_image_watermark_request import (
    ActionDetachImageWatermarkRequest,
    ActionDetachImageWatermarkRequestDict,
)
from .action_detach_internet_gateway_request import (
    ActionDetachInternetGatewayRequest,
    ActionDetachInternetGatewayRequestDict,
)
from .action_detach_network_interface_request import (
    ActionDetachNetworkInterfaceRequest,
    ActionDetachNetworkInterfaceRequestDict,
)
from .action_detach_verified_access_trust_provider_request import (
    ActionDetachVerifiedAccessTrustProviderRequest,
    ActionDetachVerifiedAccessTrustProviderRequestDict,
)
from .action_detach_volume_request import ActionDetachVolumeRequest, ActionDetachVolumeRequestDict
from .action_detach_vpn_gateway_request import ActionDetachVpnGatewayRequest, ActionDetachVpnGatewayRequestDict
from .action_disable_address_transfer_request import (
    ActionDisableAddressTransferRequest,
    ActionDisableAddressTransferRequestDict,
)
from .action_disable_allowed_images_settings_request import (
    ActionDisableAllowedImagesSettingsRequest,
    ActionDisableAllowedImagesSettingsRequestDict,
)
from .action_disable_application_status_check_suppression_request import (
    ActionDisableApplicationStatusCheckSuppressionRequest,
    ActionDisableApplicationStatusCheckSuppressionRequestDict,
)
from .action_disable_aws_network_performance_metric_subscription_request import (
    ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest,
    ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict,
)
from .action_disable_capacity_manager_request import (
    ActionDisableCapacityManagerRequest,
    ActionDisableCapacityManagerRequestDict,
)
from .action_disable_ebs_encryption_by_default_request import (
    ActionDisableEbsEncryptionByDefaultRequest,
    ActionDisableEbsEncryptionByDefaultRequestDict,
)
from .action_disable_fast_launch_request import ActionDisableFastLaunchRequest, ActionDisableFastLaunchRequestDict
from .action_disable_fast_snapshot_restores_request import (
    ActionDisableFastSnapshotRestoresRequest,
    ActionDisableFastSnapshotRestoresRequestDict,
)
from .action_disable_image_block_public_access_request import (
    ActionDisableImageBlockPublicAccessRequest,
    ActionDisableImageBlockPublicAccessRequestDict,
)
from .action_disable_image_deprecation_request import (
    ActionDisableImageDeprecationRequest,
    ActionDisableImageDeprecationRequestDict,
)
from .action_disable_image_deregistration_protection_request import (
    ActionDisableImageDeregistrationProtectionRequest,
    ActionDisableImageDeregistrationProtectionRequestDict,
)
from .action_disable_image_request import ActionDisableImageRequest, ActionDisableImageRequestDict
from .action_disable_instance_sql_ha_standby_detections_request import (
    ActionDisableInstanceSqlHaStandbyDetectionsRequest,
    ActionDisableInstanceSqlHaStandbyDetectionsRequestDict,
)
from .action_disable_ipam_organization_admin_account_request import (
    ActionDisableIpamOrganizationAdminAccountRequest,
    ActionDisableIpamOrganizationAdminAccountRequestDict,
)
from .action_disable_ipam_policy_request import ActionDisableIpamPolicyRequest, ActionDisableIpamPolicyRequestDict
from .action_disable_route_server_propagation_request import (
    ActionDisableRouteServerPropagationRequest,
    ActionDisableRouteServerPropagationRequestDict,
)
from .action_disable_serial_console_access_request import (
    ActionDisableSerialConsoleAccessRequest,
    ActionDisableSerialConsoleAccessRequestDict,
)
from .action_disable_snapshot_block_public_access_request import (
    ActionDisableSnapshotBlockPublicAccessRequest,
    ActionDisableSnapshotBlockPublicAccessRequestDict,
)
from .action_disable_transit_gateway_route_table_propagation_request import (
    ActionDisableTransitGatewayRouteTablePropagationRequest,
    ActionDisableTransitGatewayRouteTablePropagationRequestDict,
)
from .action_disable_vgw_route_propagation_request import (
    ActionDisableVgwRoutePropagationRequest,
    ActionDisableVgwRoutePropagationRequestDict,
)
from .action_disable_vpc_classic_link_dns_support_request import (
    ActionDisableVpcClassicLinkDnsSupportRequest,
    ActionDisableVpcClassicLinkDnsSupportRequestDict,
)
from .action_disable_vpc_classic_link_request import (
    ActionDisableVpcClassicLinkRequest,
    ActionDisableVpcClassicLinkRequestDict,
)
from .action_disassociate_address_request import ActionDisassociateAddressRequest, ActionDisassociateAddressRequestDict
from .action_disassociate_application_status_check_request import (
    ActionDisassociateApplicationStatusCheckRequest,
    ActionDisassociateApplicationStatusCheckRequestDict,
)
from .action_disassociate_capacity_reservation_billing_owner_request import (
    ActionDisassociateCapacityReservationBillingOwnerRequest,
    ActionDisassociateCapacityReservationBillingOwnerRequestDict,
)
from .action_disassociate_client_vpn_target_network_request import (
    ActionDisassociateClientVpnTargetNetworkRequest,
    ActionDisassociateClientVpnTargetNetworkRequestDict,
)
from .action_disassociate_enclave_certificate_iam_role_request import (
    ActionDisassociateEnclaveCertificateIamRoleRequest,
    ActionDisassociateEnclaveCertificateIamRoleRequestDict,
)
from .action_disassociate_iam_instance_profile_request import (
    ActionDisassociateIamInstanceProfileRequest,
    ActionDisassociateIamInstanceProfileRequestDict,
)
from .action_disassociate_instance_event_window_request import (
    ActionDisassociateInstanceEventWindowRequest,
    ActionDisassociateInstanceEventWindowRequestDict,
)
from .action_disassociate_ipam_byoasn_request import (
    ActionDisassociateIpamByoasnRequest,
    ActionDisassociateIpamByoasnRequestDict,
)
from .action_disassociate_ipam_resource_discovery_request import (
    ActionDisassociateIpamResourceDiscoveryRequest,
    ActionDisassociateIpamResourceDiscoveryRequestDict,
)
from .action_disassociate_nat_gateway_address_request import (
    ActionDisassociateNatGatewayAddressRequest,
    ActionDisassociateNatGatewayAddressRequestDict,
)
from .action_disassociate_route_server_request import (
    ActionDisassociateRouteServerRequest,
    ActionDisassociateRouteServerRequestDict,
)
from .action_disassociate_route_table_request import (
    ActionDisassociateRouteTableRequest,
    ActionDisassociateRouteTableRequestDict,
)
from .action_disassociate_security_group_vpc_request import (
    ActionDisassociateSecurityGroupVpcRequest,
    ActionDisassociateSecurityGroupVpcRequestDict,
)
from .action_disassociate_subnet_cidr_block_request import (
    ActionDisassociateSubnetCidrBlockRequest,
    ActionDisassociateSubnetCidrBlockRequestDict,
)
from .action_disassociate_transit_gateway_multicast_domain_request import (
    ActionDisassociateTransitGatewayMulticastDomainRequest,
    ActionDisassociateTransitGatewayMulticastDomainRequestDict,
)
from .action_disassociate_transit_gateway_policy_table_request import (
    ActionDisassociateTransitGatewayPolicyTableRequest,
    ActionDisassociateTransitGatewayPolicyTableRequestDict,
)
from .action_disassociate_transit_gateway_route_table_request import (
    ActionDisassociateTransitGatewayRouteTableRequest,
    ActionDisassociateTransitGatewayRouteTableRequestDict,
)
from .action_disassociate_trunk_interface_request import (
    ActionDisassociateTrunkInterfaceRequest,
    ActionDisassociateTrunkInterfaceRequestDict,
)
from .action_disassociate_vpc_cidr_block_request import (
    ActionDisassociateVpcCidrBlockRequest,
    ActionDisassociateVpcCidrBlockRequestDict,
)
from .action_enable_address_transfer_request import (
    ActionEnableAddressTransferRequest,
    ActionEnableAddressTransferRequestDict,
)
from .action_enable_allowed_images_settings_request import (
    ActionEnableAllowedImagesSettingsRequest,
    ActionEnableAllowedImagesSettingsRequestDict,
)
from .action_enable_application_status_check_suppression_request import (
    ActionEnableApplicationStatusCheckSuppressionRequest,
    ActionEnableApplicationStatusCheckSuppressionRequestDict,
)
from .action_enable_aws_network_performance_metric_subscription_request import (
    ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest,
    ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict,
)
from .action_enable_capacity_manager_request import (
    ActionEnableCapacityManagerRequest,
    ActionEnableCapacityManagerRequestDict,
)
from .action_enable_ebs_encryption_by_default_request import (
    ActionEnableEbsEncryptionByDefaultRequest,
    ActionEnableEbsEncryptionByDefaultRequestDict,
)
from .action_enable_fast_launch_request import ActionEnableFastLaunchRequest, ActionEnableFastLaunchRequestDict
from .action_enable_fast_snapshot_restores_request import (
    ActionEnableFastSnapshotRestoresRequest,
    ActionEnableFastSnapshotRestoresRequestDict,
)
from .action_enable_image_block_public_access_request import (
    ActionEnableImageBlockPublicAccessRequest,
    ActionEnableImageBlockPublicAccessRequestDict,
)
from .action_enable_image_deprecation_request import (
    ActionEnableImageDeprecationRequest,
    ActionEnableImageDeprecationRequestDict,
)
from .action_enable_image_deregistration_protection_request import (
    ActionEnableImageDeregistrationProtectionRequest,
    ActionEnableImageDeregistrationProtectionRequestDict,
)
from .action_enable_image_request import ActionEnableImageRequest, ActionEnableImageRequestDict
from .action_enable_instance_sql_ha_standby_detections_request import (
    ActionEnableInstanceSqlHaStandbyDetectionsRequest,
    ActionEnableInstanceSqlHaStandbyDetectionsRequestDict,
)
from .action_enable_ipam_internet_registry_association_request import (
    ActionEnableIpamInternetRegistryAssociationRequest,
    ActionEnableIpamInternetRegistryAssociationRequestDict,
)
from .action_enable_ipam_organization_admin_account_request import (
    ActionEnableIpamOrganizationAdminAccountRequest,
    ActionEnableIpamOrganizationAdminAccountRequestDict,
)
from .action_enable_ipam_policy_request import ActionEnableIpamPolicyRequest, ActionEnableIpamPolicyRequestDict
from .action_enable_reachability_analyzer_organization_sharing_request import (
    ActionEnableReachabilityAnalyzerOrganizationSharingRequest,
    ActionEnableReachabilityAnalyzerOrganizationSharingRequestDict,
)
from .action_enable_route_server_propagation_request import (
    ActionEnableRouteServerPropagationRequest,
    ActionEnableRouteServerPropagationRequestDict,
)
from .action_enable_serial_console_access_request import (
    ActionEnableSerialConsoleAccessRequest,
    ActionEnableSerialConsoleAccessRequestDict,
)
from .action_enable_snapshot_block_public_access_request import (
    ActionEnableSnapshotBlockPublicAccessRequest,
    ActionEnableSnapshotBlockPublicAccessRequestDict,
)
from .action_enable_transit_gateway_route_table_propagation_request import (
    ActionEnableTransitGatewayRouteTablePropagationRequest,
    ActionEnableTransitGatewayRouteTablePropagationRequestDict,
)
from .action_enable_vgw_route_propagation_request import (
    ActionEnableVgwRoutePropagationRequest,
    ActionEnableVgwRoutePropagationRequestDict,
)
from .action_enable_volume_io_request import ActionEnableVolumeIoRequest, ActionEnableVolumeIoRequestDict
from .action_enable_vpc_classic_link_dns_support_request import (
    ActionEnableVpcClassicLinkDnsSupportRequest,
    ActionEnableVpcClassicLinkDnsSupportRequestDict,
)
from .action_enable_vpc_classic_link_request import (
    ActionEnableVpcClassicLinkRequest,
    ActionEnableVpcClassicLinkRequestDict,
)
from .action_export_client_vpn_client_certificate_revocation_list_request import (
    ActionExportClientVpnClientCertificateRevocationListRequest,
    ActionExportClientVpnClientCertificateRevocationListRequestDict,
)
from .action_export_client_vpn_client_configuration_request import (
    ActionExportClientVpnClientConfigurationRequest,
    ActionExportClientVpnClientConfigurationRequestDict,
)
from .action_export_image_request import ActionExportImageRequest, ActionExportImageRequestDict
from .action_export_transit_gateway_routes_request import (
    ActionExportTransitGatewayRoutesRequest,
    ActionExportTransitGatewayRoutesRequestDict,
)
from .action_export_verified_access_instance_client_configuration_request import (
    ActionExportVerifiedAccessInstanceClientConfigurationRequest,
    ActionExportVerifiedAccessInstanceClientConfigurationRequestDict,
)
from .action_get_active_vpn_tunnel_status_request import (
    ActionGetActiveVpnTunnelStatusRequest,
    ActionGetActiveVpnTunnelStatusRequestDict,
)
from .action_get_allowed_images_settings_request import (
    ActionGetAllowedImagesSettingsRequest,
    ActionGetAllowedImagesSettingsRequestDict,
)
from .action_get_associated_enclave_certificate_iam_roles_request import (
    ActionGetAssociatedEnclaveCertificateIamRolesRequest,
    ActionGetAssociatedEnclaveCertificateIamRolesRequestDict,
)
from .action_get_associated_ipv6_pool_cidrs_request import (
    ActionGetAssociatedIpv6PoolCidrsRequest,
    ActionGetAssociatedIpv6PoolCidrsRequestDict,
)
from .action_get_aws_network_performance_data_request import (
    ActionGetAwsNetworkPerformanceDataRequest,
    ActionGetAwsNetworkPerformanceDataRequestDict,
)
from .action_get_capacity_manager_attributes_request import (
    ActionGetCapacityManagerAttributesRequest,
    ActionGetCapacityManagerAttributesRequestDict,
)
from .action_get_capacity_manager_metric_data_request import (
    ActionGetCapacityManagerMetricDataRequest,
    ActionGetCapacityManagerMetricDataRequestDict,
)
from .action_get_capacity_manager_metric_dimensions_request import (
    ActionGetCapacityManagerMetricDimensionsRequest,
    ActionGetCapacityManagerMetricDimensionsRequestDict,
)
from .action_get_capacity_manager_monitored_tag_keys_request import (
    ActionGetCapacityManagerMonitoredTagKeysRequest,
    ActionGetCapacityManagerMonitoredTagKeysRequestDict,
)
from .action_get_capacity_manager_supportability_scores_request import (
    ActionGetCapacityManagerSupportabilityScoresRequest,
    ActionGetCapacityManagerSupportabilityScoresRequestDict,
)
from .action_get_capacity_reservation_usage_request import (
    ActionGetCapacityReservationUsageRequest,
    ActionGetCapacityReservationUsageRequestDict,
)
from .action_get_client_vpn_endpoint_authorization_policy_request import (
    ActionGetClientVpnEndpointAuthorizationPolicyRequest,
    ActionGetClientVpnEndpointAuthorizationPolicyRequestDict,
)
from .action_get_coip_pool_usage_request import ActionGetCoipPoolUsageRequest, ActionGetCoipPoolUsageRequestDict
from .action_get_console_output_request import ActionGetConsoleOutputRequest, ActionGetConsoleOutputRequestDict
from .action_get_console_screenshot_request import (
    ActionGetConsoleScreenshotRequest,
    ActionGetConsoleScreenshotRequestDict,
)
from .action_get_declarative_policies_report_summary_request import (
    ActionGetDeclarativePoliciesReportSummaryRequest,
    ActionGetDeclarativePoliciesReportSummaryRequestDict,
)
from .action_get_default_credit_specification_request import (
    ActionGetDefaultCreditSpecificationRequest,
    ActionGetDefaultCreditSpecificationRequestDict,
)
from .action_get_ebs_default_kms_key_id_request import (
    ActionGetEbsDefaultKmsKeyIdRequest,
    ActionGetEbsDefaultKmsKeyIdRequestDict,
)
from .action_get_ebs_encryption_by_default_request import (
    ActionGetEbsEncryptionByDefaultRequest,
    ActionGetEbsEncryptionByDefaultRequestDict,
)
from .action_get_enabled_ipam_policy_request import (
    ActionGetEnabledIpamPolicyRequest,
    ActionGetEnabledIpamPolicyRequestDict,
)
from .action_get_flow_logs_integration_template_request import (
    ActionGetFlowLogsIntegrationTemplateRequest,
    ActionGetFlowLogsIntegrationTemplateRequestDict,
)
from .action_get_groups_for_capacity_reservation_request import (
    ActionGetGroupsForCapacityReservationRequest,
    ActionGetGroupsForCapacityReservationRequestDict,
)
from .action_get_host_reservation_purchase_preview_request import (
    ActionGetHostReservationPurchasePreviewRequest,
    ActionGetHostReservationPurchasePreviewRequestDict,
)
from .action_get_image_ancestry_request import ActionGetImageAncestryRequest, ActionGetImageAncestryRequestDict
from .action_get_image_block_public_access_state_request import (
    ActionGetImageBlockPublicAccessStateRequest,
    ActionGetImageBlockPublicAccessStateRequestDict,
)
from .action_get_image_findings_request import ActionGetImageFindingsRequest, ActionGetImageFindingsRequestDict
from .action_get_instance_metadata_defaults_request import (
    ActionGetInstanceMetadataDefaultsRequest,
    ActionGetInstanceMetadataDefaultsRequestDict,
)
from .action_get_instance_tpm_ek_pub_request import (
    ActionGetInstanceTpmEkPubRequest,
    ActionGetInstanceTpmEkPubRequestDict,
)
from .action_get_instance_types_from_instance_requirements_request import (
    ActionGetInstanceTypesFromInstanceRequirementsRequest,
    ActionGetInstanceTypesFromInstanceRequirementsRequestDict,
)
from .action_get_instance_uefi_data_request import (
    ActionGetInstanceUefiDataRequest,
    ActionGetInstanceUefiDataRequestDict,
)
from .action_get_ipam_address_history_request import (
    ActionGetIpamAddressHistoryRequest,
    ActionGetIpamAddressHistoryRequestDict,
)
from .action_get_ipam_discovered_accounts_request import (
    ActionGetIpamDiscoveredAccountsRequest,
    ActionGetIpamDiscoveredAccountsRequestDict,
)
from .action_get_ipam_discovered_public_addresses_request import (
    ActionGetIpamDiscoveredPublicAddressesRequest,
    ActionGetIpamDiscoveredPublicAddressesRequestDict,
)
from .action_get_ipam_discovered_resource_cidrs_request import (
    ActionGetIpamDiscoveredResourceCidrsRequest,
    ActionGetIpamDiscoveredResourceCidrsRequestDict,
)
from .action_get_ipam_discovered_routes_request import (
    ActionGetIpamDiscoveredRoutesRequest,
    ActionGetIpamDiscoveredRoutesRequestDict,
)
from .action_get_ipam_internet_registry_association_asns_request import (
    ActionGetIpamInternetRegistryAssociationAsnsRequest,
    ActionGetIpamInternetRegistryAssociationAsnsRequestDict,
)
from .action_get_ipam_internet_registry_association_cidrs_request import (
    ActionGetIpamInternetRegistryAssociationCidrsRequest,
    ActionGetIpamInternetRegistryAssociationCidrsRequestDict,
)
from .action_get_ipam_policy_allocation_rules_request import (
    ActionGetIpamPolicyAllocationRulesRequest,
    ActionGetIpamPolicyAllocationRulesRequestDict,
)
from .action_get_ipam_policy_organization_targets_request import (
    ActionGetIpamPolicyOrganizationTargetsRequest,
    ActionGetIpamPolicyOrganizationTargetsRequestDict,
)
from .action_get_ipam_pool_allocations_request import (
    ActionGetIpamPoolAllocationsRequest,
    ActionGetIpamPoolAllocationsRequestDict,
)
from .action_get_ipam_pool_cidrs_request import ActionGetIpamPoolCidrsRequest, ActionGetIpamPoolCidrsRequestDict
from .action_get_ipam_prefix_list_resolver_rules_request import (
    ActionGetIpamPrefixListResolverRulesRequest,
    ActionGetIpamPrefixListResolverRulesRequestDict,
)
from .action_get_ipam_prefix_list_resolver_version_entries_request import (
    ActionGetIpamPrefixListResolverVersionEntriesRequest,
    ActionGetIpamPrefixListResolverVersionEntriesRequestDict,
)
from .action_get_ipam_prefix_list_resolver_versions_request import (
    ActionGetIpamPrefixListResolverVersionsRequest,
    ActionGetIpamPrefixListResolverVersionsRequestDict,
)
from .action_get_ipam_resource_cidrs_request import (
    ActionGetIpamResourceCidrsRequest,
    ActionGetIpamResourceCidrsRequestDict,
)
from .action_get_ipam_route_origin_authorizations_request import (
    ActionGetIpamRouteOriginAuthorizationsRequest,
    ActionGetIpamRouteOriginAuthorizationsRequestDict,
)
from .action_get_ipam_route_protection_findings_request import (
    ActionGetIpamRouteProtectionFindingsRequest,
    ActionGetIpamRouteProtectionFindingsRequestDict,
)
from .action_get_ipam_routing_policy_registration_deltas_request import (
    ActionGetIpamRoutingPolicyRegistrationDeltasRequest,
    ActionGetIpamRoutingPolicyRegistrationDeltasRequestDict,
)
from .action_get_ipam_routing_policy_registrations_request import (
    ActionGetIpamRoutingPolicyRegistrationsRequest,
    ActionGetIpamRoutingPolicyRegistrationsRequestDict,
)
from .action_get_launch_template_data_request import (
    ActionGetLaunchTemplateDataRequest,
    ActionGetLaunchTemplateDataRequestDict,
)
from .action_get_managed_prefix_list_associations_request import (
    ActionGetManagedPrefixListAssociationsRequest,
    ActionGetManagedPrefixListAssociationsRequestDict,
)
from .action_get_managed_prefix_list_entries_request import (
    ActionGetManagedPrefixListEntriesRequest,
    ActionGetManagedPrefixListEntriesRequestDict,
)
from .action_get_managed_resource_visibility_request import (
    ActionGetManagedResourceVisibilityRequest,
    ActionGetManagedResourceVisibilityRequestDict,
)
from .action_get_network_insights_access_scope_analysis_findings_request import (
    ActionGetNetworkInsightsAccessScopeAnalysisFindingsRequest,
    ActionGetNetworkInsightsAccessScopeAnalysisFindingsRequestDict,
)
from .action_get_network_insights_access_scope_content_request import (
    ActionGetNetworkInsightsAccessScopeContentRequest,
    ActionGetNetworkInsightsAccessScopeContentRequestDict,
)
from .action_get_password_data_request import ActionGetPasswordDataRequest, ActionGetPasswordDataRequestDict
from .action_get_reserved_instances_exchange_quote_request import (
    ActionGetReservedInstancesExchangeQuoteRequest,
    ActionGetReservedInstancesExchangeQuoteRequestDict,
)
from .action_get_route_server_associations_request import (
    ActionGetRouteServerAssociationsRequest,
    ActionGetRouteServerAssociationsRequestDict,
)
from .action_get_route_server_propagations_request import (
    ActionGetRouteServerPropagationsRequest,
    ActionGetRouteServerPropagationsRequestDict,
)
from .action_get_route_server_routing_database_request import (
    ActionGetRouteServerRoutingDatabaseRequest,
    ActionGetRouteServerRoutingDatabaseRequestDict,
)
from .action_get_security_groups_for_vpc_request import (
    ActionGetSecurityGroupsForVpcRequest,
    ActionGetSecurityGroupsForVpcRequestDict,
)
from .action_get_serial_console_access_status_request import (
    ActionGetSerialConsoleAccessStatusRequest,
    ActionGetSerialConsoleAccessStatusRequestDict,
)
from .action_get_snapshot_block_public_access_state_request import (
    ActionGetSnapshotBlockPublicAccessStateRequest,
    ActionGetSnapshotBlockPublicAccessStateRequestDict,
)
from .action_get_spot_placement_scores_request import (
    ActionGetSpotPlacementScoresRequest,
    ActionGetSpotPlacementScoresRequestDict,
)
from .action_get_subnet_cidr_reservations_request import (
    ActionGetSubnetCidrReservationsRequest,
    ActionGetSubnetCidrReservationsRequestDict,
)
from .action_get_transit_gateway_attachment_nat_configuration_request import (
    ActionGetTransitGatewayAttachmentNatConfigurationRequest,
    ActionGetTransitGatewayAttachmentNatConfigurationRequestDict,
)
from .action_get_transit_gateway_attachment_propagations_request import (
    ActionGetTransitGatewayAttachmentPropagationsRequest,
    ActionGetTransitGatewayAttachmentPropagationsRequestDict,
)
from .action_get_transit_gateway_metering_policy_entries_request import (
    ActionGetTransitGatewayMeteringPolicyEntriesRequest,
    ActionGetTransitGatewayMeteringPolicyEntriesRequestDict,
)
from .action_get_transit_gateway_multicast_domain_associations_request import (
    ActionGetTransitGatewayMulticastDomainAssociationsRequest,
    ActionGetTransitGatewayMulticastDomainAssociationsRequestDict,
)
from .action_get_transit_gateway_policy_table_associations_request import (
    ActionGetTransitGatewayPolicyTableAssociationsRequest,
    ActionGetTransitGatewayPolicyTableAssociationsRequestDict,
)
from .action_get_transit_gateway_policy_table_entries_request import (
    ActionGetTransitGatewayPolicyTableEntriesRequest,
    ActionGetTransitGatewayPolicyTableEntriesRequestDict,
)
from .action_get_transit_gateway_prefix_list_references_request import (
    ActionGetTransitGatewayPrefixListReferencesRequest,
    ActionGetTransitGatewayPrefixListReferencesRequestDict,
)
from .action_get_transit_gateway_route_table_associations_request import (
    ActionGetTransitGatewayRouteTableAssociationsRequest,
    ActionGetTransitGatewayRouteTableAssociationsRequestDict,
)
from .action_get_transit_gateway_route_table_propagations_request import (
    ActionGetTransitGatewayRouteTablePropagationsRequest,
    ActionGetTransitGatewayRouteTablePropagationsRequestDict,
)
from .action_get_verified_access_endpoint_policy_request import (
    ActionGetVerifiedAccessEndpointPolicyRequest,
    ActionGetVerifiedAccessEndpointPolicyRequestDict,
)
from .action_get_verified_access_endpoint_targets_request import (
    ActionGetVerifiedAccessEndpointTargetsRequest,
    ActionGetVerifiedAccessEndpointTargetsRequestDict,
)
from .action_get_verified_access_group_policy_request import (
    ActionGetVerifiedAccessGroupPolicyRequest,
    ActionGetVerifiedAccessGroupPolicyRequestDict,
)
from .action_get_vpc_resources_blocking_encryption_enforcement_request import (
    ActionGetVpcResourcesBlockingEncryptionEnforcementRequest,
    ActionGetVpcResourcesBlockingEncryptionEnforcementRequestDict,
)
from .action_get_vpn_connection_device_sample_configuration_request import (
    ActionGetVpnConnectionDeviceSampleConfigurationRequest,
    ActionGetVpnConnectionDeviceSampleConfigurationRequestDict,
)
from .action_get_vpn_connection_device_types_request import (
    ActionGetVpnConnectionDeviceTypesRequest,
    ActionGetVpnConnectionDeviceTypesRequestDict,
)
from .action_get_vpn_tunnel_replacement_status_request import (
    ActionGetVpnTunnelReplacementStatusRequest,
    ActionGetVpnTunnelReplacementStatusRequestDict,
)
from .action_import_client_vpn_client_certificate_revocation_list_request import (
    ActionImportClientVpnClientCertificateRevocationListRequest,
    ActionImportClientVpnClientCertificateRevocationListRequestDict,
)
from .action_import_image_request import ActionImportImageRequest, ActionImportImageRequestDict
from .action_import_instance_request import ActionImportInstanceRequest, ActionImportInstanceRequestDict
from .action_import_key_pair_request import ActionImportKeyPairRequest, ActionImportKeyPairRequestDict
from .action_import_snapshot_request import ActionImportSnapshotRequest, ActionImportSnapshotRequestDict
from .action_import_volume_request import ActionImportVolumeRequest, ActionImportVolumeRequestDict
from .action_list_images_in_recycle_bin_request import (
    ActionListImagesInRecycleBinRequest,
    ActionListImagesInRecycleBinRequestDict,
)
from .action_list_snapshots_in_recycle_bin_request import (
    ActionListSnapshotsInRecycleBinRequest,
    ActionListSnapshotsInRecycleBinRequestDict,
)
from .action_list_volumes_in_recycle_bin_request import (
    ActionListVolumesInRecycleBinRequest,
    ActionListVolumesInRecycleBinRequestDict,
)
from .action_lock_snapshot_request import ActionLockSnapshotRequest, ActionLockSnapshotRequestDict
from .action_modify_account_vpc_encryption_control_request import (
    ActionModifyAccountVpcEncryptionControlRequest,
    ActionModifyAccountVpcEncryptionControlRequestDict,
)
from .action_modify_address_attribute_request import (
    ActionModifyAddressAttributeRequest,
    ActionModifyAddressAttributeRequestDict,
)
from .action_modify_application_status_check_request import (
    ActionModifyApplicationStatusCheckRequest,
    ActionModifyApplicationStatusCheckRequestDict,
)
from .action_modify_availability_zone_group_request import (
    ActionModifyAvailabilityZoneGroupRequest,
    ActionModifyAvailabilityZoneGroupRequestDict,
)
from .action_modify_capacity_reservation_fleet_request import (
    ActionModifyCapacityReservationFleetRequest,
    ActionModifyCapacityReservationFleetRequestDict,
)
from .action_modify_capacity_reservation_request import (
    ActionModifyCapacityReservationRequest,
    ActionModifyCapacityReservationRequestDict,
)
from .action_modify_client_vpn_endpoint_authorization_policy_request import (
    ActionModifyClientVpnEndpointAuthorizationPolicyRequest,
    ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict,
)
from .action_modify_client_vpn_endpoint_request import (
    ActionModifyClientVpnEndpointRequest,
    ActionModifyClientVpnEndpointRequestDict,
)
from .action_modify_default_credit_specification_request import (
    ActionModifyDefaultCreditSpecificationRequest,
    ActionModifyDefaultCreditSpecificationRequestDict,
)
from .action_modify_ebs_default_kms_key_id_request import (
    ActionModifyEbsDefaultKmsKeyIdRequest,
    ActionModifyEbsDefaultKmsKeyIdRequestDict,
)
from .action_modify_fleet_request import ActionModifyFleetRequest, ActionModifyFleetRequestDict
from .action_modify_fpga_image_attribute_request import (
    ActionModifyFpgaImageAttributeRequest,
    ActionModifyFpgaImageAttributeRequestDict,
)
from .action_modify_hosts_request import ActionModifyHostsRequest, ActionModifyHostsRequestDict
from .action_modify_id_format_request import ActionModifyIdFormatRequest, ActionModifyIdFormatRequestDict
from .action_modify_identity_id_format_request import (
    ActionModifyIdentityIdFormatRequest,
    ActionModifyIdentityIdFormatRequestDict,
)
from .action_modify_image_attribute_request import (
    ActionModifyImageAttributeRequest,
    ActionModifyImageAttributeRequestDict,
)
from .action_modify_instance_attribute_request import (
    ActionModifyInstanceAttributeRequest,
    ActionModifyInstanceAttributeRequestDict,
)
from .action_modify_instance_capacity_reservation_attributes_request import (
    ActionModifyInstanceCapacityReservationAttributesRequest,
    ActionModifyInstanceCapacityReservationAttributesRequestDict,
)
from .action_modify_instance_connect_endpoint_request import (
    ActionModifyInstanceConnectEndpointRequest,
    ActionModifyInstanceConnectEndpointRequestDict,
)
from .action_modify_instance_cpu_options_request import (
    ActionModifyInstanceCpuOptionsRequest,
    ActionModifyInstanceCpuOptionsRequestDict,
)
from .action_modify_instance_credit_specification_request import (
    ActionModifyInstanceCreditSpecificationRequest,
    ActionModifyInstanceCreditSpecificationRequestDict,
)
from .action_modify_instance_event_start_time_request import (
    ActionModifyInstanceEventStartTimeRequest,
    ActionModifyInstanceEventStartTimeRequestDict,
)
from .action_modify_instance_event_window_request import (
    ActionModifyInstanceEventWindowRequest,
    ActionModifyInstanceEventWindowRequestDict,
)
from .action_modify_instance_maintenance_options_request import (
    ActionModifyInstanceMaintenanceOptionsRequest,
    ActionModifyInstanceMaintenanceOptionsRequestDict,
)
from .action_modify_instance_metadata_defaults_request import (
    ActionModifyInstanceMetadataDefaultsRequest,
    ActionModifyInstanceMetadataDefaultsRequestDict,
)
from .action_modify_instance_metadata_options_request import (
    ActionModifyInstanceMetadataOptionsRequest,
    ActionModifyInstanceMetadataOptionsRequestDict,
)
from .action_modify_instance_network_performance_options_request import (
    ActionModifyInstanceNetworkPerformanceOptionsRequest,
    ActionModifyInstanceNetworkPerformanceOptionsRequestDict,
)
from .action_modify_instance_placement_request import (
    ActionModifyInstancePlacementRequest,
    ActionModifyInstancePlacementRequestDict,
)
from .action_modify_ipam_policy_allocation_rules_request import (
    ActionModifyIpamPolicyAllocationRulesRequest,
    ActionModifyIpamPolicyAllocationRulesRequestDict,
)
from .action_modify_ipam_pool_allocation_request import (
    ActionModifyIpamPoolAllocationRequest,
    ActionModifyIpamPoolAllocationRequestDict,
)
from .action_modify_ipam_pool_request import ActionModifyIpamPoolRequest, ActionModifyIpamPoolRequestDict
from .action_modify_ipam_prefix_list_resolver_request import (
    ActionModifyIpamPrefixListResolverRequest,
    ActionModifyIpamPrefixListResolverRequestDict,
)
from .action_modify_ipam_prefix_list_resolver_target_request import (
    ActionModifyIpamPrefixListResolverTargetRequest,
    ActionModifyIpamPrefixListResolverTargetRequestDict,
)
from .action_modify_ipam_request import ActionModifyIpamRequest, ActionModifyIpamRequestDict
from .action_modify_ipam_resource_cidr_request import (
    ActionModifyIpamResourceCidrRequest,
    ActionModifyIpamResourceCidrRequestDict,
)
from .action_modify_ipam_resource_discovery_request import (
    ActionModifyIpamResourceDiscoveryRequest,
    ActionModifyIpamResourceDiscoveryRequestDict,
)
from .action_modify_ipam_routing_policy_registration_request import (
    ActionModifyIpamRoutingPolicyRegistrationRequest,
    ActionModifyIpamRoutingPolicyRegistrationRequestDict,
)
from .action_modify_ipam_scope_request import ActionModifyIpamScopeRequest, ActionModifyIpamScopeRequestDict
from .action_modify_launch_template_request import (
    ActionModifyLaunchTemplateRequest,
    ActionModifyLaunchTemplateRequestDict,
)
from .action_modify_local_gateway_route_request import (
    ActionModifyLocalGatewayRouteRequest,
    ActionModifyLocalGatewayRouteRequestDict,
)
from .action_modify_managed_prefix_list_request import (
    ActionModifyManagedPrefixListRequest,
    ActionModifyManagedPrefixListRequestDict,
)
from .action_modify_managed_resource_visibility_request import (
    ActionModifyManagedResourceVisibilityRequest,
    ActionModifyManagedResourceVisibilityRequestDict,
)
from .action_modify_network_interface_attribute_request import (
    ActionModifyNetworkInterfaceAttributeRequest,
    ActionModifyNetworkInterfaceAttributeRequestDict,
)
from .action_modify_private_dns_name_options_request import (
    ActionModifyPrivateDnsNameOptionsRequest,
    ActionModifyPrivateDnsNameOptionsRequestDict,
)
from .action_modify_public_ip_dns_name_options_request import (
    ActionModifyPublicIpDnsNameOptionsRequest,
    ActionModifyPublicIpDnsNameOptionsRequestDict,
)
from .action_modify_reserved_instances_request import (
    ActionModifyReservedInstancesRequest,
    ActionModifyReservedInstancesRequestDict,
)
from .action_modify_route_server_request import ActionModifyRouteServerRequest, ActionModifyRouteServerRequestDict
from .action_modify_security_group_rules_request import (
    ActionModifySecurityGroupRulesRequest,
    ActionModifySecurityGroupRulesRequestDict,
)
from .action_modify_snapshot_attribute_request import (
    ActionModifySnapshotAttributeRequest,
    ActionModifySnapshotAttributeRequestDict,
)
from .action_modify_snapshot_tier_request import ActionModifySnapshotTierRequest, ActionModifySnapshotTierRequestDict
from .action_modify_spot_fleet_request_request import (
    ActionModifySpotFleetRequestRequest,
    ActionModifySpotFleetRequestRequestDict,
)
from .action_modify_subnet_attribute_request import (
    ActionModifySubnetAttributeRequest,
    ActionModifySubnetAttributeRequestDict,
)
from .action_modify_traffic_mirror_filter_network_services_request import (
    ActionModifyTrafficMirrorFilterNetworkServicesRequest,
    ActionModifyTrafficMirrorFilterNetworkServicesRequestDict,
)
from .action_modify_traffic_mirror_filter_rule_request import (
    ActionModifyTrafficMirrorFilterRuleRequest,
    ActionModifyTrafficMirrorFilterRuleRequestDict,
)
from .action_modify_traffic_mirror_session_request import (
    ActionModifyTrafficMirrorSessionRequest,
    ActionModifyTrafficMirrorSessionRequestDict,
)
from .action_modify_transit_gateway_attachment_nat_configuration_request import (
    ActionModifyTransitGatewayAttachmentNatConfigurationRequest,
    ActionModifyTransitGatewayAttachmentNatConfigurationRequestDict,
)
from .action_modify_transit_gateway_metering_policy_request import (
    ActionModifyTransitGatewayMeteringPolicyRequest,
    ActionModifyTransitGatewayMeteringPolicyRequestDict,
)
from .action_modify_transit_gateway_policy_table_entry_request import (
    ActionModifyTransitGatewayPolicyTableEntryRequest,
    ActionModifyTransitGatewayPolicyTableEntryRequestDict,
)
from .action_modify_transit_gateway_prefix_list_reference_request import (
    ActionModifyTransitGatewayPrefixListReferenceRequest,
    ActionModifyTransitGatewayPrefixListReferenceRequestDict,
)
from .action_modify_transit_gateway_request import (
    ActionModifyTransitGatewayRequest,
    ActionModifyTransitGatewayRequestDict,
)
from .action_modify_transit_gateway_vpc_attachment_request import (
    ActionModifyTransitGatewayVpcAttachmentRequest,
    ActionModifyTransitGatewayVpcAttachmentRequestDict,
)
from .action_modify_verified_access_endpoint_policy_request import (
    ActionModifyVerifiedAccessEndpointPolicyRequest,
    ActionModifyVerifiedAccessEndpointPolicyRequestDict,
)
from .action_modify_verified_access_endpoint_request import (
    ActionModifyVerifiedAccessEndpointRequest,
    ActionModifyVerifiedAccessEndpointRequestDict,
)
from .action_modify_verified_access_group_policy_request import (
    ActionModifyVerifiedAccessGroupPolicyRequest,
    ActionModifyVerifiedAccessGroupPolicyRequestDict,
)
from .action_modify_verified_access_group_request import (
    ActionModifyVerifiedAccessGroupRequest,
    ActionModifyVerifiedAccessGroupRequestDict,
)
from .action_modify_verified_access_instance_logging_configuration_request import (
    ActionModifyVerifiedAccessInstanceLoggingConfigurationRequest,
    ActionModifyVerifiedAccessInstanceLoggingConfigurationRequestDict,
)
from .action_modify_verified_access_instance_request import (
    ActionModifyVerifiedAccessInstanceRequest,
    ActionModifyVerifiedAccessInstanceRequestDict,
)
from .action_modify_verified_access_trust_provider_request import (
    ActionModifyVerifiedAccessTrustProviderRequest,
    ActionModifyVerifiedAccessTrustProviderRequestDict,
)
from .action_modify_volume_attribute_request import (
    ActionModifyVolumeAttributeRequest,
    ActionModifyVolumeAttributeRequestDict,
)
from .action_modify_volume_request import ActionModifyVolumeRequest, ActionModifyVolumeRequestDict
from .action_modify_vpc_attribute_request import ActionModifyVpcAttributeRequest, ActionModifyVpcAttributeRequestDict
from .action_modify_vpc_block_public_access_exclusion_request import (
    ActionModifyVpcBlockPublicAccessExclusionRequest,
    ActionModifyVpcBlockPublicAccessExclusionRequestDict,
)
from .action_modify_vpc_block_public_access_options_request import (
    ActionModifyVpcBlockPublicAccessOptionsRequest,
    ActionModifyVpcBlockPublicAccessOptionsRequestDict,
)
from .action_modify_vpc_encryption_control_request import (
    ActionModifyVpcEncryptionControlRequest,
    ActionModifyVpcEncryptionControlRequestDict,
)
from .action_modify_vpc_endpoint_connection_notification_request import (
    ActionModifyVpcEndpointConnectionNotificationRequest,
    ActionModifyVpcEndpointConnectionNotificationRequestDict,
)
from .action_modify_vpc_endpoint_payer_responsibility_request import (
    ActionModifyVpcEndpointPayerResponsibilityRequest,
    ActionModifyVpcEndpointPayerResponsibilityRequestDict,
)
from .action_modify_vpc_endpoint_request import ActionModifyVpcEndpointRequest, ActionModifyVpcEndpointRequestDict
from .action_modify_vpc_endpoint_service_configuration_request import (
    ActionModifyVpcEndpointServiceConfigurationRequest,
    ActionModifyVpcEndpointServiceConfigurationRequestDict,
)
from .action_modify_vpc_endpoint_service_payer_responsibility_request import (
    ActionModifyVpcEndpointServicePayerResponsibilityRequest,
    ActionModifyVpcEndpointServicePayerResponsibilityRequestDict,
)
from .action_modify_vpc_endpoint_service_permissions_request import (
    ActionModifyVpcEndpointServicePermissionsRequest,
    ActionModifyVpcEndpointServicePermissionsRequestDict,
)
from .action_modify_vpc_peering_connection_options_request import (
    ActionModifyVpcPeeringConnectionOptionsRequest,
    ActionModifyVpcPeeringConnectionOptionsRequestDict,
)
from .action_modify_vpc_tenancy_request import ActionModifyVpcTenancyRequest, ActionModifyVpcTenancyRequestDict
from .action_modify_vpn_connection_options_request import (
    ActionModifyVpnConnectionOptionsRequest,
    ActionModifyVpnConnectionOptionsRequestDict,
)
from .action_modify_vpn_connection_request import ActionModifyVpnConnectionRequest, ActionModifyVpnConnectionRequestDict
from .action_modify_vpn_tunnel_certificate_request import (
    ActionModifyVpnTunnelCertificateRequest,
    ActionModifyVpnTunnelCertificateRequestDict,
)
from .action_modify_vpn_tunnel_options_request import (
    ActionModifyVpnTunnelOptionsRequest,
    ActionModifyVpnTunnelOptionsRequestDict,
)
from .action_monitor_instances_request import ActionMonitorInstancesRequest, ActionMonitorInstancesRequestDict
from .action_move_address_to_vpc_request import ActionMoveAddressToVpcRequest, ActionMoveAddressToVpcRequestDict
from .action_move_byoip_cidr_to_ipam_request import (
    ActionMoveByoipCidrToIpamRequest,
    ActionMoveByoipCidrToIpamRequestDict,
)
from .action_move_capacity_reservation_instances_request import (
    ActionMoveCapacityReservationInstancesRequest,
    ActionMoveCapacityReservationInstancesRequestDict,
)
from .action_provision_byoip_cidr_request import ActionProvisionByoipCidrRequest, ActionProvisionByoipCidrRequestDict
from .action_provision_ipam_byoasn_request import ActionProvisionIpamByoasnRequest, ActionProvisionIpamByoasnRequestDict
from .action_provision_ipam_pool_cidr_request import (
    ActionProvisionIpamPoolCidrRequest,
    ActionProvisionIpamPoolCidrRequestDict,
)
from .action_provision_public_ipv4_pool_cidr_request import (
    ActionProvisionPublicIpv4PoolCidrRequest,
    ActionProvisionPublicIpv4PoolCidrRequestDict,
)
from .action_purchase_capacity_block_extension_request import (
    ActionPurchaseCapacityBlockExtensionRequest,
    ActionPurchaseCapacityBlockExtensionRequestDict,
)
from .action_purchase_capacity_block_request import (
    ActionPurchaseCapacityBlockRequest,
    ActionPurchaseCapacityBlockRequestDict,
)
from .action_purchase_host_reservation_request import (
    ActionPurchaseHostReservationRequest,
    ActionPurchaseHostReservationRequestDict,
)
from .action_purchase_reserved_instances_offering_request import (
    ActionPurchaseReservedInstancesOfferingRequest,
    ActionPurchaseReservedInstancesOfferingRequestDict,
)
from .action_purchase_scheduled_instances_request import (
    ActionPurchaseScheduledInstancesRequest,
    ActionPurchaseScheduledInstancesRequestDict,
)
from .action_reboot_instances_request import ActionRebootInstancesRequest, ActionRebootInstancesRequestDict
from .action_register_image_request import ActionRegisterImageRequest, ActionRegisterImageRequestDict
from .action_register_instance_event_notification_attributes_request import (
    ActionRegisterInstanceEventNotificationAttributesRequest,
    ActionRegisterInstanceEventNotificationAttributesRequestDict,
)
from .action_register_transit_gateway_multicast_group_members_request import (
    ActionRegisterTransitGatewayMulticastGroupMembersRequest,
    ActionRegisterTransitGatewayMulticastGroupMembersRequestDict,
)
from .action_register_transit_gateway_multicast_group_sources_request import (
    ActionRegisterTransitGatewayMulticastGroupSourcesRequest,
    ActionRegisterTransitGatewayMulticastGroupSourcesRequestDict,
)
from .action_reject_capacity_reservation_billing_ownership_request import (
    ActionRejectCapacityReservationBillingOwnershipRequest,
    ActionRejectCapacityReservationBillingOwnershipRequestDict,
)
from .action_reject_transit_gateway_client_vpn_attachment_request import (
    ActionRejectTransitGatewayClientVpnAttachmentRequest,
    ActionRejectTransitGatewayClientVpnAttachmentRequestDict,
)
from .action_reject_transit_gateway_multicast_domain_associations_request import (
    ActionRejectTransitGatewayMulticastDomainAssociationsRequest,
    ActionRejectTransitGatewayMulticastDomainAssociationsRequestDict,
)
from .action_reject_transit_gateway_peering_attachment_request import (
    ActionRejectTransitGatewayPeeringAttachmentRequest,
    ActionRejectTransitGatewayPeeringAttachmentRequestDict,
)
from .action_reject_transit_gateway_vpc_attachment_request import (
    ActionRejectTransitGatewayVpcAttachmentRequest,
    ActionRejectTransitGatewayVpcAttachmentRequestDict,
)
from .action_reject_vpc_endpoint_connections_request import (
    ActionRejectVpcEndpointConnectionsRequest,
    ActionRejectVpcEndpointConnectionsRequestDict,
)
from .action_reject_vpc_peering_connection_request import (
    ActionRejectVpcPeeringConnectionRequest,
    ActionRejectVpcPeeringConnectionRequestDict,
)
from .action_release_address_request import ActionReleaseAddressRequest, ActionReleaseAddressRequestDict
from .action_release_hosts_request import ActionReleaseHostsRequest, ActionReleaseHostsRequestDict
from .action_release_ipam_pool_allocation_request import (
    ActionReleaseIpamPoolAllocationRequest,
    ActionReleaseIpamPoolAllocationRequestDict,
)
from .action_replace_iam_instance_profile_association_request import (
    ActionReplaceIamInstanceProfileAssociationRequest,
    ActionReplaceIamInstanceProfileAssociationRequestDict,
)
from .action_replace_image_criteria_in_allowed_images_settings_request import (
    ActionReplaceImageCriteriaInAllowedImagesSettingsRequest,
    ActionReplaceImageCriteriaInAllowedImagesSettingsRequestDict,
)
from .action_replace_image_instance_type_specification_request import (
    ActionReplaceImageInstanceTypeSpecificationRequest,
    ActionReplaceImageInstanceTypeSpecificationRequestDict,
)
from .action_replace_network_acl_association_request import (
    ActionReplaceNetworkAclAssociationRequest,
    ActionReplaceNetworkAclAssociationRequestDict,
)
from .action_replace_network_acl_entry_request import (
    ActionReplaceNetworkAclEntryRequest,
    ActionReplaceNetworkAclEntryRequestDict,
)
from .action_replace_route_request import ActionReplaceRouteRequest, ActionReplaceRouteRequestDict
from .action_replace_route_table_association_request import (
    ActionReplaceRouteTableAssociationRequest,
    ActionReplaceRouteTableAssociationRequestDict,
)
from .action_replace_transit_gateway_route_request import (
    ActionReplaceTransitGatewayRouteRequest,
    ActionReplaceTransitGatewayRouteRequestDict,
)
from .action_replace_vpn_tunnel_request import ActionReplaceVpnTunnelRequest, ActionReplaceVpnTunnelRequestDict
from .action_report_instance_status_request import (
    ActionReportInstanceStatusRequest,
    ActionReportInstanceStatusRequestDict,
)
from .action_request_spot_fleet_request import ActionRequestSpotFleetRequest, ActionRequestSpotFleetRequestDict
from .action_request_spot_instances_request import (
    ActionRequestSpotInstancesRequest,
    ActionRequestSpotInstancesRequestDict,
)
from .action_request_spot_instances_request_amazon_elastic_compute_cloud_spot_instances_api import (
    ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi,
    ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict,
)
from .action_reset_address_attribute_request import (
    ActionResetAddressAttributeRequest,
    ActionResetAddressAttributeRequestDict,
)
from .action_reset_ebs_default_kms_key_id_request import (
    ActionResetEbsDefaultKmsKeyIdRequest,
    ActionResetEbsDefaultKmsKeyIdRequestDict,
)
from .action_reset_fpga_image_attribute_request import (
    ActionResetFpgaImageAttributeRequest,
    ActionResetFpgaImageAttributeRequestDict,
)
from .action_reset_image_attribute_request import ActionResetImageAttributeRequest, ActionResetImageAttributeRequestDict
from .action_reset_instance_attribute_request import (
    ActionResetInstanceAttributeRequest,
    ActionResetInstanceAttributeRequestDict,
)
from .action_reset_network_interface_attribute_request import (
    ActionResetNetworkInterfaceAttributeRequest,
    ActionResetNetworkInterfaceAttributeRequestDict,
)
from .action_reset_snapshot_attribute_request import (
    ActionResetSnapshotAttributeRequest,
    ActionResetSnapshotAttributeRequestDict,
)
from .action_restore_address_to_classic_request import (
    ActionRestoreAddressToClassicRequest,
    ActionRestoreAddressToClassicRequestDict,
)
from .action_restore_image_from_recycle_bin_request import (
    ActionRestoreImageFromRecycleBinRequest,
    ActionRestoreImageFromRecycleBinRequestDict,
)
from .action_restore_managed_prefix_list_version_request import (
    ActionRestoreManagedPrefixListVersionRequest,
    ActionRestoreManagedPrefixListVersionRequestDict,
)
from .action_restore_snapshot_from_recycle_bin_request import (
    ActionRestoreSnapshotFromRecycleBinRequest,
    ActionRestoreSnapshotFromRecycleBinRequestDict,
)
from .action_restore_snapshot_tier_request import ActionRestoreSnapshotTierRequest, ActionRestoreSnapshotTierRequestDict
from .action_restore_volume_from_recycle_bin_request import (
    ActionRestoreVolumeFromRecycleBinRequest,
    ActionRestoreVolumeFromRecycleBinRequestDict,
)
from .action_revoke_client_vpn_ingress_request import (
    ActionRevokeClientVpnIngressRequest,
    ActionRevokeClientVpnIngressRequestDict,
)
from .action_revoke_security_group_egress_request import (
    ActionRevokeSecurityGroupEgressRequest,
    ActionRevokeSecurityGroupEgressRequestDict,
)
from .action_revoke_security_group_ingress_request import (
    ActionRevokeSecurityGroupIngressRequest,
    ActionRevokeSecurityGroupIngressRequestDict,
)
from .action_run_instances_request import ActionRunInstancesRequest, ActionRunInstancesRequestDict
from .action_run_scheduled_instances_request import (
    ActionRunScheduledInstancesRequest,
    ActionRunScheduledInstancesRequestDict,
)
from .action_search_local_gateway_routes_request import (
    ActionSearchLocalGatewayRoutesRequest,
    ActionSearchLocalGatewayRoutesRequestDict,
)
from .action_search_transit_gateway_multicast_groups_request import (
    ActionSearchTransitGatewayMulticastGroupsRequest,
    ActionSearchTransitGatewayMulticastGroupsRequestDict,
)
from .action_search_transit_gateway_routes_request import (
    ActionSearchTransitGatewayRoutesRequest,
    ActionSearchTransitGatewayRoutesRequestDict,
)
from .action_send_diagnostic_interrupt_request import (
    ActionSendDiagnosticInterruptRequest,
    ActionSendDiagnosticInterruptRequestDict,
)
from .action_start_declarative_policies_report_request import (
    ActionStartDeclarativePoliciesReportRequest,
    ActionStartDeclarativePoliciesReportRequestDict,
)
from .action_start_instances_request import ActionStartInstancesRequest, ActionStartInstancesRequestDict
from .action_start_network_insights_access_scope_analysis_request import (
    ActionStartNetworkInsightsAccessScopeAnalysisRequest,
    ActionStartNetworkInsightsAccessScopeAnalysisRequestDict,
)
from .action_start_network_insights_analysis_request import (
    ActionStartNetworkInsightsAnalysisRequest,
    ActionStartNetworkInsightsAnalysisRequestDict,
)
from .action_start_vpc_endpoint_service_private_dns_verification_request import (
    ActionStartVpcEndpointServicePrivateDnsVerificationRequest,
    ActionStartVpcEndpointServicePrivateDnsVerificationRequestDict,
)
from .action_stop_instances_request import ActionStopInstancesRequest, ActionStopInstancesRequestDict
from .action_terminate_client_vpn_connections_request import (
    ActionTerminateClientVpnConnectionsRequest,
    ActionTerminateClientVpnConnectionsRequestDict,
)
from .action_terminate_instances_request import ActionTerminateInstancesRequest, ActionTerminateInstancesRequestDict
from .action_unassign_ipv6_addresses_request import (
    ActionUnassignIpv6AddressesRequest,
    ActionUnassignIpv6AddressesRequestDict,
)
from .action_unassign_private_ip_addresses_request import (
    ActionUnassignPrivateIpAddressesRequest,
    ActionUnassignPrivateIpAddressesRequestDict,
)
from .action_unassign_private_nat_gateway_address_request import (
    ActionUnassignPrivateNatGatewayAddressRequest,
    ActionUnassignPrivateNatGatewayAddressRequestDict,
)
from .action_unlock_snapshot_request import ActionUnlockSnapshotRequest, ActionUnlockSnapshotRequestDict
from .action_unmonitor_instances_request import ActionUnmonitorInstancesRequest, ActionUnmonitorInstancesRequestDict
from .action_update_capacity_manager_monitored_tag_keys_request import (
    ActionUpdateCapacityManagerMonitoredTagKeysRequest,
    ActionUpdateCapacityManagerMonitoredTagKeysRequestDict,
)
from .action_update_capacity_manager_organizations_access_request import (
    ActionUpdateCapacityManagerOrganizationsAccessRequest,
    ActionUpdateCapacityManagerOrganizationsAccessRequestDict,
)
from .action_update_interruptible_capacity_reservation_allocation_request import (
    ActionUpdateInterruptibleCapacityReservationAllocationRequest,
    ActionUpdateInterruptibleCapacityReservationAllocationRequestDict,
)
from .action_update_security_group_rule_descriptions_egress_request import (
    ActionUpdateSecurityGroupRuleDescriptionsEgressRequest,
    ActionUpdateSecurityGroupRuleDescriptionsEgressRequestDict,
)
from .action_update_security_group_rule_descriptions_ingress_request import (
    ActionUpdateSecurityGroupRuleDescriptionsIngressRequest,
    ActionUpdateSecurityGroupRuleDescriptionsIngressRequestDict,
)
from .action_validate_security_group_quotas_for_interface_request import (
    ActionValidateSecurityGroupQuotasForInterfaceRequest,
    ActionValidateSecurityGroupQuotasForInterfaceRequestDict,
)
from .action_withdraw_byoip_cidr_request import ActionWithdrawByoipCidrRequest, ActionWithdrawByoipCidrRequestDict
from .active_instance import ActiveInstance, ActiveInstanceDict
from .active_vpn_tunnel_status import ActiveVpnTunnelStatus, ActiveVpnTunnelStatusDict
from .add_ipam_operating_region import AddIpamOperatingRegion, AddIpamOperatingRegionDict
from .add_ipam_organizational_unit_exclusion import (
    AddIpamOrganizationalUnitExclusion,
    AddIpamOrganizationalUnitExclusionDict,
)
from .add_prefix_list_entry import AddPrefixListEntry, AddPrefixListEntryDict
from .added_principal import AddedPrincipal, AddedPrincipalDict
from .additional_detail import AdditionalDetail, AdditionalDetailDict
from .address import Address, AddressDict
from .address_attribute import AddressAttribute, AddressAttributeDict
from .address_transfer import AddressTransfer, AddressTransferDict
from .advertise_byoip_cidr_request import AdvertiseByoipCidrRequest, AdvertiseByoipCidrRequestDict
from .advertise_byoip_cidr_result import AdvertiseByoipCidrResult, AdvertiseByoipCidrResultDict
from .allocate_address_request import AllocateAddressRequest, AllocateAddressRequestDict
from .allocate_address_result import AllocateAddressResult, AllocateAddressResultDict
from .allocate_hosts_request import AllocateHostsRequest, AllocateHostsRequestDict
from .allocate_hosts_result import AllocateHostsResult, AllocateHostsResultDict
from .allocate_ipam_pool_cidr_request import AllocateIpamPoolCidrRequest, AllocateIpamPoolCidrRequestDict
from .allocate_ipam_pool_cidr_result import AllocateIpamPoolCidrResult, AllocateIpamPoolCidrResultDict
from .allowed_principal import AllowedPrincipal, AllowedPrincipalDict
from .alternate_path_hint import AlternatePathHint, AlternatePathHintDict
from .analysis_acl_rule import AnalysisAclRule, AnalysisAclRuleDict
from .analysis_component import AnalysisComponent, AnalysisComponentDict
from .analysis_load_balancer_listener import AnalysisLoadBalancerListener, AnalysisLoadBalancerListenerDict
from .analysis_load_balancer_target import AnalysisLoadBalancerTarget, AnalysisLoadBalancerTargetDict
from .analysis_packet_header import AnalysisPacketHeader, AnalysisPacketHeaderDict
from .analysis_route_table_route import AnalysisRouteTableRoute, AnalysisRouteTableRouteDict
from .analysis_security_group_rule import AnalysisSecurityGroupRule, AnalysisSecurityGroupRuleDict
from .analysis_transit_gateway_policy_table_entry import (
    AnalysisTransitGatewayPolicyTableEntry,
    AnalysisTransitGatewayPolicyTableEntryDict,
)
from .application_status import ApplicationStatus, ApplicationStatusDict
from .application_status_check_association_object import (
    ApplicationStatusCheckAssociationObject,
    ApplicationStatusCheckAssociationObjectDict,
)
from .application_status_check_response_object import (
    ApplicationStatusCheckResponseObject,
    ApplicationStatusCheckResponseObjectDict,
)
from .application_status_detail import ApplicationStatusDetail, ApplicationStatusDetailDict
from .application_status_reason import ApplicationStatusReason, ApplicationStatusReasonDict
from .application_status_summary import ApplicationStatusSummary, ApplicationStatusSummaryDict
from .application_status_summary_amazon_elastic_compute_cloud_operations_api import (
    ApplicationStatusSummaryAmazonElasticComputeCloudOperationsApi,
    ApplicationStatusSummaryAmazonElasticComputeCloudOperationsApiDict,
)
from .application_statuses_response_type import ApplicationStatusesResponseType, ApplicationStatusesResponseTypeDict
from .apply_security_groups_to_client_vpn_target_network_request import (
    ApplySecurityGroupsToClientVpnTargetNetworkRequest,
    ApplySecurityGroupsToClientVpnTargetNetworkRequestDict,
)
from .apply_security_groups_to_client_vpn_target_network_result import (
    ApplySecurityGroupsToClientVpnTargetNetworkResult,
    ApplySecurityGroupsToClientVpnTargetNetworkResultDict,
)
from .asn_association import AsnAssociation, AsnAssociationDict
from .asn_association_amazon_elastic_compute_cloud_operations_api import (
    AsnAssociationAmazonElasticComputeCloudOperationsApi,
    AsnAssociationAmazonElasticComputeCloudOperationsApiDict,
)
from .asn_authorization_context import AsnAuthorizationContext, AsnAuthorizationContextDict
from .assign_ipv6_addresses_request import AssignIpv6AddressesRequest, AssignIpv6AddressesRequestDict
from .assign_ipv6_addresses_result import AssignIpv6AddressesResult, AssignIpv6AddressesResultDict
from .assign_private_ip_addresses_request import AssignPrivateIpAddressesRequest, AssignPrivateIpAddressesRequestDict
from .assign_private_ip_addresses_result import AssignPrivateIpAddressesResult, AssignPrivateIpAddressesResultDict
from .assign_private_nat_gateway_address_request import (
    AssignPrivateNatGatewayAddressRequest,
    AssignPrivateNatGatewayAddressRequestDict,
)
from .assign_private_nat_gateway_address_result import (
    AssignPrivateNatGatewayAddressResult,
    AssignPrivateNatGatewayAddressResultDict,
)
from .assigned_private_ip_address import AssignedPrivateIpAddress, AssignedPrivateIpAddressDict
from .associate_address_request import AssociateAddressRequest, AssociateAddressRequestDict
from .associate_address_result import AssociateAddressResult, AssociateAddressResultDict
from .associate_application_status_check_request import (
    AssociateApplicationStatusCheckRequest,
    AssociateApplicationStatusCheckRequestDict,
)
from .associate_application_status_check_result import (
    AssociateApplicationStatusCheckResult,
    AssociateApplicationStatusCheckResultDict,
)
from .associate_capacity_reservation_billing_owner_request import (
    AssociateCapacityReservationBillingOwnerRequest,
    AssociateCapacityReservationBillingOwnerRequestDict,
)
from .associate_capacity_reservation_billing_owner_result import (
    AssociateCapacityReservationBillingOwnerResult,
    AssociateCapacityReservationBillingOwnerResultDict,
)
from .associate_client_vpn_target_network_request import (
    AssociateClientVpnTargetNetworkRequest,
    AssociateClientVpnTargetNetworkRequestDict,
)
from .associate_client_vpn_target_network_result import (
    AssociateClientVpnTargetNetworkResult,
    AssociateClientVpnTargetNetworkResultDict,
)
from .associate_dhcp_options_request import AssociateDhcpOptionsRequest, AssociateDhcpOptionsRequestDict
from .associate_enclave_certificate_iam_role_request import (
    AssociateEnclaveCertificateIamRoleRequest,
    AssociateEnclaveCertificateIamRoleRequestDict,
)
from .associate_enclave_certificate_iam_role_result import (
    AssociateEnclaveCertificateIamRoleResult,
    AssociateEnclaveCertificateIamRoleResultDict,
)
from .associate_iam_instance_profile_request import (
    AssociateIamInstanceProfileRequest,
    AssociateIamInstanceProfileRequestDict,
)
from .associate_iam_instance_profile_result import (
    AssociateIamInstanceProfileResult,
    AssociateIamInstanceProfileResultDict,
)
from .associate_instance_event_window_request import (
    AssociateInstanceEventWindowRequest,
    AssociateInstanceEventWindowRequestDict,
)
from .associate_instance_event_window_result import (
    AssociateInstanceEventWindowResult,
    AssociateInstanceEventWindowResultDict,
)
from .associate_ipam_byoasn_request import AssociateIpamByoasnRequest, AssociateIpamByoasnRequestDict
from .associate_ipam_byoasn_result import AssociateIpamByoasnResult, AssociateIpamByoasnResultDict
from .associate_ipam_resource_discovery_request import (
    AssociateIpamResourceDiscoveryRequest,
    AssociateIpamResourceDiscoveryRequestDict,
)
from .associate_ipam_resource_discovery_result import (
    AssociateIpamResourceDiscoveryResult,
    AssociateIpamResourceDiscoveryResultDict,
)
from .associate_nat_gateway_address_request import (
    AssociateNatGatewayAddressRequest,
    AssociateNatGatewayAddressRequestDict,
)
from .associate_nat_gateway_address_result import AssociateNatGatewayAddressResult, AssociateNatGatewayAddressResultDict
from .associate_route_server_request import AssociateRouteServerRequest, AssociateRouteServerRequestDict
from .associate_route_server_result import AssociateRouteServerResult, AssociateRouteServerResultDict
from .associate_route_table_request import AssociateRouteTableRequest, AssociateRouteTableRequestDict
from .associate_route_table_result import AssociateRouteTableResult, AssociateRouteTableResultDict
from .associate_security_group_vpc_request import AssociateSecurityGroupVpcRequest, AssociateSecurityGroupVpcRequestDict
from .associate_security_group_vpc_result import AssociateSecurityGroupVpcResult, AssociateSecurityGroupVpcResultDict
from .associate_subnet_cidr_block_request import AssociateSubnetCidrBlockRequest, AssociateSubnetCidrBlockRequestDict
from .associate_subnet_cidr_block_result import AssociateSubnetCidrBlockResult, AssociateSubnetCidrBlockResultDict
from .associate_transit_gateway_multicast_domain_request import (
    AssociateTransitGatewayMulticastDomainRequest,
    AssociateTransitGatewayMulticastDomainRequestDict,
)
from .associate_transit_gateway_multicast_domain_result import (
    AssociateTransitGatewayMulticastDomainResult,
    AssociateTransitGatewayMulticastDomainResultDict,
)
from .associate_transit_gateway_policy_table_request import (
    AssociateTransitGatewayPolicyTableRequest,
    AssociateTransitGatewayPolicyTableRequestDict,
)
from .associate_transit_gateway_policy_table_result import (
    AssociateTransitGatewayPolicyTableResult,
    AssociateTransitGatewayPolicyTableResultDict,
)
from .associate_transit_gateway_route_table_request import (
    AssociateTransitGatewayRouteTableRequest,
    AssociateTransitGatewayRouteTableRequestDict,
)
from .associate_transit_gateway_route_table_result import (
    AssociateTransitGatewayRouteTableResult,
    AssociateTransitGatewayRouteTableResultDict,
)
from .associate_trunk_interface_request import AssociateTrunkInterfaceRequest, AssociateTrunkInterfaceRequestDict
from .associate_trunk_interface_result import AssociateTrunkInterfaceResult, AssociateTrunkInterfaceResultDict
from .associate_vpc_cidr_block_request import AssociateVpcCidrBlockRequest, AssociateVpcCidrBlockRequestDict
from .associate_vpc_cidr_block_result import AssociateVpcCidrBlockResult, AssociateVpcCidrBlockResultDict
from .associated_role import AssociatedRole, AssociatedRoleDict
from .associated_target_network import AssociatedTargetNetwork, AssociatedTargetNetworkDict
from .association_status import AssociationStatus, AssociationStatusDict
from .athena_integration import AthenaIntegration, AthenaIntegrationDict
from .attach_classic_link_vpc_request import AttachClassicLinkVpcRequest, AttachClassicLinkVpcRequestDict
from .attach_classic_link_vpc_result import AttachClassicLinkVpcResult, AttachClassicLinkVpcResultDict
from .attach_image_watermark_request import AttachImageWatermarkRequest, AttachImageWatermarkRequestDict
from .attach_image_watermark_result import AttachImageWatermarkResult, AttachImageWatermarkResultDict
from .attach_internet_gateway_request import AttachInternetGatewayRequest, AttachInternetGatewayRequestDict
from .attach_network_interface_request import AttachNetworkInterfaceRequest, AttachNetworkInterfaceRequestDict
from .attach_network_interface_result import AttachNetworkInterfaceResult, AttachNetworkInterfaceResultDict
from .attach_verified_access_trust_provider_request import (
    AttachVerifiedAccessTrustProviderRequest,
    AttachVerifiedAccessTrustProviderRequestDict,
)
from .attach_verified_access_trust_provider_result import (
    AttachVerifiedAccessTrustProviderResult,
    AttachVerifiedAccessTrustProviderResultDict,
)
from .attach_volume_request import AttachVolumeRequest, AttachVolumeRequestDict
from .attach_vpn_gateway_request import AttachVpnGatewayRequest, AttachVpnGatewayRequestDict
from .attach_vpn_gateway_result import AttachVpnGatewayResult, AttachVpnGatewayResultDict
from .attachment_ena_srd_specification import AttachmentEnaSrdSpecification, AttachmentEnaSrdSpecificationDict
from .attachment_ena_srd_udp_specification import AttachmentEnaSrdUdpSpecification, AttachmentEnaSrdUdpSpecificationDict
from .attribute_boolean_value import AttributeBooleanValue, AttributeBooleanValueDict
from .attribute_summary import AttributeSummary, AttributeSummaryDict
from .attribute_value import AttributeValue, AttributeValueDict
from .auth_exception import AuthException, AuthExceptionDict
from .auth_exception_error import AuthExceptionError, AuthExceptionErrorDict
from .authorization_rule import AuthorizationRule, AuthorizationRuleDict
from .authorize_client_vpn_ingress_request import AuthorizeClientVpnIngressRequest, AuthorizeClientVpnIngressRequestDict
from .authorize_client_vpn_ingress_result import AuthorizeClientVpnIngressResult, AuthorizeClientVpnIngressResultDict
from .authorize_security_group_egress_request import (
    AuthorizeSecurityGroupEgressRequest,
    AuthorizeSecurityGroupEgressRequestDict,
)
from .authorize_security_group_egress_result import (
    AuthorizeSecurityGroupEgressResult,
    AuthorizeSecurityGroupEgressResultDict,
)
from .authorize_security_group_ingress_request import (
    AuthorizeSecurityGroupIngressRequest,
    AuthorizeSecurityGroupIngressRequestDict,
)
from .authorize_security_group_ingress_result import (
    AuthorizeSecurityGroupIngressResult,
    AuthorizeSecurityGroupIngressResultDict,
)
from .availability_zone import AvailabilityZone, AvailabilityZoneDict
from .availability_zone_address import AvailabilityZoneAddress, AvailabilityZoneAddressDict
from .availability_zone_geography import AvailabilityZoneGeography, AvailabilityZoneGeographyDict
from .availability_zone_message import AvailabilityZoneMessage, AvailabilityZoneMessageDict
from .availability_zone_sub_geography import AvailabilityZoneSubGeography, AvailabilityZoneSubGeographyDict
from .available_capacity import AvailableCapacity, AvailableCapacityDict
from .baseline_ebs_bandwidth_mbps import BaselineEbsBandwidthMbps, BaselineEbsBandwidthMbpsDict
from .baseline_ebs_bandwidth_mbps_request import BaselineEbsBandwidthMbpsRequest, BaselineEbsBandwidthMbpsRequestDict
from .baseline_performance_factors import BaselinePerformanceFactors, BaselinePerformanceFactorsDict
from .baseline_performance_factors_request import (
    BaselinePerformanceFactorsRequest,
    BaselinePerformanceFactorsRequestDict,
)
from .batch_modify_ipam_routing_policy_registrations_request import (
    BatchModifyIpamRoutingPolicyRegistrationsRequest,
    BatchModifyIpamRoutingPolicyRegistrationsRequestDict,
)
from .batch_modify_ipam_routing_policy_registrations_result import (
    BatchModifyIpamRoutingPolicyRegistrationsResult,
    BatchModifyIpamRoutingPolicyRegistrationsResultDict,
)
from .block_device_mapping import BlockDeviceMapping, BlockDeviceMappingDict
from .block_device_mapping_response import BlockDeviceMappingResponse, BlockDeviceMappingResponseDict
from .block_public_access_states import BlockPublicAccessStates, BlockPublicAccessStatesDict
from .bundle_instance_request import BundleInstanceRequest, BundleInstanceRequestDict
from .bundle_instance_result import BundleInstanceResult, BundleInstanceResultDict
from .bundle_task import BundleTask, BundleTaskDict
from .bundle_task_error import BundleTaskError, BundleTaskErrorDict
from .byoasn import Byoasn, ByoasnDict
from .byoip_cidr import ByoipCidr, ByoipCidrDict
from .cancel_bundle_task_request import CancelBundleTaskRequest, CancelBundleTaskRequestDict
from .cancel_bundle_task_result import CancelBundleTaskResult, CancelBundleTaskResultDict
from .cancel_capacity_reservation_fleet_error import (
    CancelCapacityReservationFleetError,
    CancelCapacityReservationFleetErrorDict,
)
from .cancel_capacity_reservation_fleets_request import (
    CancelCapacityReservationFleetsRequest,
    CancelCapacityReservationFleetsRequestDict,
)
from .cancel_capacity_reservation_fleets_result import (
    CancelCapacityReservationFleetsResult,
    CancelCapacityReservationFleetsResultDict,
)
from .cancel_capacity_reservation_request import CancelCapacityReservationRequest, CancelCapacityReservationRequestDict
from .cancel_capacity_reservation_result import CancelCapacityReservationResult, CancelCapacityReservationResultDict
from .cancel_conversion_request import CancelConversionRequest, CancelConversionRequestDict
from .cancel_declarative_policies_report_request import (
    CancelDeclarativePoliciesReportRequest,
    CancelDeclarativePoliciesReportRequestDict,
)
from .cancel_declarative_policies_report_result import (
    CancelDeclarativePoliciesReportResult,
    CancelDeclarativePoliciesReportResultDict,
)
from .cancel_export_task_request import CancelExportTaskRequest, CancelExportTaskRequestDict
from .cancel_image_launch_permission_request import (
    CancelImageLaunchPermissionRequest,
    CancelImageLaunchPermissionRequestDict,
)
from .cancel_image_launch_permission_result import (
    CancelImageLaunchPermissionResult,
    CancelImageLaunchPermissionResultDict,
)
from .cancel_import_task_request import CancelImportTaskRequest, CancelImportTaskRequestDict
from .cancel_import_task_result import CancelImportTaskResult, CancelImportTaskResultDict
from .cancel_reserved_instances_listing_request import (
    CancelReservedInstancesListingRequest,
    CancelReservedInstancesListingRequestDict,
)
from .cancel_reserved_instances_listing_result import (
    CancelReservedInstancesListingResult,
    CancelReservedInstancesListingResultDict,
)
from .cancel_spot_fleet_requests_error import CancelSpotFleetRequestsError, CancelSpotFleetRequestsErrorDict
from .cancel_spot_fleet_requests_error_item import (
    CancelSpotFleetRequestsErrorItem,
    CancelSpotFleetRequestsErrorItemDict,
)
from .cancel_spot_fleet_requests_request import CancelSpotFleetRequestsRequest, CancelSpotFleetRequestsRequestDict
from .cancel_spot_fleet_requests_response import CancelSpotFleetRequestsResponse, CancelSpotFleetRequestsResponseDict
from .cancel_spot_fleet_requests_success_item import (
    CancelSpotFleetRequestsSuccessItem,
    CancelSpotFleetRequestsSuccessItemDict,
)
from .cancel_spot_instance_requests_request import (
    CancelSpotInstanceRequestsRequest,
    CancelSpotInstanceRequestsRequestDict,
)
from .cancel_spot_instance_requests_result import CancelSpotInstanceRequestsResult, CancelSpotInstanceRequestsResultDict
from .cancellation_terms import CancellationTerms, CancellationTermsDict
from .cancelled_spot_instance_request import CancelledSpotInstanceRequest, CancelledSpotInstanceRequestDict
from .capacity_allocation import CapacityAllocation, CapacityAllocationDict
from .capacity_allocation_metadata_entry import CapacityAllocationMetadataEntry, CapacityAllocationMetadataEntryDict
from .capacity_block import CapacityBlock, CapacityBlockDict
from .capacity_block_extension import CapacityBlockExtension, CapacityBlockExtensionDict
from .capacity_block_extension_offering import CapacityBlockExtensionOffering, CapacityBlockExtensionOfferingDict
from .capacity_block_offering import CapacityBlockOffering, CapacityBlockOfferingDict
from .capacity_block_status import CapacityBlockStatus, CapacityBlockStatusDict
from .capacity_manager_condition import CapacityManagerCondition, CapacityManagerConditionDict
from .capacity_manager_data_export_response import (
    CapacityManagerDataExportResponse,
    CapacityManagerDataExportResponseDict,
)
from .capacity_manager_dimension import CapacityManagerDimension, CapacityManagerDimensionDict
from .capacity_manager_monitored_tag_key import CapacityManagerMonitoredTagKey, CapacityManagerMonitoredTagKeyDict
from .capacity_manager_supportability_score import (
    CapacityManagerSupportabilityScore,
    CapacityManagerSupportabilityScoreDict,
)
from .capacity_manager_tag_dimension import CapacityManagerTagDimension, CapacityManagerTagDimensionDict
from .capacity_reservation import CapacityReservation, CapacityReservationDict
from .capacity_reservation_adjustment_details import (
    CapacityReservationAdjustmentDetails,
    CapacityReservationAdjustmentDetailsDict,
)
from .capacity_reservation_amazon_elastic_compute_cloud_operations_api import (
    CapacityReservationAmazonElasticComputeCloudOperationsApi,
    CapacityReservationAmazonElasticComputeCloudOperationsApiDict,
)
from .capacity_reservation_billing_request import (
    CapacityReservationBillingRequest,
    CapacityReservationBillingRequestDict,
)
from .capacity_reservation_cancellation_quote import (
    CapacityReservationCancellationQuote,
    CapacityReservationCancellationQuoteDict,
)
from .capacity_reservation_commitment_info import (
    CapacityReservationCommitmentInfo,
    CapacityReservationCommitmentInfoDict,
)
from .capacity_reservation_configuration import CapacityReservationConfiguration, CapacityReservationConfigurationDict
from .capacity_reservation_fleet import CapacityReservationFleet, CapacityReservationFleetDict
from .capacity_reservation_fleet_cancellation_state import (
    CapacityReservationFleetCancellationState,
    CapacityReservationFleetCancellationStateDict,
)
from .capacity_reservation_group import CapacityReservationGroup, CapacityReservationGroupDict
from .capacity_reservation_info import CapacityReservationInfo, CapacityReservationInfoDict
from .capacity_reservation_modification_quote import (
    CapacityReservationModificationQuote,
    CapacityReservationModificationQuoteDict,
)
from .capacity_reservation_options import CapacityReservationOptions, CapacityReservationOptionsDict
from .capacity_reservation_options_request import (
    CapacityReservationOptionsRequest,
    CapacityReservationOptionsRequestDict,
)
from .capacity_reservation_specification import CapacityReservationSpecification, CapacityReservationSpecificationDict
from .capacity_reservation_specification_response import (
    CapacityReservationSpecificationResponse,
    CapacityReservationSpecificationResponseDict,
)
from .capacity_reservation_status import CapacityReservationStatus, CapacityReservationStatusDict
from .capacity_reservation_target import CapacityReservationTarget, CapacityReservationTargetDict
from .capacity_reservation_target_response import (
    CapacityReservationTargetResponse,
    CapacityReservationTargetResponseDict,
)
from .capacity_reservation_topology import CapacityReservationTopology, CapacityReservationTopologyDict
from .carrier_gateway import CarrierGateway, CarrierGatewayDict
from .certificate_authentication import CertificateAuthentication, CertificateAuthenticationDict
from .certificate_authentication_request import CertificateAuthenticationRequest, CertificateAuthenticationRequestDict
from .cidr_authorization_context import CidrAuthorizationContext, CidrAuthorizationContextDict
from .cidr_block import CidrBlock, CidrBlockDict
from .classic_link_dns_support import ClassicLinkDnsSupport, ClassicLinkDnsSupportDict
from .classic_link_instance import ClassicLinkInstance, ClassicLinkInstanceDict
from .classic_load_balancer import ClassicLoadBalancer, ClassicLoadBalancerDict
from .classic_load_balancers_config import ClassicLoadBalancersConfig, ClassicLoadBalancersConfigDict
from .client_certificate_revocation_list_status import (
    ClientCertificateRevocationListStatus,
    ClientCertificateRevocationListStatusDict,
)
from .client_connect_options import ClientConnectOptions, ClientConnectOptionsDict
from .client_connect_response_options import ClientConnectResponseOptions, ClientConnectResponseOptionsDict
from .client_data import ClientData, ClientDataDict
from .client_login_banner_options import ClientLoginBannerOptions, ClientLoginBannerOptionsDict
from .client_login_banner_response_options import ClientLoginBannerResponseOptions, ClientLoginBannerResponseOptionsDict
from .client_route_enforcement_options import ClientRouteEnforcementOptions, ClientRouteEnforcementOptionsDict
from .client_route_enforcement_response_options import (
    ClientRouteEnforcementResponseOptions,
    ClientRouteEnforcementResponseOptionsDict,
)
from .client_vpn_authentication import ClientVpnAuthentication, ClientVpnAuthenticationDict
from .client_vpn_authentication_request import ClientVpnAuthenticationRequest, ClientVpnAuthenticationRequestDict
from .client_vpn_authorization_rule_status import ClientVpnAuthorizationRuleStatus, ClientVpnAuthorizationRuleStatusDict
from .client_vpn_connection import ClientVpnConnection, ClientVpnConnectionDict
from .client_vpn_connection_status import ClientVpnConnectionStatus, ClientVpnConnectionStatusDict
from .client_vpn_endpoint import ClientVpnEndpoint, ClientVpnEndpointDict
from .client_vpn_endpoint_attribute_status import ClientVpnEndpointAttributeStatus, ClientVpnEndpointAttributeStatusDict
from .client_vpn_endpoint_status import ClientVpnEndpointStatus, ClientVpnEndpointStatusDict
from .client_vpn_route import ClientVpnRoute, ClientVpnRouteDict
from .client_vpn_route_status import ClientVpnRouteStatus, ClientVpnRouteStatusDict
from .client_vpn_trust_provider import ClientVpnTrustProvider, ClientVpnTrustProviderDict
from .client_vpn_trust_provider_request import ClientVpnTrustProviderRequest, ClientVpnTrustProviderRequestDict
from .cloud_watch_log_options import CloudWatchLogOptions, CloudWatchLogOptionsDict
from .cloud_watch_log_options_specification import (
    CloudWatchLogOptionsSpecification,
    CloudWatchLogOptionsSpecificationDict,
)
from .coip_address_usage import CoipAddressUsage, CoipAddressUsageDict
from .coip_cidr import CoipCidr, CoipCidrDict
from .coip_pool import CoipPool, CoipPoolDict
from .confirm_product_instance_request import ConfirmProductInstanceRequest, ConfirmProductInstanceRequestDict
from .confirm_product_instance_result import ConfirmProductInstanceResult, ConfirmProductInstanceResultDict
from .connection_log_options import ConnectionLogOptions, ConnectionLogOptionsDict
from .connection_log_response_options import ConnectionLogResponseOptions, ConnectionLogResponseOptionsDict
from .connection_notification import ConnectionNotification, ConnectionNotificationDict
from .connection_tracking_configuration import ConnectionTrackingConfiguration, ConnectionTrackingConfigurationDict
from .connection_tracking_specification import ConnectionTrackingSpecification, ConnectionTrackingSpecificationDict
from .connection_tracking_specification_request import (
    ConnectionTrackingSpecificationRequest,
    ConnectionTrackingSpecificationRequestDict,
)
from .connection_tracking_specification_response import (
    ConnectionTrackingSpecificationResponse,
    ConnectionTrackingSpecificationResponseDict,
)
from .conversion_task import ConversionTask, ConversionTaskDict
from .conversion_task_amazon_elastic_compute_cloud_operations_api import (
    ConversionTaskAmazonElasticComputeCloudOperationsApi,
    ConversionTaskAmazonElasticComputeCloudOperationsApiDict,
)
from .copy_fpga_image_request import CopyFpgaImageRequest, CopyFpgaImageRequestDict
from .copy_fpga_image_result import CopyFpgaImageResult, CopyFpgaImageResultDict
from .copy_image_request import CopyImageRequest, CopyImageRequestDict
from .copy_image_result import CopyImageResult, CopyImageResultDict
from .copy_snapshot_request import CopySnapshotRequest, CopySnapshotRequestDict
from .copy_snapshot_result import CopySnapshotResult, CopySnapshotResultDict
from .copy_volumes_request import CopyVolumesRequest, CopyVolumesRequestDict
from .copy_volumes_result import CopyVolumesResult, CopyVolumesResultDict
from .cpu_options import CpuOptions, CpuOptionsDict
from .cpu_options_request import CpuOptionsRequest, CpuOptionsRequestDict
from .cpu_performance_factor import CpuPerformanceFactor, CpuPerformanceFactorDict
from .cpu_performance_factor_request import CpuPerformanceFactorRequest, CpuPerformanceFactorRequestDict
from .create_application_status_check_request import (
    CreateApplicationStatusCheckRequest,
    CreateApplicationStatusCheckRequestDict,
)
from .create_application_status_check_result import (
    CreateApplicationStatusCheckResult,
    CreateApplicationStatusCheckResultDict,
)
from .create_capacity_manager_data_export_request import (
    CreateCapacityManagerDataExportRequest,
    CreateCapacityManagerDataExportRequestDict,
)
from .create_capacity_manager_data_export_result import (
    CreateCapacityManagerDataExportResult,
    CreateCapacityManagerDataExportResultDict,
)
from .create_capacity_reservation_by_splitting_request import (
    CreateCapacityReservationBySplittingRequest,
    CreateCapacityReservationBySplittingRequestDict,
)
from .create_capacity_reservation_by_splitting_result import (
    CreateCapacityReservationBySplittingResult,
    CreateCapacityReservationBySplittingResultDict,
)
from .create_capacity_reservation_cancellation_quote_request import (
    CreateCapacityReservationCancellationQuoteRequest,
    CreateCapacityReservationCancellationQuoteRequestDict,
)
from .create_capacity_reservation_cancellation_quote_result import (
    CreateCapacityReservationCancellationQuoteResult,
    CreateCapacityReservationCancellationQuoteResultDict,
)
from .create_capacity_reservation_date_change_quote_request import (
    CreateCapacityReservationDateChangeQuoteRequest,
    CreateCapacityReservationDateChangeQuoteRequestDict,
)
from .create_capacity_reservation_date_change_quote_result import (
    CreateCapacityReservationDateChangeQuoteResult,
    CreateCapacityReservationDateChangeQuoteResultDict,
)
from .create_capacity_reservation_fleet_request import (
    CreateCapacityReservationFleetRequest,
    CreateCapacityReservationFleetRequestDict,
)
from .create_capacity_reservation_fleet_result import (
    CreateCapacityReservationFleetResult,
    CreateCapacityReservationFleetResultDict,
)
from .create_capacity_reservation_request import CreateCapacityReservationRequest, CreateCapacityReservationRequestDict
from .create_capacity_reservation_result import CreateCapacityReservationResult, CreateCapacityReservationResultDict
from .create_carrier_gateway_request import CreateCarrierGatewayRequest, CreateCarrierGatewayRequestDict
from .create_carrier_gateway_result import CreateCarrierGatewayResult, CreateCarrierGatewayResultDict
from .create_client_vpn_endpoint_request import CreateClientVpnEndpointRequest, CreateClientVpnEndpointRequestDict
from .create_client_vpn_endpoint_result import CreateClientVpnEndpointResult, CreateClientVpnEndpointResultDict
from .create_client_vpn_route_request import CreateClientVpnRouteRequest, CreateClientVpnRouteRequestDict
from .create_client_vpn_route_result import CreateClientVpnRouteResult, CreateClientVpnRouteResultDict
from .create_coip_cidr_request import CreateCoipCidrRequest, CreateCoipCidrRequestDict
from .create_coip_cidr_result import CreateCoipCidrResult, CreateCoipCidrResultDict
from .create_coip_pool_request import CreateCoipPoolRequest, CreateCoipPoolRequestDict
from .create_coip_pool_result import CreateCoipPoolResult, CreateCoipPoolResultDict
from .create_customer_gateway_request import CreateCustomerGatewayRequest, CreateCustomerGatewayRequestDict
from .create_customer_gateway_result import CreateCustomerGatewayResult, CreateCustomerGatewayResultDict
from .create_default_subnet_request import CreateDefaultSubnetRequest, CreateDefaultSubnetRequestDict
from .create_default_subnet_result import CreateDefaultSubnetResult, CreateDefaultSubnetResultDict
from .create_default_vpc_request import CreateDefaultVpcRequest, CreateDefaultVpcRequestDict
from .create_default_vpc_result import CreateDefaultVpcResult, CreateDefaultVpcResultDict
from .create_delegate_mac_volume_ownership_task_request import (
    CreateDelegateMacVolumeOwnershipTaskRequest,
    CreateDelegateMacVolumeOwnershipTaskRequestDict,
)
from .create_delegate_mac_volume_ownership_task_result import (
    CreateDelegateMacVolumeOwnershipTaskResult,
    CreateDelegateMacVolumeOwnershipTaskResultDict,
)
from .create_dhcp_options_request import CreateDhcpOptionsRequest, CreateDhcpOptionsRequestDict
from .create_dhcp_options_result import CreateDhcpOptionsResult, CreateDhcpOptionsResultDict
from .create_egress_only_internet_gateway_request import (
    CreateEgressOnlyInternetGatewayRequest,
    CreateEgressOnlyInternetGatewayRequestDict,
)
from .create_egress_only_internet_gateway_result import (
    CreateEgressOnlyInternetGatewayResult,
    CreateEgressOnlyInternetGatewayResultDict,
)
from .create_fleet_error import CreateFleetError, CreateFleetErrorDict
from .create_fleet_instance import CreateFleetInstance, CreateFleetInstanceDict
from .create_fleet_request import CreateFleetRequest, CreateFleetRequestDict
from .create_fleet_result import CreateFleetResult, CreateFleetResultDict
from .create_flow_logs_request import CreateFlowLogsRequest, CreateFlowLogsRequestDict
from .create_flow_logs_result import CreateFlowLogsResult, CreateFlowLogsResultDict
from .create_fpga_image_request import CreateFpgaImageRequest, CreateFpgaImageRequestDict
from .create_fpga_image_result import CreateFpgaImageResult, CreateFpgaImageResultDict
from .create_image_request import CreateImageRequest, CreateImageRequestDict
from .create_image_result import CreateImageResult, CreateImageResultDict
from .create_image_usage_report_request import CreateImageUsageReportRequest, CreateImageUsageReportRequestDict
from .create_image_usage_report_result import CreateImageUsageReportResult, CreateImageUsageReportResultDict
from .create_instance_connect_endpoint_request import (
    CreateInstanceConnectEndpointRequest,
    CreateInstanceConnectEndpointRequestDict,
)
from .create_instance_connect_endpoint_result import (
    CreateInstanceConnectEndpointResult,
    CreateInstanceConnectEndpointResultDict,
)
from .create_instance_event_window_request import CreateInstanceEventWindowRequest, CreateInstanceEventWindowRequestDict
from .create_instance_event_window_result import CreateInstanceEventWindowResult, CreateInstanceEventWindowResultDict
from .create_instance_export_task_request import CreateInstanceExportTaskRequest, CreateInstanceExportTaskRequestDict
from .create_instance_export_task_result import CreateInstanceExportTaskResult, CreateInstanceExportTaskResultDict
from .create_internet_gateway_request import CreateInternetGatewayRequest, CreateInternetGatewayRequestDict
from .create_internet_gateway_result import CreateInternetGatewayResult, CreateInternetGatewayResultDict
from .create_interruptible_capacity_reservation_allocation_request import (
    CreateInterruptibleCapacityReservationAllocationRequest,
    CreateInterruptibleCapacityReservationAllocationRequestDict,
)
from .create_interruptible_capacity_reservation_allocation_result import (
    CreateInterruptibleCapacityReservationAllocationResult,
    CreateInterruptibleCapacityReservationAllocationResultDict,
)
from .create_ipam_external_resource_verification_token_request import (
    CreateIpamExternalResourceVerificationTokenRequest,
    CreateIpamExternalResourceVerificationTokenRequestDict,
)
from .create_ipam_external_resource_verification_token_result import (
    CreateIpamExternalResourceVerificationTokenResult,
    CreateIpamExternalResourceVerificationTokenResultDict,
)
from .create_ipam_internet_registry_association_request import (
    CreateIpamInternetRegistryAssociationRequest,
    CreateIpamInternetRegistryAssociationRequestDict,
)
from .create_ipam_internet_registry_association_result import (
    CreateIpamInternetRegistryAssociationResult,
    CreateIpamInternetRegistryAssociationResultDict,
)
from .create_ipam_policy_request import CreateIpamPolicyRequest, CreateIpamPolicyRequestDict
from .create_ipam_policy_result import CreateIpamPolicyResult, CreateIpamPolicyResultDict
from .create_ipam_pool_request import CreateIpamPoolRequest, CreateIpamPoolRequestDict
from .create_ipam_pool_result import CreateIpamPoolResult, CreateIpamPoolResultDict
from .create_ipam_prefix_list_resolver_request import (
    CreateIpamPrefixListResolverRequest,
    CreateIpamPrefixListResolverRequestDict,
)
from .create_ipam_prefix_list_resolver_result import (
    CreateIpamPrefixListResolverResult,
    CreateIpamPrefixListResolverResultDict,
)
from .create_ipam_prefix_list_resolver_target_request import (
    CreateIpamPrefixListResolverTargetRequest,
    CreateIpamPrefixListResolverTargetRequestDict,
)
from .create_ipam_prefix_list_resolver_target_result import (
    CreateIpamPrefixListResolverTargetResult,
    CreateIpamPrefixListResolverTargetResultDict,
)
from .create_ipam_request import CreateIpamRequest, CreateIpamRequestDict
from .create_ipam_resource_discovery_request import (
    CreateIpamResourceDiscoveryRequest,
    CreateIpamResourceDiscoveryRequestDict,
)
from .create_ipam_resource_discovery_result import (
    CreateIpamResourceDiscoveryResult,
    CreateIpamResourceDiscoveryResultDict,
)
from .create_ipam_result import CreateIpamResult, CreateIpamResultDict
from .create_ipam_routing_policy_registration_request import (
    CreateIpamRoutingPolicyRegistrationRequest,
    CreateIpamRoutingPolicyRegistrationRequestDict,
)
from .create_ipam_routing_policy_registration_result import (
    CreateIpamRoutingPolicyRegistrationResult,
    CreateIpamRoutingPolicyRegistrationResultDict,
)
from .create_ipam_scope_request import CreateIpamScopeRequest, CreateIpamScopeRequestDict
from .create_ipam_scope_result import CreateIpamScopeResult, CreateIpamScopeResultDict
from .create_key_pair_request import CreateKeyPairRequest, CreateKeyPairRequestDict
from .create_launch_template_request import CreateLaunchTemplateRequest, CreateLaunchTemplateRequestDict
from .create_launch_template_result import CreateLaunchTemplateResult, CreateLaunchTemplateResultDict
from .create_launch_template_version_request import (
    CreateLaunchTemplateVersionRequest,
    CreateLaunchTemplateVersionRequestDict,
)
from .create_launch_template_version_result import (
    CreateLaunchTemplateVersionResult,
    CreateLaunchTemplateVersionResultDict,
)
from .create_local_gateway_route_request import CreateLocalGatewayRouteRequest, CreateLocalGatewayRouteRequestDict
from .create_local_gateway_route_result import CreateLocalGatewayRouteResult, CreateLocalGatewayRouteResultDict
from .create_local_gateway_route_table_request import (
    CreateLocalGatewayRouteTableRequest,
    CreateLocalGatewayRouteTableRequestDict,
)
from .create_local_gateway_route_table_result import (
    CreateLocalGatewayRouteTableResult,
    CreateLocalGatewayRouteTableResultDict,
)
from .create_local_gateway_route_table_virtual_interface_group_association_request import (
    CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest,
    CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict,
)
from .create_local_gateway_route_table_virtual_interface_group_association_result import (
    CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationResult,
    CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationResultDict,
)
from .create_local_gateway_route_table_vpc_association_request import (
    CreateLocalGatewayRouteTableVpcAssociationRequest,
    CreateLocalGatewayRouteTableVpcAssociationRequestDict,
)
from .create_local_gateway_route_table_vpc_association_result import (
    CreateLocalGatewayRouteTableVpcAssociationResult,
    CreateLocalGatewayRouteTableVpcAssociationResultDict,
)
from .create_local_gateway_virtual_interface_group_request import (
    CreateLocalGatewayVirtualInterfaceGroupRequest,
    CreateLocalGatewayVirtualInterfaceGroupRequestDict,
)
from .create_local_gateway_virtual_interface_group_result import (
    CreateLocalGatewayVirtualInterfaceGroupResult,
    CreateLocalGatewayVirtualInterfaceGroupResultDict,
)
from .create_local_gateway_virtual_interface_request import (
    CreateLocalGatewayVirtualInterfaceRequest,
    CreateLocalGatewayVirtualInterfaceRequestDict,
)
from .create_local_gateway_virtual_interface_result import (
    CreateLocalGatewayVirtualInterfaceResult,
    CreateLocalGatewayVirtualInterfaceResultDict,
)
from .create_mac_system_integrity_protection_modification_task_request import (
    CreateMacSystemIntegrityProtectionModificationTaskRequest,
    CreateMacSystemIntegrityProtectionModificationTaskRequestDict,
)
from .create_mac_system_integrity_protection_modification_task_result import (
    CreateMacSystemIntegrityProtectionModificationTaskResult,
    CreateMacSystemIntegrityProtectionModificationTaskResultDict,
)
from .create_managed_prefix_list_request import CreateManagedPrefixListRequest, CreateManagedPrefixListRequestDict
from .create_managed_prefix_list_result import CreateManagedPrefixListResult, CreateManagedPrefixListResultDict
from .create_nat_gateway_request import CreateNatGatewayRequest, CreateNatGatewayRequestDict
from .create_nat_gateway_result import CreateNatGatewayResult, CreateNatGatewayResultDict
from .create_network_acl_entry_request import CreateNetworkAclEntryRequest, CreateNetworkAclEntryRequestDict
from .create_network_acl_request import CreateNetworkAclRequest, CreateNetworkAclRequestDict
from .create_network_acl_result import CreateNetworkAclResult, CreateNetworkAclResultDict
from .create_network_insights_access_scope_request import (
    CreateNetworkInsightsAccessScopeRequest,
    CreateNetworkInsightsAccessScopeRequestDict,
)
from .create_network_insights_access_scope_result import (
    CreateNetworkInsightsAccessScopeResult,
    CreateNetworkInsightsAccessScopeResultDict,
)
from .create_network_insights_path_request import CreateNetworkInsightsPathRequest, CreateNetworkInsightsPathRequestDict
from .create_network_insights_path_result import CreateNetworkInsightsPathResult, CreateNetworkInsightsPathResultDict
from .create_network_interface_permission_request import (
    CreateNetworkInterfacePermissionRequest,
    CreateNetworkInterfacePermissionRequestDict,
)
from .create_network_interface_permission_result import (
    CreateNetworkInterfacePermissionResult,
    CreateNetworkInterfacePermissionResultDict,
)
from .create_network_interface_request import CreateNetworkInterfaceRequest, CreateNetworkInterfaceRequestDict
from .create_network_interface_result import CreateNetworkInterfaceResult, CreateNetworkInterfaceResultDict
from .create_placement_group_request import CreatePlacementGroupRequest, CreatePlacementGroupRequestDict
from .create_placement_group_result import CreatePlacementGroupResult, CreatePlacementGroupResultDict
from .create_public_ipv4_pool_request import CreatePublicIpv4PoolRequest, CreatePublicIpv4PoolRequestDict
from .create_public_ipv4_pool_result import CreatePublicIpv4PoolResult, CreatePublicIpv4PoolResultDict
from .create_replace_root_volume_task_request import (
    CreateReplaceRootVolumeTaskRequest,
    CreateReplaceRootVolumeTaskRequestDict,
)
from .create_replace_root_volume_task_result import (
    CreateReplaceRootVolumeTaskResult,
    CreateReplaceRootVolumeTaskResultDict,
)
from .create_reserved_instances_listing_request import (
    CreateReservedInstancesListingRequest,
    CreateReservedInstancesListingRequestDict,
)
from .create_reserved_instances_listing_result import (
    CreateReservedInstancesListingResult,
    CreateReservedInstancesListingResultDict,
)
from .create_restore_image_task_request import CreateRestoreImageTaskRequest, CreateRestoreImageTaskRequestDict
from .create_restore_image_task_result import CreateRestoreImageTaskResult, CreateRestoreImageTaskResultDict
from .create_route_request import CreateRouteRequest, CreateRouteRequestDict
from .create_route_result import CreateRouteResult, CreateRouteResultDict
from .create_route_server_endpoint_request import CreateRouteServerEndpointRequest, CreateRouteServerEndpointRequestDict
from .create_route_server_endpoint_result import CreateRouteServerEndpointResult, CreateRouteServerEndpointResultDict
from .create_route_server_peer_request import CreateRouteServerPeerRequest, CreateRouteServerPeerRequestDict
from .create_route_server_peer_result import CreateRouteServerPeerResult, CreateRouteServerPeerResultDict
from .create_route_server_request import CreateRouteServerRequest, CreateRouteServerRequestDict
from .create_route_server_result import CreateRouteServerResult, CreateRouteServerResultDict
from .create_route_table_request import CreateRouteTableRequest, CreateRouteTableRequestDict
from .create_route_table_result import CreateRouteTableResult, CreateRouteTableResultDict
from .create_secondary_network_request import CreateSecondaryNetworkRequest, CreateSecondaryNetworkRequestDict
from .create_secondary_network_result import CreateSecondaryNetworkResult, CreateSecondaryNetworkResultDict
from .create_secondary_subnet_request import CreateSecondarySubnetRequest, CreateSecondarySubnetRequestDict
from .create_secondary_subnet_result import CreateSecondarySubnetResult, CreateSecondarySubnetResultDict
from .create_security_group_request import CreateSecurityGroupRequest, CreateSecurityGroupRequestDict
from .create_security_group_result import CreateSecurityGroupResult, CreateSecurityGroupResultDict
from .create_snapshot_request import CreateSnapshotRequest, CreateSnapshotRequestDict
from .create_snapshots_request import CreateSnapshotsRequest, CreateSnapshotsRequestDict
from .create_snapshots_result import CreateSnapshotsResult, CreateSnapshotsResultDict
from .create_spot_datafeed_subscription_request import (
    CreateSpotDatafeedSubscriptionRequest,
    CreateSpotDatafeedSubscriptionRequestDict,
)
from .create_spot_datafeed_subscription_result import (
    CreateSpotDatafeedSubscriptionResult,
    CreateSpotDatafeedSubscriptionResultDict,
)
from .create_store_image_task_request import CreateStoreImageTaskRequest, CreateStoreImageTaskRequestDict
from .create_store_image_task_result import CreateStoreImageTaskResult, CreateStoreImageTaskResultDict
from .create_subnet_cidr_reservation_request import (
    CreateSubnetCidrReservationRequest,
    CreateSubnetCidrReservationRequestDict,
)
from .create_subnet_cidr_reservation_result import (
    CreateSubnetCidrReservationResult,
    CreateSubnetCidrReservationResultDict,
)
from .create_subnet_request import CreateSubnetRequest, CreateSubnetRequestDict
from .create_subnet_result import CreateSubnetResult, CreateSubnetResultDict
from .create_tags_request import CreateTagsRequest, CreateTagsRequestDict
from .create_traffic_mirror_filter_request import CreateTrafficMirrorFilterRequest, CreateTrafficMirrorFilterRequestDict
from .create_traffic_mirror_filter_result import CreateTrafficMirrorFilterResult, CreateTrafficMirrorFilterResultDict
from .create_traffic_mirror_filter_rule_request import (
    CreateTrafficMirrorFilterRuleRequest,
    CreateTrafficMirrorFilterRuleRequestDict,
)
from .create_traffic_mirror_filter_rule_result import (
    CreateTrafficMirrorFilterRuleResult,
    CreateTrafficMirrorFilterRuleResultDict,
)
from .create_traffic_mirror_session_request import (
    CreateTrafficMirrorSessionRequest,
    CreateTrafficMirrorSessionRequestDict,
)
from .create_traffic_mirror_session_result import CreateTrafficMirrorSessionResult, CreateTrafficMirrorSessionResultDict
from .create_traffic_mirror_target_request import CreateTrafficMirrorTargetRequest, CreateTrafficMirrorTargetRequestDict
from .create_traffic_mirror_target_result import CreateTrafficMirrorTargetResult, CreateTrafficMirrorTargetResultDict
from .create_transit_gateway_connect_peer_request import (
    CreateTransitGatewayConnectPeerRequest,
    CreateTransitGatewayConnectPeerRequestDict,
)
from .create_transit_gateway_connect_peer_result import (
    CreateTransitGatewayConnectPeerResult,
    CreateTransitGatewayConnectPeerResultDict,
)
from .create_transit_gateway_connect_request import (
    CreateTransitGatewayConnectRequest,
    CreateTransitGatewayConnectRequestDict,
)
from .create_transit_gateway_connect_request_options import (
    CreateTransitGatewayConnectRequestOptions,
    CreateTransitGatewayConnectRequestOptionsDict,
)
from .create_transit_gateway_connect_result import (
    CreateTransitGatewayConnectResult,
    CreateTransitGatewayConnectResultDict,
)
from .create_transit_gateway_metering_policy_entry_request import (
    CreateTransitGatewayMeteringPolicyEntryRequest,
    CreateTransitGatewayMeteringPolicyEntryRequestDict,
)
from .create_transit_gateway_metering_policy_entry_result import (
    CreateTransitGatewayMeteringPolicyEntryResult,
    CreateTransitGatewayMeteringPolicyEntryResultDict,
)
from .create_transit_gateway_metering_policy_request import (
    CreateTransitGatewayMeteringPolicyRequest,
    CreateTransitGatewayMeteringPolicyRequestDict,
)
from .create_transit_gateway_metering_policy_result import (
    CreateTransitGatewayMeteringPolicyResult,
    CreateTransitGatewayMeteringPolicyResultDict,
)
from .create_transit_gateway_multicast_domain_request import (
    CreateTransitGatewayMulticastDomainRequest,
    CreateTransitGatewayMulticastDomainRequestDict,
)
from .create_transit_gateway_multicast_domain_request_options import (
    CreateTransitGatewayMulticastDomainRequestOptions,
    CreateTransitGatewayMulticastDomainRequestOptionsDict,
)
from .create_transit_gateway_multicast_domain_result import (
    CreateTransitGatewayMulticastDomainResult,
    CreateTransitGatewayMulticastDomainResultDict,
)
from .create_transit_gateway_peering_attachment_request import (
    CreateTransitGatewayPeeringAttachmentRequest,
    CreateTransitGatewayPeeringAttachmentRequestDict,
)
from .create_transit_gateway_peering_attachment_request_options import (
    CreateTransitGatewayPeeringAttachmentRequestOptions,
    CreateTransitGatewayPeeringAttachmentRequestOptionsDict,
)
from .create_transit_gateway_peering_attachment_result import (
    CreateTransitGatewayPeeringAttachmentResult,
    CreateTransitGatewayPeeringAttachmentResultDict,
)
from .create_transit_gateway_policy_table_entry_request import (
    CreateTransitGatewayPolicyTableEntryRequest,
    CreateTransitGatewayPolicyTableEntryRequestDict,
)
from .create_transit_gateway_policy_table_entry_result import (
    CreateTransitGatewayPolicyTableEntryResult,
    CreateTransitGatewayPolicyTableEntryResultDict,
)
from .create_transit_gateway_policy_table_request import (
    CreateTransitGatewayPolicyTableRequest,
    CreateTransitGatewayPolicyTableRequestDict,
)
from .create_transit_gateway_policy_table_result import (
    CreateTransitGatewayPolicyTableResult,
    CreateTransitGatewayPolicyTableResultDict,
)
from .create_transit_gateway_prefix_list_reference_request import (
    CreateTransitGatewayPrefixListReferenceRequest,
    CreateTransitGatewayPrefixListReferenceRequestDict,
)
from .create_transit_gateway_prefix_list_reference_result import (
    CreateTransitGatewayPrefixListReferenceResult,
    CreateTransitGatewayPrefixListReferenceResultDict,
)
from .create_transit_gateway_request import CreateTransitGatewayRequest, CreateTransitGatewayRequestDict
from .create_transit_gateway_result import CreateTransitGatewayResult, CreateTransitGatewayResultDict
from .create_transit_gateway_route_request import CreateTransitGatewayRouteRequest, CreateTransitGatewayRouteRequestDict
from .create_transit_gateway_route_result import CreateTransitGatewayRouteResult, CreateTransitGatewayRouteResultDict
from .create_transit_gateway_route_table_announcement_request import (
    CreateTransitGatewayRouteTableAnnouncementRequest,
    CreateTransitGatewayRouteTableAnnouncementRequestDict,
)
from .create_transit_gateway_route_table_announcement_result import (
    CreateTransitGatewayRouteTableAnnouncementResult,
    CreateTransitGatewayRouteTableAnnouncementResultDict,
)
from .create_transit_gateway_route_table_request import (
    CreateTransitGatewayRouteTableRequest,
    CreateTransitGatewayRouteTableRequestDict,
)
from .create_transit_gateway_route_table_result import (
    CreateTransitGatewayRouteTableResult,
    CreateTransitGatewayRouteTableResultDict,
)
from .create_transit_gateway_vpc_attachment_request import (
    CreateTransitGatewayVpcAttachmentRequest,
    CreateTransitGatewayVpcAttachmentRequestDict,
)
from .create_transit_gateway_vpc_attachment_request_options import (
    CreateTransitGatewayVpcAttachmentRequestOptions,
    CreateTransitGatewayVpcAttachmentRequestOptionsDict,
)
from .create_transit_gateway_vpc_attachment_result import (
    CreateTransitGatewayVpcAttachmentResult,
    CreateTransitGatewayVpcAttachmentResultDict,
)
from .create_verified_access_endpoint_cidr_options import (
    CreateVerifiedAccessEndpointCidrOptions,
    CreateVerifiedAccessEndpointCidrOptionsDict,
)
from .create_verified_access_endpoint_eni_options import (
    CreateVerifiedAccessEndpointEniOptions,
    CreateVerifiedAccessEndpointEniOptionsDict,
)
from .create_verified_access_endpoint_load_balancer_options import (
    CreateVerifiedAccessEndpointLoadBalancerOptions,
    CreateVerifiedAccessEndpointLoadBalancerOptionsDict,
)
from .create_verified_access_endpoint_port_range import (
    CreateVerifiedAccessEndpointPortRange,
    CreateVerifiedAccessEndpointPortRangeDict,
)
from .create_verified_access_endpoint_rds_options import (
    CreateVerifiedAccessEndpointRdsOptions,
    CreateVerifiedAccessEndpointRdsOptionsDict,
)
from .create_verified_access_endpoint_request import (
    CreateVerifiedAccessEndpointRequest,
    CreateVerifiedAccessEndpointRequestDict,
)
from .create_verified_access_endpoint_result import (
    CreateVerifiedAccessEndpointResult,
    CreateVerifiedAccessEndpointResultDict,
)
from .create_verified_access_group_request import CreateVerifiedAccessGroupRequest, CreateVerifiedAccessGroupRequestDict
from .create_verified_access_group_result import CreateVerifiedAccessGroupResult, CreateVerifiedAccessGroupResultDict
from .create_verified_access_instance_request import (
    CreateVerifiedAccessInstanceRequest,
    CreateVerifiedAccessInstanceRequestDict,
)
from .create_verified_access_instance_result import (
    CreateVerifiedAccessInstanceResult,
    CreateVerifiedAccessInstanceResultDict,
)
from .create_verified_access_native_application_oidc_options import (
    CreateVerifiedAccessNativeApplicationOidcOptions,
    CreateVerifiedAccessNativeApplicationOidcOptionsDict,
)
from .create_verified_access_trust_provider_device_options import (
    CreateVerifiedAccessTrustProviderDeviceOptions,
    CreateVerifiedAccessTrustProviderDeviceOptionsDict,
)
from .create_verified_access_trust_provider_oidc_options import (
    CreateVerifiedAccessTrustProviderOidcOptions,
    CreateVerifiedAccessTrustProviderOidcOptionsDict,
)
from .create_verified_access_trust_provider_request import (
    CreateVerifiedAccessTrustProviderRequest,
    CreateVerifiedAccessTrustProviderRequestDict,
)
from .create_verified_access_trust_provider_result import (
    CreateVerifiedAccessTrustProviderResult,
    CreateVerifiedAccessTrustProviderResultDict,
)
from .create_volume_permission import CreateVolumePermission, CreateVolumePermissionDict
from .create_volume_permission_modifications import (
    CreateVolumePermissionModifications,
    CreateVolumePermissionModificationsDict,
)
from .create_volume_request import CreateVolumeRequest, CreateVolumeRequestDict
from .create_vpc_block_public_access_exclusion_request import (
    CreateVpcBlockPublicAccessExclusionRequest,
    CreateVpcBlockPublicAccessExclusionRequestDict,
)
from .create_vpc_block_public_access_exclusion_result import (
    CreateVpcBlockPublicAccessExclusionResult,
    CreateVpcBlockPublicAccessExclusionResultDict,
)
from .create_vpc_encryption_control_request import (
    CreateVpcEncryptionControlRequest,
    CreateVpcEncryptionControlRequestDict,
)
from .create_vpc_encryption_control_result import CreateVpcEncryptionControlResult, CreateVpcEncryptionControlResultDict
from .create_vpc_endpoint_connection_notification_request import (
    CreateVpcEndpointConnectionNotificationRequest,
    CreateVpcEndpointConnectionNotificationRequestDict,
)
from .create_vpc_endpoint_connection_notification_result import (
    CreateVpcEndpointConnectionNotificationResult,
    CreateVpcEndpointConnectionNotificationResultDict,
)
from .create_vpc_endpoint_request import CreateVpcEndpointRequest, CreateVpcEndpointRequestDict
from .create_vpc_endpoint_result import CreateVpcEndpointResult, CreateVpcEndpointResultDict
from .create_vpc_endpoint_service_configuration_request import (
    CreateVpcEndpointServiceConfigurationRequest,
    CreateVpcEndpointServiceConfigurationRequestDict,
)
from .create_vpc_endpoint_service_configuration_result import (
    CreateVpcEndpointServiceConfigurationResult,
    CreateVpcEndpointServiceConfigurationResultDict,
)
from .create_vpc_peering_connection_request import (
    CreateVpcPeeringConnectionRequest,
    CreateVpcPeeringConnectionRequestDict,
)
from .create_vpc_peering_connection_result import CreateVpcPeeringConnectionResult, CreateVpcPeeringConnectionResultDict
from .create_vpc_request import CreateVpcRequest, CreateVpcRequestDict
from .create_vpc_result import CreateVpcResult, CreateVpcResultDict
from .create_vpn_concentrator_request import CreateVpnConcentratorRequest, CreateVpnConcentratorRequestDict
from .create_vpn_concentrator_result import CreateVpnConcentratorResult, CreateVpnConcentratorResultDict
from .create_vpn_connection_request import CreateVpnConnectionRequest, CreateVpnConnectionRequestDict
from .create_vpn_connection_result import CreateVpnConnectionResult, CreateVpnConnectionResultDict
from .create_vpn_connection_route_request import CreateVpnConnectionRouteRequest, CreateVpnConnectionRouteRequestDict
from .create_vpn_gateway_request import CreateVpnGatewayRequest, CreateVpnGatewayRequestDict
from .create_vpn_gateway_result import CreateVpnGatewayResult, CreateVpnGatewayResultDict
from .creation_date_condition import CreationDateCondition, CreationDateConditionDict
from .creation_date_condition_request import CreationDateConditionRequest, CreationDateConditionRequestDict
from .credit_specification import CreditSpecification, CreditSpecificationDict
from .credit_specification_request import CreditSpecificationRequest, CreditSpecificationRequestDict
from .custom_tag_key_value_request_pair import CustomTagKeyValueRequestPair, CustomTagKeyValueRequestPairDict
from .custom_tag_key_value_response_pair import CustomTagKeyValueResponsePair, CustomTagKeyValueResponsePairDict
from .customer_gateway import CustomerGateway, CustomerGatewayDict
from .data_query import DataQuery, DataQueryDict
from .data_response import DataResponse, DataResponseDict
from .declarative_policies_report import DeclarativePoliciesReport, DeclarativePoliciesReportDict
from .default_connection_tracking_configuration import (
    DefaultConnectionTrackingConfiguration,
    DefaultConnectionTrackingConfigurationDict,
)
from .delete_application_status_check_request import (
    DeleteApplicationStatusCheckRequest,
    DeleteApplicationStatusCheckRequestDict,
)
from .delete_application_status_check_result import (
    DeleteApplicationStatusCheckResult,
    DeleteApplicationStatusCheckResultDict,
)
from .delete_capacity_manager_data_export_request import (
    DeleteCapacityManagerDataExportRequest,
    DeleteCapacityManagerDataExportRequestDict,
)
from .delete_capacity_manager_data_export_result import (
    DeleteCapacityManagerDataExportResult,
    DeleteCapacityManagerDataExportResultDict,
)
from .delete_carrier_gateway_request import DeleteCarrierGatewayRequest, DeleteCarrierGatewayRequestDict
from .delete_carrier_gateway_result import DeleteCarrierGatewayResult, DeleteCarrierGatewayResultDict
from .delete_client_vpn_endpoint_authorization_policy_request import (
    DeleteClientVpnEndpointAuthorizationPolicyRequest,
    DeleteClientVpnEndpointAuthorizationPolicyRequestDict,
)
from .delete_client_vpn_endpoint_authorization_policy_result import (
    DeleteClientVpnEndpointAuthorizationPolicyResult,
    DeleteClientVpnEndpointAuthorizationPolicyResultDict,
)
from .delete_client_vpn_endpoint_request import DeleteClientVpnEndpointRequest, DeleteClientVpnEndpointRequestDict
from .delete_client_vpn_endpoint_result import DeleteClientVpnEndpointResult, DeleteClientVpnEndpointResultDict
from .delete_client_vpn_route_request import DeleteClientVpnRouteRequest, DeleteClientVpnRouteRequestDict
from .delete_client_vpn_route_result import DeleteClientVpnRouteResult, DeleteClientVpnRouteResultDict
from .delete_coip_cidr_request import DeleteCoipCidrRequest, DeleteCoipCidrRequestDict
from .delete_coip_cidr_result import DeleteCoipCidrResult, DeleteCoipCidrResultDict
from .delete_coip_pool_request import DeleteCoipPoolRequest, DeleteCoipPoolRequestDict
from .delete_coip_pool_result import DeleteCoipPoolResult, DeleteCoipPoolResultDict
from .delete_customer_gateway_request import DeleteCustomerGatewayRequest, DeleteCustomerGatewayRequestDict
from .delete_dhcp_options_request import DeleteDhcpOptionsRequest, DeleteDhcpOptionsRequestDict
from .delete_egress_only_internet_gateway_request import (
    DeleteEgressOnlyInternetGatewayRequest,
    DeleteEgressOnlyInternetGatewayRequestDict,
)
from .delete_egress_only_internet_gateway_result import (
    DeleteEgressOnlyInternetGatewayResult,
    DeleteEgressOnlyInternetGatewayResultDict,
)
from .delete_fleet_error import DeleteFleetError, DeleteFleetErrorDict
from .delete_fleet_error_item import DeleteFleetErrorItem, DeleteFleetErrorItemDict
from .delete_fleet_success_item import DeleteFleetSuccessItem, DeleteFleetSuccessItemDict
from .delete_fleets_request import DeleteFleetsRequest, DeleteFleetsRequestDict
from .delete_fleets_result import DeleteFleetsResult, DeleteFleetsResultDict
from .delete_flow_logs_request import DeleteFlowLogsRequest, DeleteFlowLogsRequestDict
from .delete_flow_logs_result import DeleteFlowLogsResult, DeleteFlowLogsResultDict
from .delete_fpga_image_request import DeleteFpgaImageRequest, DeleteFpgaImageRequestDict
from .delete_fpga_image_result import DeleteFpgaImageResult, DeleteFpgaImageResultDict
from .delete_image_usage_report_request import DeleteImageUsageReportRequest, DeleteImageUsageReportRequestDict
from .delete_image_usage_report_result import DeleteImageUsageReportResult, DeleteImageUsageReportResultDict
from .delete_instance_connect_endpoint_request import (
    DeleteInstanceConnectEndpointRequest,
    DeleteInstanceConnectEndpointRequestDict,
)
from .delete_instance_connect_endpoint_result import (
    DeleteInstanceConnectEndpointResult,
    DeleteInstanceConnectEndpointResultDict,
)
from .delete_instance_event_window_request import DeleteInstanceEventWindowRequest, DeleteInstanceEventWindowRequestDict
from .delete_instance_event_window_result import DeleteInstanceEventWindowResult, DeleteInstanceEventWindowResultDict
from .delete_internet_gateway_request import DeleteInternetGatewayRequest, DeleteInternetGatewayRequestDict
from .delete_ipam_external_resource_verification_token_request import (
    DeleteIpamExternalResourceVerificationTokenRequest,
    DeleteIpamExternalResourceVerificationTokenRequestDict,
)
from .delete_ipam_external_resource_verification_token_result import (
    DeleteIpamExternalResourceVerificationTokenResult,
    DeleteIpamExternalResourceVerificationTokenResultDict,
)
from .delete_ipam_internet_registry_association_request import (
    DeleteIpamInternetRegistryAssociationRequest,
    DeleteIpamInternetRegistryAssociationRequestDict,
)
from .delete_ipam_internet_registry_association_result import (
    DeleteIpamInternetRegistryAssociationResult,
    DeleteIpamInternetRegistryAssociationResultDict,
)
from .delete_ipam_policy_request import DeleteIpamPolicyRequest, DeleteIpamPolicyRequestDict
from .delete_ipam_policy_result import DeleteIpamPolicyResult, DeleteIpamPolicyResultDict
from .delete_ipam_pool_request import DeleteIpamPoolRequest, DeleteIpamPoolRequestDict
from .delete_ipam_pool_result import DeleteIpamPoolResult, DeleteIpamPoolResultDict
from .delete_ipam_prefix_list_resolver_request import (
    DeleteIpamPrefixListResolverRequest,
    DeleteIpamPrefixListResolverRequestDict,
)
from .delete_ipam_prefix_list_resolver_result import (
    DeleteIpamPrefixListResolverResult,
    DeleteIpamPrefixListResolverResultDict,
)
from .delete_ipam_prefix_list_resolver_target_request import (
    DeleteIpamPrefixListResolverTargetRequest,
    DeleteIpamPrefixListResolverTargetRequestDict,
)
from .delete_ipam_prefix_list_resolver_target_result import (
    DeleteIpamPrefixListResolverTargetResult,
    DeleteIpamPrefixListResolverTargetResultDict,
)
from .delete_ipam_request import DeleteIpamRequest, DeleteIpamRequestDict
from .delete_ipam_resource_discovery_request import (
    DeleteIpamResourceDiscoveryRequest,
    DeleteIpamResourceDiscoveryRequestDict,
)
from .delete_ipam_resource_discovery_result import (
    DeleteIpamResourceDiscoveryResult,
    DeleteIpamResourceDiscoveryResultDict,
)
from .delete_ipam_result import DeleteIpamResult, DeleteIpamResultDict
from .delete_ipam_routing_policy_registration_request import (
    DeleteIpamRoutingPolicyRegistrationRequest,
    DeleteIpamRoutingPolicyRegistrationRequestDict,
)
from .delete_ipam_routing_policy_registration_result import (
    DeleteIpamRoutingPolicyRegistrationResult,
    DeleteIpamRoutingPolicyRegistrationResultDict,
)
from .delete_ipam_scope_request import DeleteIpamScopeRequest, DeleteIpamScopeRequestDict
from .delete_ipam_scope_result import DeleteIpamScopeResult, DeleteIpamScopeResultDict
from .delete_key_pair_request import DeleteKeyPairRequest, DeleteKeyPairRequestDict
from .delete_key_pair_result import DeleteKeyPairResult, DeleteKeyPairResultDict
from .delete_launch_template_request import DeleteLaunchTemplateRequest, DeleteLaunchTemplateRequestDict
from .delete_launch_template_result import DeleteLaunchTemplateResult, DeleteLaunchTemplateResultDict
from .delete_launch_template_versions_request import (
    DeleteLaunchTemplateVersionsRequest,
    DeleteLaunchTemplateVersionsRequestDict,
)
from .delete_launch_template_versions_response_error_item import (
    DeleteLaunchTemplateVersionsResponseErrorItem,
    DeleteLaunchTemplateVersionsResponseErrorItemDict,
)
from .delete_launch_template_versions_response_success_item import (
    DeleteLaunchTemplateVersionsResponseSuccessItem,
    DeleteLaunchTemplateVersionsResponseSuccessItemDict,
)
from .delete_launch_template_versions_result import (
    DeleteLaunchTemplateVersionsResult,
    DeleteLaunchTemplateVersionsResultDict,
)
from .delete_local_gateway_route_request import DeleteLocalGatewayRouteRequest, DeleteLocalGatewayRouteRequestDict
from .delete_local_gateway_route_result import DeleteLocalGatewayRouteResult, DeleteLocalGatewayRouteResultDict
from .delete_local_gateway_route_table_request import (
    DeleteLocalGatewayRouteTableRequest,
    DeleteLocalGatewayRouteTableRequestDict,
)
from .delete_local_gateway_route_table_result import (
    DeleteLocalGatewayRouteTableResult,
    DeleteLocalGatewayRouteTableResultDict,
)
from .delete_local_gateway_route_table_virtual_interface_group_association_request import (
    DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest,
    DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict,
)
from .delete_local_gateway_route_table_virtual_interface_group_association_result import (
    DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationResult,
    DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationResultDict,
)
from .delete_local_gateway_route_table_vpc_association_request import (
    DeleteLocalGatewayRouteTableVpcAssociationRequest,
    DeleteLocalGatewayRouteTableVpcAssociationRequestDict,
)
from .delete_local_gateway_route_table_vpc_association_result import (
    DeleteLocalGatewayRouteTableVpcAssociationResult,
    DeleteLocalGatewayRouteTableVpcAssociationResultDict,
)
from .delete_local_gateway_virtual_interface_group_request import (
    DeleteLocalGatewayVirtualInterfaceGroupRequest,
    DeleteLocalGatewayVirtualInterfaceGroupRequestDict,
)
from .delete_local_gateway_virtual_interface_group_result import (
    DeleteLocalGatewayVirtualInterfaceGroupResult,
    DeleteLocalGatewayVirtualInterfaceGroupResultDict,
)
from .delete_local_gateway_virtual_interface_request import (
    DeleteLocalGatewayVirtualInterfaceRequest,
    DeleteLocalGatewayVirtualInterfaceRequestDict,
)
from .delete_local_gateway_virtual_interface_result import (
    DeleteLocalGatewayVirtualInterfaceResult,
    DeleteLocalGatewayVirtualInterfaceResultDict,
)
from .delete_managed_prefix_list_request import DeleteManagedPrefixListRequest, DeleteManagedPrefixListRequestDict
from .delete_managed_prefix_list_result import DeleteManagedPrefixListResult, DeleteManagedPrefixListResultDict
from .delete_nat_gateway_request import DeleteNatGatewayRequest, DeleteNatGatewayRequestDict
from .delete_nat_gateway_result import DeleteNatGatewayResult, DeleteNatGatewayResultDict
from .delete_network_acl_entry_request import DeleteNetworkAclEntryRequest, DeleteNetworkAclEntryRequestDict
from .delete_network_acl_request import DeleteNetworkAclRequest, DeleteNetworkAclRequestDict
from .delete_network_insights_access_scope_analysis_request import (
    DeleteNetworkInsightsAccessScopeAnalysisRequest,
    DeleteNetworkInsightsAccessScopeAnalysisRequestDict,
)
from .delete_network_insights_access_scope_analysis_result import (
    DeleteNetworkInsightsAccessScopeAnalysisResult,
    DeleteNetworkInsightsAccessScopeAnalysisResultDict,
)
from .delete_network_insights_access_scope_request import (
    DeleteNetworkInsightsAccessScopeRequest,
    DeleteNetworkInsightsAccessScopeRequestDict,
)
from .delete_network_insights_access_scope_result import (
    DeleteNetworkInsightsAccessScopeResult,
    DeleteNetworkInsightsAccessScopeResultDict,
)
from .delete_network_insights_analysis_request import (
    DeleteNetworkInsightsAnalysisRequest,
    DeleteNetworkInsightsAnalysisRequestDict,
)
from .delete_network_insights_analysis_result import (
    DeleteNetworkInsightsAnalysisResult,
    DeleteNetworkInsightsAnalysisResultDict,
)
from .delete_network_insights_path_request import DeleteNetworkInsightsPathRequest, DeleteNetworkInsightsPathRequestDict
from .delete_network_insights_path_result import DeleteNetworkInsightsPathResult, DeleteNetworkInsightsPathResultDict
from .delete_network_interface_permission_request import (
    DeleteNetworkInterfacePermissionRequest,
    DeleteNetworkInterfacePermissionRequestDict,
)
from .delete_network_interface_permission_result import (
    DeleteNetworkInterfacePermissionResult,
    DeleteNetworkInterfacePermissionResultDict,
)
from .delete_network_interface_request import DeleteNetworkInterfaceRequest, DeleteNetworkInterfaceRequestDict
from .delete_placement_group_request import DeletePlacementGroupRequest, DeletePlacementGroupRequestDict
from .delete_public_ipv4_pool_request import DeletePublicIpv4PoolRequest, DeletePublicIpv4PoolRequestDict
from .delete_public_ipv4_pool_result import DeletePublicIpv4PoolResult, DeletePublicIpv4PoolResultDict
from .delete_queued_reserved_instances_error import (
    DeleteQueuedReservedInstancesError,
    DeleteQueuedReservedInstancesErrorDict,
)
from .delete_queued_reserved_instances_request import (
    DeleteQueuedReservedInstancesRequest,
    DeleteQueuedReservedInstancesRequestDict,
)
from .delete_queued_reserved_instances_result import (
    DeleteQueuedReservedInstancesResult,
    DeleteQueuedReservedInstancesResultDict,
)
from .delete_route_request import DeleteRouteRequest, DeleteRouteRequestDict
from .delete_route_server_endpoint_request import DeleteRouteServerEndpointRequest, DeleteRouteServerEndpointRequestDict
from .delete_route_server_endpoint_result import DeleteRouteServerEndpointResult, DeleteRouteServerEndpointResultDict
from .delete_route_server_peer_request import DeleteRouteServerPeerRequest, DeleteRouteServerPeerRequestDict
from .delete_route_server_peer_result import DeleteRouteServerPeerResult, DeleteRouteServerPeerResultDict
from .delete_route_server_request import DeleteRouteServerRequest, DeleteRouteServerRequestDict
from .delete_route_server_result import DeleteRouteServerResult, DeleteRouteServerResultDict
from .delete_route_table_request import DeleteRouteTableRequest, DeleteRouteTableRequestDict
from .delete_secondary_network_request import DeleteSecondaryNetworkRequest, DeleteSecondaryNetworkRequestDict
from .delete_secondary_network_result import DeleteSecondaryNetworkResult, DeleteSecondaryNetworkResultDict
from .delete_secondary_subnet_request import DeleteSecondarySubnetRequest, DeleteSecondarySubnetRequestDict
from .delete_secondary_subnet_result import DeleteSecondarySubnetResult, DeleteSecondarySubnetResultDict
from .delete_security_group_request import DeleteSecurityGroupRequest, DeleteSecurityGroupRequestDict
from .delete_security_group_result import DeleteSecurityGroupResult, DeleteSecurityGroupResultDict
from .delete_snapshot_request import DeleteSnapshotRequest, DeleteSnapshotRequestDict
from .delete_snapshot_return_code import DeleteSnapshotReturnCode, DeleteSnapshotReturnCodeDict
from .delete_spot_datafeed_subscription_request import (
    DeleteSpotDatafeedSubscriptionRequest,
    DeleteSpotDatafeedSubscriptionRequestDict,
)
from .delete_subnet_cidr_reservation_request import (
    DeleteSubnetCidrReservationRequest,
    DeleteSubnetCidrReservationRequestDict,
)
from .delete_subnet_cidr_reservation_result import (
    DeleteSubnetCidrReservationResult,
    DeleteSubnetCidrReservationResultDict,
)
from .delete_subnet_request import DeleteSubnetRequest, DeleteSubnetRequestDict
from .delete_tags_request import DeleteTagsRequest, DeleteTagsRequestDict
from .delete_traffic_mirror_filter_request import DeleteTrafficMirrorFilterRequest, DeleteTrafficMirrorFilterRequestDict
from .delete_traffic_mirror_filter_result import DeleteTrafficMirrorFilterResult, DeleteTrafficMirrorFilterResultDict
from .delete_traffic_mirror_filter_rule_request import (
    DeleteTrafficMirrorFilterRuleRequest,
    DeleteTrafficMirrorFilterRuleRequestDict,
)
from .delete_traffic_mirror_filter_rule_result import (
    DeleteTrafficMirrorFilterRuleResult,
    DeleteTrafficMirrorFilterRuleResultDict,
)
from .delete_traffic_mirror_session_request import (
    DeleteTrafficMirrorSessionRequest,
    DeleteTrafficMirrorSessionRequestDict,
)
from .delete_traffic_mirror_session_result import DeleteTrafficMirrorSessionResult, DeleteTrafficMirrorSessionResultDict
from .delete_traffic_mirror_target_request import DeleteTrafficMirrorTargetRequest, DeleteTrafficMirrorTargetRequestDict
from .delete_traffic_mirror_target_result import DeleteTrafficMirrorTargetResult, DeleteTrafficMirrorTargetResultDict
from .delete_transit_gateway_client_vpn_attachment_request import (
    DeleteTransitGatewayClientVpnAttachmentRequest,
    DeleteTransitGatewayClientVpnAttachmentRequestDict,
)
from .delete_transit_gateway_client_vpn_attachment_result import (
    DeleteTransitGatewayClientVpnAttachmentResult,
    DeleteTransitGatewayClientVpnAttachmentResultDict,
)
from .delete_transit_gateway_connect_peer_request import (
    DeleteTransitGatewayConnectPeerRequest,
    DeleteTransitGatewayConnectPeerRequestDict,
)
from .delete_transit_gateway_connect_peer_result import (
    DeleteTransitGatewayConnectPeerResult,
    DeleteTransitGatewayConnectPeerResultDict,
)
from .delete_transit_gateway_connect_request import (
    DeleteTransitGatewayConnectRequest,
    DeleteTransitGatewayConnectRequestDict,
)
from .delete_transit_gateway_connect_result import (
    DeleteTransitGatewayConnectResult,
    DeleteTransitGatewayConnectResultDict,
)
from .delete_transit_gateway_metering_policy_entry_request import (
    DeleteTransitGatewayMeteringPolicyEntryRequest,
    DeleteTransitGatewayMeteringPolicyEntryRequestDict,
)
from .delete_transit_gateway_metering_policy_entry_result import (
    DeleteTransitGatewayMeteringPolicyEntryResult,
    DeleteTransitGatewayMeteringPolicyEntryResultDict,
)
from .delete_transit_gateway_metering_policy_request import (
    DeleteTransitGatewayMeteringPolicyRequest,
    DeleteTransitGatewayMeteringPolicyRequestDict,
)
from .delete_transit_gateway_metering_policy_result import (
    DeleteTransitGatewayMeteringPolicyResult,
    DeleteTransitGatewayMeteringPolicyResultDict,
)
from .delete_transit_gateway_multicast_domain_request import (
    DeleteTransitGatewayMulticastDomainRequest,
    DeleteTransitGatewayMulticastDomainRequestDict,
)
from .delete_transit_gateway_multicast_domain_result import (
    DeleteTransitGatewayMulticastDomainResult,
    DeleteTransitGatewayMulticastDomainResultDict,
)
from .delete_transit_gateway_peering_attachment_request import (
    DeleteTransitGatewayPeeringAttachmentRequest,
    DeleteTransitGatewayPeeringAttachmentRequestDict,
)
from .delete_transit_gateway_peering_attachment_result import (
    DeleteTransitGatewayPeeringAttachmentResult,
    DeleteTransitGatewayPeeringAttachmentResultDict,
)
from .delete_transit_gateway_policy_table_entry_request import (
    DeleteTransitGatewayPolicyTableEntryRequest,
    DeleteTransitGatewayPolicyTableEntryRequestDict,
)
from .delete_transit_gateway_policy_table_entry_result import (
    DeleteTransitGatewayPolicyTableEntryResult,
    DeleteTransitGatewayPolicyTableEntryResultDict,
)
from .delete_transit_gateway_policy_table_request import (
    DeleteTransitGatewayPolicyTableRequest,
    DeleteTransitGatewayPolicyTableRequestDict,
)
from .delete_transit_gateway_policy_table_result import (
    DeleteTransitGatewayPolicyTableResult,
    DeleteTransitGatewayPolicyTableResultDict,
)
from .delete_transit_gateway_prefix_list_reference_request import (
    DeleteTransitGatewayPrefixListReferenceRequest,
    DeleteTransitGatewayPrefixListReferenceRequestDict,
)
from .delete_transit_gateway_prefix_list_reference_result import (
    DeleteTransitGatewayPrefixListReferenceResult,
    DeleteTransitGatewayPrefixListReferenceResultDict,
)
from .delete_transit_gateway_request import DeleteTransitGatewayRequest, DeleteTransitGatewayRequestDict
from .delete_transit_gateway_result import DeleteTransitGatewayResult, DeleteTransitGatewayResultDict
from .delete_transit_gateway_route_request import DeleteTransitGatewayRouteRequest, DeleteTransitGatewayRouteRequestDict
from .delete_transit_gateway_route_result import DeleteTransitGatewayRouteResult, DeleteTransitGatewayRouteResultDict
from .delete_transit_gateway_route_table_announcement_request import (
    DeleteTransitGatewayRouteTableAnnouncementRequest,
    DeleteTransitGatewayRouteTableAnnouncementRequestDict,
)
from .delete_transit_gateway_route_table_announcement_result import (
    DeleteTransitGatewayRouteTableAnnouncementResult,
    DeleteTransitGatewayRouteTableAnnouncementResultDict,
)
from .delete_transit_gateway_route_table_request import (
    DeleteTransitGatewayRouteTableRequest,
    DeleteTransitGatewayRouteTableRequestDict,
)
from .delete_transit_gateway_route_table_result import (
    DeleteTransitGatewayRouteTableResult,
    DeleteTransitGatewayRouteTableResultDict,
)
from .delete_transit_gateway_vpc_attachment_request import (
    DeleteTransitGatewayVpcAttachmentRequest,
    DeleteTransitGatewayVpcAttachmentRequestDict,
)
from .delete_transit_gateway_vpc_attachment_result import (
    DeleteTransitGatewayVpcAttachmentResult,
    DeleteTransitGatewayVpcAttachmentResultDict,
)
from .delete_verified_access_endpoint_request import (
    DeleteVerifiedAccessEndpointRequest,
    DeleteVerifiedAccessEndpointRequestDict,
)
from .delete_verified_access_endpoint_result import (
    DeleteVerifiedAccessEndpointResult,
    DeleteVerifiedAccessEndpointResultDict,
)
from .delete_verified_access_group_request import DeleteVerifiedAccessGroupRequest, DeleteVerifiedAccessGroupRequestDict
from .delete_verified_access_group_result import DeleteVerifiedAccessGroupResult, DeleteVerifiedAccessGroupResultDict
from .delete_verified_access_instance_request import (
    DeleteVerifiedAccessInstanceRequest,
    DeleteVerifiedAccessInstanceRequestDict,
)
from .delete_verified_access_instance_result import (
    DeleteVerifiedAccessInstanceResult,
    DeleteVerifiedAccessInstanceResultDict,
)
from .delete_verified_access_trust_provider_request import (
    DeleteVerifiedAccessTrustProviderRequest,
    DeleteVerifiedAccessTrustProviderRequestDict,
)
from .delete_verified_access_trust_provider_result import (
    DeleteVerifiedAccessTrustProviderResult,
    DeleteVerifiedAccessTrustProviderResultDict,
)
from .delete_volume_request import DeleteVolumeRequest, DeleteVolumeRequestDict
from .delete_vpc_block_public_access_exclusion_request import (
    DeleteVpcBlockPublicAccessExclusionRequest,
    DeleteVpcBlockPublicAccessExclusionRequestDict,
)
from .delete_vpc_block_public_access_exclusion_result import (
    DeleteVpcBlockPublicAccessExclusionResult,
    DeleteVpcBlockPublicAccessExclusionResultDict,
)
from .delete_vpc_encryption_control_request import (
    DeleteVpcEncryptionControlRequest,
    DeleteVpcEncryptionControlRequestDict,
)
from .delete_vpc_encryption_control_result import DeleteVpcEncryptionControlResult, DeleteVpcEncryptionControlResultDict
from .delete_vpc_endpoint_connection_notifications_request import (
    DeleteVpcEndpointConnectionNotificationsRequest,
    DeleteVpcEndpointConnectionNotificationsRequestDict,
)
from .delete_vpc_endpoint_connection_notifications_result import (
    DeleteVpcEndpointConnectionNotificationsResult,
    DeleteVpcEndpointConnectionNotificationsResultDict,
)
from .delete_vpc_endpoint_service_configurations_request import (
    DeleteVpcEndpointServiceConfigurationsRequest,
    DeleteVpcEndpointServiceConfigurationsRequestDict,
)
from .delete_vpc_endpoint_service_configurations_result import (
    DeleteVpcEndpointServiceConfigurationsResult,
    DeleteVpcEndpointServiceConfigurationsResultDict,
)
from .delete_vpc_endpoints_request import DeleteVpcEndpointsRequest, DeleteVpcEndpointsRequestDict
from .delete_vpc_endpoints_result import DeleteVpcEndpointsResult, DeleteVpcEndpointsResultDict
from .delete_vpc_peering_connection_request import (
    DeleteVpcPeeringConnectionRequest,
    DeleteVpcPeeringConnectionRequestDict,
)
from .delete_vpc_peering_connection_result import DeleteVpcPeeringConnectionResult, DeleteVpcPeeringConnectionResultDict
from .delete_vpc_request import DeleteVpcRequest, DeleteVpcRequestDict
from .delete_vpn_concentrator_request import DeleteVpnConcentratorRequest, DeleteVpnConcentratorRequestDict
from .delete_vpn_concentrator_result import DeleteVpnConcentratorResult, DeleteVpnConcentratorResultDict
from .delete_vpn_connection_request import DeleteVpnConnectionRequest, DeleteVpnConnectionRequestDict
from .delete_vpn_connection_route_request import DeleteVpnConnectionRouteRequest, DeleteVpnConnectionRouteRequestDict
from .delete_vpn_gateway_request import DeleteVpnGatewayRequest, DeleteVpnGatewayRequestDict
from .deprecation_time_condition import DeprecationTimeCondition, DeprecationTimeConditionDict
from .deprecation_time_condition_request import DeprecationTimeConditionRequest, DeprecationTimeConditionRequestDict
from .deprovision_byoip_cidr_request import DeprovisionByoipCidrRequest, DeprovisionByoipCidrRequestDict
from .deprovision_byoip_cidr_result import DeprovisionByoipCidrResult, DeprovisionByoipCidrResultDict
from .deprovision_ipam_byoasn_request import DeprovisionIpamByoasnRequest, DeprovisionIpamByoasnRequestDict
from .deprovision_ipam_byoasn_result import DeprovisionIpamByoasnResult, DeprovisionIpamByoasnResultDict
from .deprovision_ipam_pool_cidr_request import DeprovisionIpamPoolCidrRequest, DeprovisionIpamPoolCidrRequestDict
from .deprovision_ipam_pool_cidr_result import DeprovisionIpamPoolCidrResult, DeprovisionIpamPoolCidrResultDict
from .deprovision_public_ipv4_pool_cidr_request import (
    DeprovisionPublicIpv4PoolCidrRequest,
    DeprovisionPublicIpv4PoolCidrRequestDict,
)
from .deprovision_public_ipv4_pool_cidr_result import (
    DeprovisionPublicIpv4PoolCidrResult,
    DeprovisionPublicIpv4PoolCidrResultDict,
)
from .deregister_image_request import DeregisterImageRequest, DeregisterImageRequestDict
from .deregister_image_result import DeregisterImageResult, DeregisterImageResultDict
from .deregister_instance_event_notification_attributes_request import (
    DeregisterInstanceEventNotificationAttributesRequest,
    DeregisterInstanceEventNotificationAttributesRequestDict,
)
from .deregister_instance_event_notification_attributes_result import (
    DeregisterInstanceEventNotificationAttributesResult,
    DeregisterInstanceEventNotificationAttributesResultDict,
)
from .deregister_instance_tag_attribute_request import (
    DeregisterInstanceTagAttributeRequest,
    DeregisterInstanceTagAttributeRequestDict,
)
from .deregister_transit_gateway_multicast_group_members_request import (
    DeregisterTransitGatewayMulticastGroupMembersRequest,
    DeregisterTransitGatewayMulticastGroupMembersRequestDict,
)
from .deregister_transit_gateway_multicast_group_members_result import (
    DeregisterTransitGatewayMulticastGroupMembersResult,
    DeregisterTransitGatewayMulticastGroupMembersResultDict,
)
from .deregister_transit_gateway_multicast_group_sources_request import (
    DeregisterTransitGatewayMulticastGroupSourcesRequest,
    DeregisterTransitGatewayMulticastGroupSourcesRequestDict,
)
from .deregister_transit_gateway_multicast_group_sources_result import (
    DeregisterTransitGatewayMulticastGroupSourcesResult,
    DeregisterTransitGatewayMulticastGroupSourcesResultDict,
)
from .describe_account_attributes_request import DescribeAccountAttributesRequest, DescribeAccountAttributesRequestDict
from .describe_account_attributes_result import DescribeAccountAttributesResult, DescribeAccountAttributesResultDict
from .describe_account_vpc_encryption_control_request import (
    DescribeAccountVpcEncryptionControlRequest,
    DescribeAccountVpcEncryptionControlRequestDict,
)
from .describe_account_vpc_encryption_control_result import (
    DescribeAccountVpcEncryptionControlResult,
    DescribeAccountVpcEncryptionControlResultDict,
)
from .describe_address_transfers_request import DescribeAddressTransfersRequest, DescribeAddressTransfersRequestDict
from .describe_address_transfers_result import DescribeAddressTransfersResult, DescribeAddressTransfersResultDict
from .describe_addresses_attribute_request import (
    DescribeAddressesAttributeRequest,
    DescribeAddressesAttributeRequestDict,
)
from .describe_addresses_attribute_result import DescribeAddressesAttributeResult, DescribeAddressesAttributeResultDict
from .describe_addresses_request import DescribeAddressesRequest, DescribeAddressesRequestDict
from .describe_addresses_result import DescribeAddressesResult, DescribeAddressesResultDict
from .describe_aggregate_id_format_request import DescribeAggregateIdFormatRequest, DescribeAggregateIdFormatRequestDict
from .describe_aggregate_id_format_result import DescribeAggregateIdFormatResult, DescribeAggregateIdFormatResultDict
from .describe_application_status_check_associations_request import (
    DescribeApplicationStatusCheckAssociationsRequest,
    DescribeApplicationStatusCheckAssociationsRequestDict,
)
from .describe_application_status_check_associations_result import (
    DescribeApplicationStatusCheckAssociationsResult,
    DescribeApplicationStatusCheckAssociationsResultDict,
)
from .describe_application_status_checks_request import (
    DescribeApplicationStatusChecksRequest,
    DescribeApplicationStatusChecksRequestDict,
)
from .describe_application_status_checks_result import (
    DescribeApplicationStatusChecksResult,
    DescribeApplicationStatusChecksResultDict,
)
from .describe_application_status_request import DescribeApplicationStatusRequest, DescribeApplicationStatusRequestDict
from .describe_application_status_result import DescribeApplicationStatusResult, DescribeApplicationStatusResultDict
from .describe_availability_zones_request import DescribeAvailabilityZonesRequest, DescribeAvailabilityZonesRequestDict
from .describe_availability_zones_result import DescribeAvailabilityZonesResult, DescribeAvailabilityZonesResultDict
from .describe_aws_network_performance_metric_subscriptions_request import (
    DescribeAwsNetworkPerformanceMetricSubscriptionsRequest,
    DescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict,
)
from .describe_aws_network_performance_metric_subscriptions_result import (
    DescribeAwsNetworkPerformanceMetricSubscriptionsResult,
    DescribeAwsNetworkPerformanceMetricSubscriptionsResultDict,
)
from .describe_bundle_tasks_request import DescribeBundleTasksRequest, DescribeBundleTasksRequestDict
from .describe_bundle_tasks_result import DescribeBundleTasksResult, DescribeBundleTasksResultDict
from .describe_byoip_cidrs_request import DescribeByoipCidrsRequest, DescribeByoipCidrsRequestDict
from .describe_byoip_cidrs_result import DescribeByoipCidrsResult, DescribeByoipCidrsResultDict
from .describe_capacity_block_extension_history_request import (
    DescribeCapacityBlockExtensionHistoryRequest,
    DescribeCapacityBlockExtensionHistoryRequestDict,
)
from .describe_capacity_block_extension_history_result import (
    DescribeCapacityBlockExtensionHistoryResult,
    DescribeCapacityBlockExtensionHistoryResultDict,
)
from .describe_capacity_block_extension_offerings_request import (
    DescribeCapacityBlockExtensionOfferingsRequest,
    DescribeCapacityBlockExtensionOfferingsRequestDict,
)
from .describe_capacity_block_extension_offerings_result import (
    DescribeCapacityBlockExtensionOfferingsResult,
    DescribeCapacityBlockExtensionOfferingsResultDict,
)
from .describe_capacity_block_offerings_request import (
    DescribeCapacityBlockOfferingsRequest,
    DescribeCapacityBlockOfferingsRequestDict,
)
from .describe_capacity_block_offerings_result import (
    DescribeCapacityBlockOfferingsResult,
    DescribeCapacityBlockOfferingsResultDict,
)
from .describe_capacity_block_status_request import (
    DescribeCapacityBlockStatusRequest,
    DescribeCapacityBlockStatusRequestDict,
)
from .describe_capacity_block_status_result import (
    DescribeCapacityBlockStatusResult,
    DescribeCapacityBlockStatusResultDict,
)
from .describe_capacity_blocks_request import DescribeCapacityBlocksRequest, DescribeCapacityBlocksRequestDict
from .describe_capacity_blocks_result import DescribeCapacityBlocksResult, DescribeCapacityBlocksResultDict
from .describe_capacity_manager_data_exports_request import (
    DescribeCapacityManagerDataExportsRequest,
    DescribeCapacityManagerDataExportsRequestDict,
)
from .describe_capacity_manager_data_exports_result import (
    DescribeCapacityManagerDataExportsResult,
    DescribeCapacityManagerDataExportsResultDict,
)
from .describe_capacity_reservation_billing_requests_request import (
    DescribeCapacityReservationBillingRequestsRequest,
    DescribeCapacityReservationBillingRequestsRequestDict,
)
from .describe_capacity_reservation_billing_requests_result import (
    DescribeCapacityReservationBillingRequestsResult,
    DescribeCapacityReservationBillingRequestsResultDict,
)
from .describe_capacity_reservation_cancellation_quotes_request import (
    DescribeCapacityReservationCancellationQuotesRequest,
    DescribeCapacityReservationCancellationQuotesRequestDict,
)
from .describe_capacity_reservation_cancellation_quotes_result import (
    DescribeCapacityReservationCancellationQuotesResult,
    DescribeCapacityReservationCancellationQuotesResultDict,
)
from .describe_capacity_reservation_date_change_quotes_request import (
    DescribeCapacityReservationDateChangeQuotesRequest,
    DescribeCapacityReservationDateChangeQuotesRequestDict,
)
from .describe_capacity_reservation_date_change_quotes_result import (
    DescribeCapacityReservationDateChangeQuotesResult,
    DescribeCapacityReservationDateChangeQuotesResultDict,
)
from .describe_capacity_reservation_fleets_request import (
    DescribeCapacityReservationFleetsRequest,
    DescribeCapacityReservationFleetsRequestDict,
)
from .describe_capacity_reservation_fleets_result import (
    DescribeCapacityReservationFleetsResult,
    DescribeCapacityReservationFleetsResultDict,
)
from .describe_capacity_reservation_topology_request import (
    DescribeCapacityReservationTopologyRequest,
    DescribeCapacityReservationTopologyRequestDict,
)
from .describe_capacity_reservation_topology_result import (
    DescribeCapacityReservationTopologyResult,
    DescribeCapacityReservationTopologyResultDict,
)
from .describe_capacity_reservations_request import (
    DescribeCapacityReservationsRequest,
    DescribeCapacityReservationsRequestDict,
)
from .describe_capacity_reservations_result import (
    DescribeCapacityReservationsResult,
    DescribeCapacityReservationsResultDict,
)
from .describe_carrier_gateways_request import DescribeCarrierGatewaysRequest, DescribeCarrierGatewaysRequestDict
from .describe_carrier_gateways_result import DescribeCarrierGatewaysResult, DescribeCarrierGatewaysResultDict
from .describe_classic_link_instances_request import (
    DescribeClassicLinkInstancesRequest,
    DescribeClassicLinkInstancesRequestDict,
)
from .describe_classic_link_instances_result import (
    DescribeClassicLinkInstancesResult,
    DescribeClassicLinkInstancesResultDict,
)
from .describe_client_vpn_authorization_rules_request import (
    DescribeClientVpnAuthorizationRulesRequest,
    DescribeClientVpnAuthorizationRulesRequestDict,
)
from .describe_client_vpn_authorization_rules_result import (
    DescribeClientVpnAuthorizationRulesResult,
    DescribeClientVpnAuthorizationRulesResultDict,
)
from .describe_client_vpn_connections_request import (
    DescribeClientVpnConnectionsRequest,
    DescribeClientVpnConnectionsRequestDict,
)
from .describe_client_vpn_connections_result import (
    DescribeClientVpnConnectionsResult,
    DescribeClientVpnConnectionsResultDict,
)
from .describe_client_vpn_endpoints_request import (
    DescribeClientVpnEndpointsRequest,
    DescribeClientVpnEndpointsRequestDict,
)
from .describe_client_vpn_endpoints_result import DescribeClientVpnEndpointsResult, DescribeClientVpnEndpointsResultDict
from .describe_client_vpn_routes_request import DescribeClientVpnRoutesRequest, DescribeClientVpnRoutesRequestDict
from .describe_client_vpn_routes_result import DescribeClientVpnRoutesResult, DescribeClientVpnRoutesResultDict
from .describe_client_vpn_target_networks_request import (
    DescribeClientVpnTargetNetworksRequest,
    DescribeClientVpnTargetNetworksRequestDict,
)
from .describe_client_vpn_target_networks_result import (
    DescribeClientVpnTargetNetworksResult,
    DescribeClientVpnTargetNetworksResultDict,
)
from .describe_coip_pools_request import DescribeCoipPoolsRequest, DescribeCoipPoolsRequestDict
from .describe_coip_pools_result import DescribeCoipPoolsResult, DescribeCoipPoolsResultDict
from .describe_conversion_tasks_request import DescribeConversionTasksRequest, DescribeConversionTasksRequestDict
from .describe_conversion_tasks_result import DescribeConversionTasksResult, DescribeConversionTasksResultDict
from .describe_customer_gateways_request import DescribeCustomerGatewaysRequest, DescribeCustomerGatewaysRequestDict
from .describe_customer_gateways_result import DescribeCustomerGatewaysResult, DescribeCustomerGatewaysResultDict
from .describe_declarative_policies_reports_request import (
    DescribeDeclarativePoliciesReportsRequest,
    DescribeDeclarativePoliciesReportsRequestDict,
)
from .describe_declarative_policies_reports_result import (
    DescribeDeclarativePoliciesReportsResult,
    DescribeDeclarativePoliciesReportsResultDict,
)
from .describe_dhcp_options_request import DescribeDhcpOptionsRequest, DescribeDhcpOptionsRequestDict
from .describe_dhcp_options_result import DescribeDhcpOptionsResult, DescribeDhcpOptionsResultDict
from .describe_egress_only_internet_gateways_request import (
    DescribeEgressOnlyInternetGatewaysRequest,
    DescribeEgressOnlyInternetGatewaysRequestDict,
)
from .describe_egress_only_internet_gateways_result import (
    DescribeEgressOnlyInternetGatewaysResult,
    DescribeEgressOnlyInternetGatewaysResultDict,
)
from .describe_elastic_gpus_request import DescribeElasticGpusRequest, DescribeElasticGpusRequestDict
from .describe_elastic_gpus_result import DescribeElasticGpusResult, DescribeElasticGpusResultDict
from .describe_export_image_tasks_request import DescribeExportImageTasksRequest, DescribeExportImageTasksRequestDict
from .describe_export_image_tasks_result import DescribeExportImageTasksResult, DescribeExportImageTasksResultDict
from .describe_export_tasks_request import DescribeExportTasksRequest, DescribeExportTasksRequestDict
from .describe_export_tasks_result import DescribeExportTasksResult, DescribeExportTasksResultDict
from .describe_fast_launch_images_request import DescribeFastLaunchImagesRequest, DescribeFastLaunchImagesRequestDict
from .describe_fast_launch_images_result import DescribeFastLaunchImagesResult, DescribeFastLaunchImagesResultDict
from .describe_fast_launch_images_success_item import (
    DescribeFastLaunchImagesSuccessItem,
    DescribeFastLaunchImagesSuccessItemDict,
)
from .describe_fast_snapshot_restore_success_item import (
    DescribeFastSnapshotRestoreSuccessItem,
    DescribeFastSnapshotRestoreSuccessItemDict,
)
from .describe_fast_snapshot_restores_request import (
    DescribeFastSnapshotRestoresRequest,
    DescribeFastSnapshotRestoresRequestDict,
)
from .describe_fast_snapshot_restores_result import (
    DescribeFastSnapshotRestoresResult,
    DescribeFastSnapshotRestoresResultDict,
)
from .describe_fleet_error import DescribeFleetError, DescribeFleetErrorDict
from .describe_fleet_history_request import DescribeFleetHistoryRequest, DescribeFleetHistoryRequestDict
from .describe_fleet_history_result import DescribeFleetHistoryResult, DescribeFleetHistoryResultDict
from .describe_fleet_instances_request import DescribeFleetInstancesRequest, DescribeFleetInstancesRequestDict
from .describe_fleet_instances_result import DescribeFleetInstancesResult, DescribeFleetInstancesResultDict
from .describe_fleets_instances import DescribeFleetsInstances, DescribeFleetsInstancesDict
from .describe_fleets_request import DescribeFleetsRequest, DescribeFleetsRequestDict
from .describe_fleets_result import DescribeFleetsResult, DescribeFleetsResultDict
from .describe_flow_logs_request import DescribeFlowLogsRequest, DescribeFlowLogsRequestDict
from .describe_flow_logs_result import DescribeFlowLogsResult, DescribeFlowLogsResultDict
from .describe_fpga_image_attribute_request import (
    DescribeFpgaImageAttributeRequest,
    DescribeFpgaImageAttributeRequestDict,
)
from .describe_fpga_image_attribute_result import DescribeFpgaImageAttributeResult, DescribeFpgaImageAttributeResultDict
from .describe_fpga_images_request import DescribeFpgaImagesRequest, DescribeFpgaImagesRequestDict
from .describe_fpga_images_result import DescribeFpgaImagesResult, DescribeFpgaImagesResultDict
from .describe_host_reservation_offerings_request import (
    DescribeHostReservationOfferingsRequest,
    DescribeHostReservationOfferingsRequestDict,
)
from .describe_host_reservation_offerings_result import (
    DescribeHostReservationOfferingsResult,
    DescribeHostReservationOfferingsResultDict,
)
from .describe_host_reservations_request import DescribeHostReservationsRequest, DescribeHostReservationsRequestDict
from .describe_host_reservations_result import DescribeHostReservationsResult, DescribeHostReservationsResultDict
from .describe_hosts_request import DescribeHostsRequest, DescribeHostsRequestDict
from .describe_hosts_result import DescribeHostsResult, DescribeHostsResultDict
from .describe_iam_instance_profile_associations_request import (
    DescribeIamInstanceProfileAssociationsRequest,
    DescribeIamInstanceProfileAssociationsRequestDict,
)
from .describe_iam_instance_profile_associations_result import (
    DescribeIamInstanceProfileAssociationsResult,
    DescribeIamInstanceProfileAssociationsResultDict,
)
from .describe_id_format_request import DescribeIdFormatRequest, DescribeIdFormatRequestDict
from .describe_id_format_result import DescribeIdFormatResult, DescribeIdFormatResultDict
from .describe_identity_id_format_request import DescribeIdentityIdFormatRequest, DescribeIdentityIdFormatRequestDict
from .describe_identity_id_format_result import DescribeIdentityIdFormatResult, DescribeIdentityIdFormatResultDict
from .describe_image_attribute_request import DescribeImageAttributeRequest, DescribeImageAttributeRequestDict
from .describe_image_references_request import DescribeImageReferencesRequest, DescribeImageReferencesRequestDict
from .describe_image_references_result import DescribeImageReferencesResult, DescribeImageReferencesResultDict
from .describe_image_usage_report_entries_request import (
    DescribeImageUsageReportEntriesRequest,
    DescribeImageUsageReportEntriesRequestDict,
)
from .describe_image_usage_report_entries_result import (
    DescribeImageUsageReportEntriesResult,
    DescribeImageUsageReportEntriesResultDict,
)
from .describe_image_usage_reports_request import DescribeImageUsageReportsRequest, DescribeImageUsageReportsRequestDict
from .describe_image_usage_reports_result import DescribeImageUsageReportsResult, DescribeImageUsageReportsResultDict
from .describe_images_request import DescribeImagesRequest, DescribeImagesRequestDict
from .describe_images_result import DescribeImagesResult, DescribeImagesResultDict
from .describe_import_image_tasks_request import DescribeImportImageTasksRequest, DescribeImportImageTasksRequestDict
from .describe_import_image_tasks_result import DescribeImportImageTasksResult, DescribeImportImageTasksResultDict
from .describe_import_snapshot_tasks_request import (
    DescribeImportSnapshotTasksRequest,
    DescribeImportSnapshotTasksRequestDict,
)
from .describe_import_snapshot_tasks_result import (
    DescribeImportSnapshotTasksResult,
    DescribeImportSnapshotTasksResultDict,
)
from .describe_instance_attribute_request import DescribeInstanceAttributeRequest, DescribeInstanceAttributeRequestDict
from .describe_instance_connect_endpoints_request import (
    DescribeInstanceConnectEndpointsRequest,
    DescribeInstanceConnectEndpointsRequestDict,
)
from .describe_instance_connect_endpoints_result import (
    DescribeInstanceConnectEndpointsResult,
    DescribeInstanceConnectEndpointsResultDict,
)
from .describe_instance_credit_specifications_request import (
    DescribeInstanceCreditSpecificationsRequest,
    DescribeInstanceCreditSpecificationsRequestDict,
)
from .describe_instance_credit_specifications_result import (
    DescribeInstanceCreditSpecificationsResult,
    DescribeInstanceCreditSpecificationsResultDict,
)
from .describe_instance_event_notification_attributes_request import (
    DescribeInstanceEventNotificationAttributesRequest,
    DescribeInstanceEventNotificationAttributesRequestDict,
)
from .describe_instance_event_notification_attributes_result import (
    DescribeInstanceEventNotificationAttributesResult,
    DescribeInstanceEventNotificationAttributesResultDict,
)
from .describe_instance_event_windows_request import (
    DescribeInstanceEventWindowsRequest,
    DescribeInstanceEventWindowsRequestDict,
)
from .describe_instance_event_windows_result import (
    DescribeInstanceEventWindowsResult,
    DescribeInstanceEventWindowsResultDict,
)
from .describe_instance_image_metadata_request import (
    DescribeInstanceImageMetadataRequest,
    DescribeInstanceImageMetadataRequestDict,
)
from .describe_instance_image_metadata_result import (
    DescribeInstanceImageMetadataResult,
    DescribeInstanceImageMetadataResultDict,
)
from .describe_instance_sql_ha_history_states_request import (
    DescribeInstanceSqlHaHistoryStatesRequest,
    DescribeInstanceSqlHaHistoryStatesRequestDict,
)
from .describe_instance_sql_ha_history_states_result import (
    DescribeInstanceSqlHaHistoryStatesResult,
    DescribeInstanceSqlHaHistoryStatesResultDict,
)
from .describe_instance_sql_ha_states_request import (
    DescribeInstanceSqlHaStatesRequest,
    DescribeInstanceSqlHaStatesRequestDict,
)
from .describe_instance_sql_ha_states_result import (
    DescribeInstanceSqlHaStatesResult,
    DescribeInstanceSqlHaStatesResultDict,
)
from .describe_instance_status_request import DescribeInstanceStatusRequest, DescribeInstanceStatusRequestDict
from .describe_instance_status_result import DescribeInstanceStatusResult, DescribeInstanceStatusResultDict
from .describe_instance_topology_request import DescribeInstanceTopologyRequest, DescribeInstanceTopologyRequestDict
from .describe_instance_topology_result import DescribeInstanceTopologyResult, DescribeInstanceTopologyResultDict
from .describe_instance_type_offerings_request import (
    DescribeInstanceTypeOfferingsRequest,
    DescribeInstanceTypeOfferingsRequestDict,
)
from .describe_instance_type_offerings_result import (
    DescribeInstanceTypeOfferingsResult,
    DescribeInstanceTypeOfferingsResultDict,
)
from .describe_instance_types_request import DescribeInstanceTypesRequest, DescribeInstanceTypesRequestDict
from .describe_instance_types_result import DescribeInstanceTypesResult, DescribeInstanceTypesResultDict
from .describe_instances_request import DescribeInstancesRequest, DescribeInstancesRequestDict
from .describe_instances_result import DescribeInstancesResult, DescribeInstancesResultDict
from .describe_internet_gateways_request import DescribeInternetGatewaysRequest, DescribeInternetGatewaysRequestDict
from .describe_internet_gateways_result import DescribeInternetGatewaysResult, DescribeInternetGatewaysResultDict
from .describe_ipam_byoasn_request import DescribeIpamByoasnRequest, DescribeIpamByoasnRequestDict
from .describe_ipam_byoasn_result import DescribeIpamByoasnResult, DescribeIpamByoasnResultDict
from .describe_ipam_external_resource_verification_tokens_request import (
    DescribeIpamExternalResourceVerificationTokensRequest,
    DescribeIpamExternalResourceVerificationTokensRequestDict,
)
from .describe_ipam_external_resource_verification_tokens_result import (
    DescribeIpamExternalResourceVerificationTokensResult,
    DescribeIpamExternalResourceVerificationTokensResultDict,
)
from .describe_ipam_internet_registry_associations_request import (
    DescribeIpamInternetRegistryAssociationsRequest,
    DescribeIpamInternetRegistryAssociationsRequestDict,
)
from .describe_ipam_internet_registry_associations_result import (
    DescribeIpamInternetRegistryAssociationsResult,
    DescribeIpamInternetRegistryAssociationsResultDict,
)
from .describe_ipam_policies_request import DescribeIpamPoliciesRequest, DescribeIpamPoliciesRequestDict
from .describe_ipam_policies_result import DescribeIpamPoliciesResult, DescribeIpamPoliciesResultDict
from .describe_ipam_pool_allocations_request import (
    DescribeIpamPoolAllocationsRequest,
    DescribeIpamPoolAllocationsRequestDict,
)
from .describe_ipam_pool_allocations_result import (
    DescribeIpamPoolAllocationsResult,
    DescribeIpamPoolAllocationsResultDict,
)
from .describe_ipam_pools_request import DescribeIpamPoolsRequest, DescribeIpamPoolsRequestDict
from .describe_ipam_pools_result import DescribeIpamPoolsResult, DescribeIpamPoolsResultDict
from .describe_ipam_prefix_list_resolver_targets_request import (
    DescribeIpamPrefixListResolverTargetsRequest,
    DescribeIpamPrefixListResolverTargetsRequestDict,
)
from .describe_ipam_prefix_list_resolver_targets_result import (
    DescribeIpamPrefixListResolverTargetsResult,
    DescribeIpamPrefixListResolverTargetsResultDict,
)
from .describe_ipam_prefix_list_resolvers_request import (
    DescribeIpamPrefixListResolversRequest,
    DescribeIpamPrefixListResolversRequestDict,
)
from .describe_ipam_prefix_list_resolvers_result import (
    DescribeIpamPrefixListResolversResult,
    DescribeIpamPrefixListResolversResultDict,
)
from .describe_ipam_resource_discoveries_request import (
    DescribeIpamResourceDiscoveriesRequest,
    DescribeIpamResourceDiscoveriesRequestDict,
)
from .describe_ipam_resource_discoveries_result import (
    DescribeIpamResourceDiscoveriesResult,
    DescribeIpamResourceDiscoveriesResultDict,
)
from .describe_ipam_resource_discovery_associations_request import (
    DescribeIpamResourceDiscoveryAssociationsRequest,
    DescribeIpamResourceDiscoveryAssociationsRequestDict,
)
from .describe_ipam_resource_discovery_associations_result import (
    DescribeIpamResourceDiscoveryAssociationsResult,
    DescribeIpamResourceDiscoveryAssociationsResultDict,
)
from .describe_ipam_scopes_request import DescribeIpamScopesRequest, DescribeIpamScopesRequestDict
from .describe_ipam_scopes_result import DescribeIpamScopesResult, DescribeIpamScopesResultDict
from .describe_ipams_request import DescribeIpamsRequest, DescribeIpamsRequestDict
from .describe_ipams_result import DescribeIpamsResult, DescribeIpamsResultDict
from .describe_ipv6_pools_request import DescribeIpv6PoolsRequest, DescribeIpv6PoolsRequestDict
from .describe_ipv6_pools_result import DescribeIpv6PoolsResult, DescribeIpv6PoolsResultDict
from .describe_key_pairs_request import DescribeKeyPairsRequest, DescribeKeyPairsRequestDict
from .describe_key_pairs_result import DescribeKeyPairsResult, DescribeKeyPairsResultDict
from .describe_launch_template_versions_request import (
    DescribeLaunchTemplateVersionsRequest,
    DescribeLaunchTemplateVersionsRequestDict,
)
from .describe_launch_template_versions_result import (
    DescribeLaunchTemplateVersionsResult,
    DescribeLaunchTemplateVersionsResultDict,
)
from .describe_launch_templates_request import DescribeLaunchTemplatesRequest, DescribeLaunchTemplatesRequestDict
from .describe_launch_templates_result import DescribeLaunchTemplatesResult, DescribeLaunchTemplatesResultDict
from .describe_local_gateway_route_table_virtual_interface_group_associations_request import (
    DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest,
    DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict,
)
from .describe_local_gateway_route_table_virtual_interface_group_associations_result import (
    DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsResult,
    DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsResultDict,
)
from .describe_local_gateway_route_table_vpc_associations_request import (
    DescribeLocalGatewayRouteTableVpcAssociationsRequest,
    DescribeLocalGatewayRouteTableVpcAssociationsRequestDict,
)
from .describe_local_gateway_route_table_vpc_associations_result import (
    DescribeLocalGatewayRouteTableVpcAssociationsResult,
    DescribeLocalGatewayRouteTableVpcAssociationsResultDict,
)
from .describe_local_gateway_route_tables_request import (
    DescribeLocalGatewayRouteTablesRequest,
    DescribeLocalGatewayRouteTablesRequestDict,
)
from .describe_local_gateway_route_tables_result import (
    DescribeLocalGatewayRouteTablesResult,
    DescribeLocalGatewayRouteTablesResultDict,
)
from .describe_local_gateway_virtual_interface_groups_request import (
    DescribeLocalGatewayVirtualInterfaceGroupsRequest,
    DescribeLocalGatewayVirtualInterfaceGroupsRequestDict,
)
from .describe_local_gateway_virtual_interface_groups_result import (
    DescribeLocalGatewayVirtualInterfaceGroupsResult,
    DescribeLocalGatewayVirtualInterfaceGroupsResultDict,
)
from .describe_local_gateway_virtual_interfaces_request import (
    DescribeLocalGatewayVirtualInterfacesRequest,
    DescribeLocalGatewayVirtualInterfacesRequestDict,
)
from .describe_local_gateway_virtual_interfaces_result import (
    DescribeLocalGatewayVirtualInterfacesResult,
    DescribeLocalGatewayVirtualInterfacesResultDict,
)
from .describe_local_gateways_request import DescribeLocalGatewaysRequest, DescribeLocalGatewaysRequestDict
from .describe_local_gateways_result import DescribeLocalGatewaysResult, DescribeLocalGatewaysResultDict
from .describe_locked_snapshots_request import DescribeLockedSnapshotsRequest, DescribeLockedSnapshotsRequestDict
from .describe_locked_snapshots_result import DescribeLockedSnapshotsResult, DescribeLockedSnapshotsResultDict
from .describe_mac_hosts_request import DescribeMacHostsRequest, DescribeMacHostsRequestDict
from .describe_mac_hosts_result import DescribeMacHostsResult, DescribeMacHostsResultDict
from .describe_mac_modification_tasks_request import (
    DescribeMacModificationTasksRequest,
    DescribeMacModificationTasksRequestDict,
)
from .describe_mac_modification_tasks_result import (
    DescribeMacModificationTasksResult,
    DescribeMacModificationTasksResultDict,
)
from .describe_managed_prefix_lists_request import (
    DescribeManagedPrefixListsRequest,
    DescribeManagedPrefixListsRequestDict,
)
from .describe_managed_prefix_lists_result import DescribeManagedPrefixListsResult, DescribeManagedPrefixListsResultDict
from .describe_moving_addresses_request import DescribeMovingAddressesRequest, DescribeMovingAddressesRequestDict
from .describe_moving_addresses_result import DescribeMovingAddressesResult, DescribeMovingAddressesResultDict
from .describe_nat_gateways_request import DescribeNatGatewaysRequest, DescribeNatGatewaysRequestDict
from .describe_nat_gateways_result import DescribeNatGatewaysResult, DescribeNatGatewaysResultDict
from .describe_network_acls_request import DescribeNetworkAclsRequest, DescribeNetworkAclsRequestDict
from .describe_network_acls_result import DescribeNetworkAclsResult, DescribeNetworkAclsResultDict
from .describe_network_insights_access_scope_analyses_request import (
    DescribeNetworkInsightsAccessScopeAnalysesRequest,
    DescribeNetworkInsightsAccessScopeAnalysesRequestDict,
)
from .describe_network_insights_access_scope_analyses_result import (
    DescribeNetworkInsightsAccessScopeAnalysesResult,
    DescribeNetworkInsightsAccessScopeAnalysesResultDict,
)
from .describe_network_insights_access_scopes_request import (
    DescribeNetworkInsightsAccessScopesRequest,
    DescribeNetworkInsightsAccessScopesRequestDict,
)
from .describe_network_insights_access_scopes_result import (
    DescribeNetworkInsightsAccessScopesResult,
    DescribeNetworkInsightsAccessScopesResultDict,
)
from .describe_network_insights_analyses_request import (
    DescribeNetworkInsightsAnalysesRequest,
    DescribeNetworkInsightsAnalysesRequestDict,
)
from .describe_network_insights_analyses_result import (
    DescribeNetworkInsightsAnalysesResult,
    DescribeNetworkInsightsAnalysesResultDict,
)
from .describe_network_insights_paths_request import (
    DescribeNetworkInsightsPathsRequest,
    DescribeNetworkInsightsPathsRequestDict,
)
from .describe_network_insights_paths_result import (
    DescribeNetworkInsightsPathsResult,
    DescribeNetworkInsightsPathsResultDict,
)
from .describe_network_interface_attribute_request import (
    DescribeNetworkInterfaceAttributeRequest,
    DescribeNetworkInterfaceAttributeRequestDict,
)
from .describe_network_interface_attribute_result import (
    DescribeNetworkInterfaceAttributeResult,
    DescribeNetworkInterfaceAttributeResultDict,
)
from .describe_network_interface_permissions_request import (
    DescribeNetworkInterfacePermissionsRequest,
    DescribeNetworkInterfacePermissionsRequestDict,
)
from .describe_network_interface_permissions_result import (
    DescribeNetworkInterfacePermissionsResult,
    DescribeNetworkInterfacePermissionsResultDict,
)
from .describe_network_interfaces_request import DescribeNetworkInterfacesRequest, DescribeNetworkInterfacesRequestDict
from .describe_network_interfaces_result import DescribeNetworkInterfacesResult, DescribeNetworkInterfacesResultDict
from .describe_outpost_lags_request import DescribeOutpostLagsRequest, DescribeOutpostLagsRequestDict
from .describe_outpost_lags_result import DescribeOutpostLagsResult, DescribeOutpostLagsResultDict
from .describe_placement_groups_request import DescribePlacementGroupsRequest, DescribePlacementGroupsRequestDict
from .describe_placement_groups_result import DescribePlacementGroupsResult, DescribePlacementGroupsResultDict
from .describe_prefix_lists_request import DescribePrefixListsRequest, DescribePrefixListsRequestDict
from .describe_prefix_lists_result import DescribePrefixListsResult, DescribePrefixListsResultDict
from .describe_principal_id_format_request import DescribePrincipalIdFormatRequest, DescribePrincipalIdFormatRequestDict
from .describe_principal_id_format_result import DescribePrincipalIdFormatResult, DescribePrincipalIdFormatResultDict
from .describe_public_ipv4_pools_request import DescribePublicIpv4PoolsRequest, DescribePublicIpv4PoolsRequestDict
from .describe_public_ipv4_pools_result import DescribePublicIpv4PoolsResult, DescribePublicIpv4PoolsResultDict
from .describe_regions_request import DescribeRegionsRequest, DescribeRegionsRequestDict
from .describe_regions_result import DescribeRegionsResult, DescribeRegionsResultDict
from .describe_replace_root_volume_tasks_request import (
    DescribeReplaceRootVolumeTasksRequest,
    DescribeReplaceRootVolumeTasksRequestDict,
)
from .describe_replace_root_volume_tasks_result import (
    DescribeReplaceRootVolumeTasksResult,
    DescribeReplaceRootVolumeTasksResultDict,
)
from .describe_reserved_instances_listings_request import (
    DescribeReservedInstancesListingsRequest,
    DescribeReservedInstancesListingsRequestDict,
)
from .describe_reserved_instances_listings_result import (
    DescribeReservedInstancesListingsResult,
    DescribeReservedInstancesListingsResultDict,
)
from .describe_reserved_instances_modifications_request import (
    DescribeReservedInstancesModificationsRequest,
    DescribeReservedInstancesModificationsRequestDict,
)
from .describe_reserved_instances_modifications_result import (
    DescribeReservedInstancesModificationsResult,
    DescribeReservedInstancesModificationsResultDict,
)
from .describe_reserved_instances_offerings_request import (
    DescribeReservedInstancesOfferingsRequest,
    DescribeReservedInstancesOfferingsRequestDict,
)
from .describe_reserved_instances_offerings_result import (
    DescribeReservedInstancesOfferingsResult,
    DescribeReservedInstancesOfferingsResultDict,
)
from .describe_reserved_instances_request import DescribeReservedInstancesRequest, DescribeReservedInstancesRequestDict
from .describe_reserved_instances_result import DescribeReservedInstancesResult, DescribeReservedInstancesResultDict
from .describe_route_server_endpoints_request import (
    DescribeRouteServerEndpointsRequest,
    DescribeRouteServerEndpointsRequestDict,
)
from .describe_route_server_endpoints_result import (
    DescribeRouteServerEndpointsResult,
    DescribeRouteServerEndpointsResultDict,
)
from .describe_route_server_peers_request import DescribeRouteServerPeersRequest, DescribeRouteServerPeersRequestDict
from .describe_route_server_peers_result import DescribeRouteServerPeersResult, DescribeRouteServerPeersResultDict
from .describe_route_servers_request import DescribeRouteServersRequest, DescribeRouteServersRequestDict
from .describe_route_servers_result import DescribeRouteServersResult, DescribeRouteServersResultDict
from .describe_route_tables_request import DescribeRouteTablesRequest, DescribeRouteTablesRequestDict
from .describe_route_tables_result import DescribeRouteTablesResult, DescribeRouteTablesResultDict
from .describe_scheduled_instance_availability_request import (
    DescribeScheduledInstanceAvailabilityRequest,
    DescribeScheduledInstanceAvailabilityRequestDict,
)
from .describe_scheduled_instance_availability_result import (
    DescribeScheduledInstanceAvailabilityResult,
    DescribeScheduledInstanceAvailabilityResultDict,
)
from .describe_scheduled_instances_request import (
    DescribeScheduledInstancesRequest,
    DescribeScheduledInstancesRequestDict,
)
from .describe_scheduled_instances_result import DescribeScheduledInstancesResult, DescribeScheduledInstancesResultDict
from .describe_secondary_interfaces_request import (
    DescribeSecondaryInterfacesRequest,
    DescribeSecondaryInterfacesRequestDict,
)
from .describe_secondary_interfaces_result import (
    DescribeSecondaryInterfacesResult,
    DescribeSecondaryInterfacesResultDict,
)
from .describe_secondary_networks_request import DescribeSecondaryNetworksRequest, DescribeSecondaryNetworksRequestDict
from .describe_secondary_networks_result import DescribeSecondaryNetworksResult, DescribeSecondaryNetworksResultDict
from .describe_secondary_subnets_request import DescribeSecondarySubnetsRequest, DescribeSecondarySubnetsRequestDict
from .describe_secondary_subnets_result import DescribeSecondarySubnetsResult, DescribeSecondarySubnetsResultDict
from .describe_security_group_references_request import (
    DescribeSecurityGroupReferencesRequest,
    DescribeSecurityGroupReferencesRequestDict,
)
from .describe_security_group_references_result import (
    DescribeSecurityGroupReferencesResult,
    DescribeSecurityGroupReferencesResultDict,
)
from .describe_security_group_rules_request import (
    DescribeSecurityGroupRulesRequest,
    DescribeSecurityGroupRulesRequestDict,
)
from .describe_security_group_rules_result import DescribeSecurityGroupRulesResult, DescribeSecurityGroupRulesResultDict
from .describe_security_group_vpc_associations_request import (
    DescribeSecurityGroupVpcAssociationsRequest,
    DescribeSecurityGroupVpcAssociationsRequestDict,
)
from .describe_security_group_vpc_associations_result import (
    DescribeSecurityGroupVpcAssociationsResult,
    DescribeSecurityGroupVpcAssociationsResultDict,
)
from .describe_security_groups_request import DescribeSecurityGroupsRequest, DescribeSecurityGroupsRequestDict
from .describe_security_groups_result import DescribeSecurityGroupsResult, DescribeSecurityGroupsResultDict
from .describe_service_link_virtual_interfaces_request import (
    DescribeServiceLinkVirtualInterfacesRequest,
    DescribeServiceLinkVirtualInterfacesRequestDict,
)
from .describe_service_link_virtual_interfaces_result import (
    DescribeServiceLinkVirtualInterfacesResult,
    DescribeServiceLinkVirtualInterfacesResultDict,
)
from .describe_snapshot_attribute_request import DescribeSnapshotAttributeRequest, DescribeSnapshotAttributeRequestDict
from .describe_snapshot_attribute_result import DescribeSnapshotAttributeResult, DescribeSnapshotAttributeResultDict
from .describe_snapshot_tier_status_request import (
    DescribeSnapshotTierStatusRequest,
    DescribeSnapshotTierStatusRequestDict,
)
from .describe_snapshot_tier_status_result import DescribeSnapshotTierStatusResult, DescribeSnapshotTierStatusResultDict
from .describe_snapshots_request import DescribeSnapshotsRequest, DescribeSnapshotsRequestDict
from .describe_snapshots_result import DescribeSnapshotsResult, DescribeSnapshotsResultDict
from .describe_spot_datafeed_subscription_request import (
    DescribeSpotDatafeedSubscriptionRequest,
    DescribeSpotDatafeedSubscriptionRequestDict,
)
from .describe_spot_datafeed_subscription_result import (
    DescribeSpotDatafeedSubscriptionResult,
    DescribeSpotDatafeedSubscriptionResultDict,
)
from .describe_spot_fleet_instances_request import (
    DescribeSpotFleetInstancesRequest,
    DescribeSpotFleetInstancesRequestDict,
)
from .describe_spot_fleet_instances_response import (
    DescribeSpotFleetInstancesResponse,
    DescribeSpotFleetInstancesResponseDict,
)
from .describe_spot_fleet_request_history_request import (
    DescribeSpotFleetRequestHistoryRequest,
    DescribeSpotFleetRequestHistoryRequestDict,
)
from .describe_spot_fleet_request_history_response import (
    DescribeSpotFleetRequestHistoryResponse,
    DescribeSpotFleetRequestHistoryResponseDict,
)
from .describe_spot_fleet_requests_request import DescribeSpotFleetRequestsRequest, DescribeSpotFleetRequestsRequestDict
from .describe_spot_fleet_requests_response import (
    DescribeSpotFleetRequestsResponse,
    DescribeSpotFleetRequestsResponseDict,
)
from .describe_spot_instance_requests_request import (
    DescribeSpotInstanceRequestsRequest,
    DescribeSpotInstanceRequestsRequestDict,
)
from .describe_spot_instance_requests_result import (
    DescribeSpotInstanceRequestsResult,
    DescribeSpotInstanceRequestsResultDict,
)
from .describe_spot_price_history_request import DescribeSpotPriceHistoryRequest, DescribeSpotPriceHistoryRequestDict
from .describe_spot_price_history_result import DescribeSpotPriceHistoryResult, DescribeSpotPriceHistoryResultDict
from .describe_stale_security_groups_request import (
    DescribeStaleSecurityGroupsRequest,
    DescribeStaleSecurityGroupsRequestDict,
)
from .describe_stale_security_groups_result import (
    DescribeStaleSecurityGroupsResult,
    DescribeStaleSecurityGroupsResultDict,
)
from .describe_store_image_tasks_request import DescribeStoreImageTasksRequest, DescribeStoreImageTasksRequestDict
from .describe_store_image_tasks_result import DescribeStoreImageTasksResult, DescribeStoreImageTasksResultDict
from .describe_subnets_request import DescribeSubnetsRequest, DescribeSubnetsRequestDict
from .describe_subnets_result import DescribeSubnetsResult, DescribeSubnetsResultDict
from .describe_tags_request import DescribeTagsRequest, DescribeTagsRequestDict
from .describe_tags_result import DescribeTagsResult, DescribeTagsResultDict
from .describe_traffic_mirror_filter_rules_request import (
    DescribeTrafficMirrorFilterRulesRequest,
    DescribeTrafficMirrorFilterRulesRequestDict,
)
from .describe_traffic_mirror_filter_rules_result import (
    DescribeTrafficMirrorFilterRulesResult,
    DescribeTrafficMirrorFilterRulesResultDict,
)
from .describe_traffic_mirror_filters_request import (
    DescribeTrafficMirrorFiltersRequest,
    DescribeTrafficMirrorFiltersRequestDict,
)
from .describe_traffic_mirror_filters_result import (
    DescribeTrafficMirrorFiltersResult,
    DescribeTrafficMirrorFiltersResultDict,
)
from .describe_traffic_mirror_sessions_request import (
    DescribeTrafficMirrorSessionsRequest,
    DescribeTrafficMirrorSessionsRequestDict,
)
from .describe_traffic_mirror_sessions_result import (
    DescribeTrafficMirrorSessionsResult,
    DescribeTrafficMirrorSessionsResultDict,
)
from .describe_traffic_mirror_targets_request import (
    DescribeTrafficMirrorTargetsRequest,
    DescribeTrafficMirrorTargetsRequestDict,
)
from .describe_traffic_mirror_targets_result import (
    DescribeTrafficMirrorTargetsResult,
    DescribeTrafficMirrorTargetsResultDict,
)
from .describe_transit_gateway_attachments_request import (
    DescribeTransitGatewayAttachmentsRequest,
    DescribeTransitGatewayAttachmentsRequestDict,
)
from .describe_transit_gateway_attachments_result import (
    DescribeTransitGatewayAttachmentsResult,
    DescribeTransitGatewayAttachmentsResultDict,
)
from .describe_transit_gateway_connect_peers_request import (
    DescribeTransitGatewayConnectPeersRequest,
    DescribeTransitGatewayConnectPeersRequestDict,
)
from .describe_transit_gateway_connect_peers_result import (
    DescribeTransitGatewayConnectPeersResult,
    DescribeTransitGatewayConnectPeersResultDict,
)
from .describe_transit_gateway_connects_request import (
    DescribeTransitGatewayConnectsRequest,
    DescribeTransitGatewayConnectsRequestDict,
)
from .describe_transit_gateway_connects_result import (
    DescribeTransitGatewayConnectsResult,
    DescribeTransitGatewayConnectsResultDict,
)
from .describe_transit_gateway_metering_policies_request import (
    DescribeTransitGatewayMeteringPoliciesRequest,
    DescribeTransitGatewayMeteringPoliciesRequestDict,
)
from .describe_transit_gateway_metering_policies_result import (
    DescribeTransitGatewayMeteringPoliciesResult,
    DescribeTransitGatewayMeteringPoliciesResultDict,
)
from .describe_transit_gateway_multicast_domains_request import (
    DescribeTransitGatewayMulticastDomainsRequest,
    DescribeTransitGatewayMulticastDomainsRequestDict,
)
from .describe_transit_gateway_multicast_domains_result import (
    DescribeTransitGatewayMulticastDomainsResult,
    DescribeTransitGatewayMulticastDomainsResultDict,
)
from .describe_transit_gateway_peering_attachments_request import (
    DescribeTransitGatewayPeeringAttachmentsRequest,
    DescribeTransitGatewayPeeringAttachmentsRequestDict,
)
from .describe_transit_gateway_peering_attachments_result import (
    DescribeTransitGatewayPeeringAttachmentsResult,
    DescribeTransitGatewayPeeringAttachmentsResultDict,
)
from .describe_transit_gateway_policy_tables_request import (
    DescribeTransitGatewayPolicyTablesRequest,
    DescribeTransitGatewayPolicyTablesRequestDict,
)
from .describe_transit_gateway_policy_tables_result import (
    DescribeTransitGatewayPolicyTablesResult,
    DescribeTransitGatewayPolicyTablesResultDict,
)
from .describe_transit_gateway_route_table_announcements_request import (
    DescribeTransitGatewayRouteTableAnnouncementsRequest,
    DescribeTransitGatewayRouteTableAnnouncementsRequestDict,
)
from .describe_transit_gateway_route_table_announcements_result import (
    DescribeTransitGatewayRouteTableAnnouncementsResult,
    DescribeTransitGatewayRouteTableAnnouncementsResultDict,
)
from .describe_transit_gateway_route_tables_request import (
    DescribeTransitGatewayRouteTablesRequest,
    DescribeTransitGatewayRouteTablesRequestDict,
)
from .describe_transit_gateway_route_tables_result import (
    DescribeTransitGatewayRouteTablesResult,
    DescribeTransitGatewayRouteTablesResultDict,
)
from .describe_transit_gateway_vpc_attachments_request import (
    DescribeTransitGatewayVpcAttachmentsRequest,
    DescribeTransitGatewayVpcAttachmentsRequestDict,
)
from .describe_transit_gateway_vpc_attachments_result import (
    DescribeTransitGatewayVpcAttachmentsResult,
    DescribeTransitGatewayVpcAttachmentsResultDict,
)
from .describe_transit_gateways_request import DescribeTransitGatewaysRequest, DescribeTransitGatewaysRequestDict
from .describe_transit_gateways_result import DescribeTransitGatewaysResult, DescribeTransitGatewaysResultDict
from .describe_trunk_interface_associations_request import (
    DescribeTrunkInterfaceAssociationsRequest,
    DescribeTrunkInterfaceAssociationsRequestDict,
)
from .describe_trunk_interface_associations_result import (
    DescribeTrunkInterfaceAssociationsResult,
    DescribeTrunkInterfaceAssociationsResultDict,
)
from .describe_verified_access_endpoints_request import (
    DescribeVerifiedAccessEndpointsRequest,
    DescribeVerifiedAccessEndpointsRequestDict,
)
from .describe_verified_access_endpoints_result import (
    DescribeVerifiedAccessEndpointsResult,
    DescribeVerifiedAccessEndpointsResultDict,
)
from .describe_verified_access_groups_request import (
    DescribeVerifiedAccessGroupsRequest,
    DescribeVerifiedAccessGroupsRequestDict,
)
from .describe_verified_access_groups_result import (
    DescribeVerifiedAccessGroupsResult,
    DescribeVerifiedAccessGroupsResultDict,
)
from .describe_verified_access_instance_logging_configurations_request import (
    DescribeVerifiedAccessInstanceLoggingConfigurationsRequest,
    DescribeVerifiedAccessInstanceLoggingConfigurationsRequestDict,
)
from .describe_verified_access_instance_logging_configurations_result import (
    DescribeVerifiedAccessInstanceLoggingConfigurationsResult,
    DescribeVerifiedAccessInstanceLoggingConfigurationsResultDict,
)
from .describe_verified_access_instances_request import (
    DescribeVerifiedAccessInstancesRequest,
    DescribeVerifiedAccessInstancesRequestDict,
)
from .describe_verified_access_instances_result import (
    DescribeVerifiedAccessInstancesResult,
    DescribeVerifiedAccessInstancesResultDict,
)
from .describe_verified_access_trust_providers_request import (
    DescribeVerifiedAccessTrustProvidersRequest,
    DescribeVerifiedAccessTrustProvidersRequestDict,
)
from .describe_verified_access_trust_providers_result import (
    DescribeVerifiedAccessTrustProvidersResult,
    DescribeVerifiedAccessTrustProvidersResultDict,
)
from .describe_volume_attribute_request import DescribeVolumeAttributeRequest, DescribeVolumeAttributeRequestDict
from .describe_volume_attribute_result import DescribeVolumeAttributeResult, DescribeVolumeAttributeResultDict
from .describe_volume_status_request import DescribeVolumeStatusRequest, DescribeVolumeStatusRequestDict
from .describe_volume_status_result import DescribeVolumeStatusResult, DescribeVolumeStatusResultDict
from .describe_volumes_modifications_request import (
    DescribeVolumesModificationsRequest,
    DescribeVolumesModificationsRequestDict,
)
from .describe_volumes_modifications_result import (
    DescribeVolumesModificationsResult,
    DescribeVolumesModificationsResultDict,
)
from .describe_volumes_request import DescribeVolumesRequest, DescribeVolumesRequestDict
from .describe_volumes_result import DescribeVolumesResult, DescribeVolumesResultDict
from .describe_vpc_attribute_request import DescribeVpcAttributeRequest, DescribeVpcAttributeRequestDict
from .describe_vpc_attribute_result import DescribeVpcAttributeResult, DescribeVpcAttributeResultDict
from .describe_vpc_block_public_access_exclusions_request import (
    DescribeVpcBlockPublicAccessExclusionsRequest,
    DescribeVpcBlockPublicAccessExclusionsRequestDict,
)
from .describe_vpc_block_public_access_exclusions_result import (
    DescribeVpcBlockPublicAccessExclusionsResult,
    DescribeVpcBlockPublicAccessExclusionsResultDict,
)
from .describe_vpc_block_public_access_options_request import (
    DescribeVpcBlockPublicAccessOptionsRequest,
    DescribeVpcBlockPublicAccessOptionsRequestDict,
)
from .describe_vpc_block_public_access_options_result import (
    DescribeVpcBlockPublicAccessOptionsResult,
    DescribeVpcBlockPublicAccessOptionsResultDict,
)
from .describe_vpc_classic_link_dns_support_request import (
    DescribeVpcClassicLinkDnsSupportRequest,
    DescribeVpcClassicLinkDnsSupportRequestDict,
)
from .describe_vpc_classic_link_dns_support_result import (
    DescribeVpcClassicLinkDnsSupportResult,
    DescribeVpcClassicLinkDnsSupportResultDict,
)
from .describe_vpc_classic_link_request import DescribeVpcClassicLinkRequest, DescribeVpcClassicLinkRequestDict
from .describe_vpc_classic_link_result import DescribeVpcClassicLinkResult, DescribeVpcClassicLinkResultDict
from .describe_vpc_encryption_controls_request import (
    DescribeVpcEncryptionControlsRequest,
    DescribeVpcEncryptionControlsRequestDict,
)
from .describe_vpc_encryption_controls_result import (
    DescribeVpcEncryptionControlsResult,
    DescribeVpcEncryptionControlsResultDict,
)
from .describe_vpc_endpoint_associations_request import (
    DescribeVpcEndpointAssociationsRequest,
    DescribeVpcEndpointAssociationsRequestDict,
)
from .describe_vpc_endpoint_associations_result import (
    DescribeVpcEndpointAssociationsResult,
    DescribeVpcEndpointAssociationsResultDict,
)
from .describe_vpc_endpoint_connection_notifications_request import (
    DescribeVpcEndpointConnectionNotificationsRequest,
    DescribeVpcEndpointConnectionNotificationsRequestDict,
)
from .describe_vpc_endpoint_connection_notifications_result import (
    DescribeVpcEndpointConnectionNotificationsResult,
    DescribeVpcEndpointConnectionNotificationsResultDict,
)
from .describe_vpc_endpoint_connections_request import (
    DescribeVpcEndpointConnectionsRequest,
    DescribeVpcEndpointConnectionsRequestDict,
)
from .describe_vpc_endpoint_connections_result import (
    DescribeVpcEndpointConnectionsResult,
    DescribeVpcEndpointConnectionsResultDict,
)
from .describe_vpc_endpoint_service_configurations_request import (
    DescribeVpcEndpointServiceConfigurationsRequest,
    DescribeVpcEndpointServiceConfigurationsRequestDict,
)
from .describe_vpc_endpoint_service_configurations_result import (
    DescribeVpcEndpointServiceConfigurationsResult,
    DescribeVpcEndpointServiceConfigurationsResultDict,
)
from .describe_vpc_endpoint_service_permissions_request import (
    DescribeVpcEndpointServicePermissionsRequest,
    DescribeVpcEndpointServicePermissionsRequestDict,
)
from .describe_vpc_endpoint_service_permissions_result import (
    DescribeVpcEndpointServicePermissionsResult,
    DescribeVpcEndpointServicePermissionsResultDict,
)
from .describe_vpc_endpoint_services_request import (
    DescribeVpcEndpointServicesRequest,
    DescribeVpcEndpointServicesRequestDict,
)
from .describe_vpc_endpoint_services_result import (
    DescribeVpcEndpointServicesResult,
    DescribeVpcEndpointServicesResultDict,
)
from .describe_vpc_endpoints_request import DescribeVpcEndpointsRequest, DescribeVpcEndpointsRequestDict
from .describe_vpc_endpoints_result import DescribeVpcEndpointsResult, DescribeVpcEndpointsResultDict
from .describe_vpc_peering_connections_request import (
    DescribeVpcPeeringConnectionsRequest,
    DescribeVpcPeeringConnectionsRequestDict,
)
from .describe_vpc_peering_connections_result import (
    DescribeVpcPeeringConnectionsResult,
    DescribeVpcPeeringConnectionsResultDict,
)
from .describe_vpcs_request import DescribeVpcsRequest, DescribeVpcsRequestDict
from .describe_vpcs_result import DescribeVpcsResult, DescribeVpcsResultDict
from .describe_vpn_concentrators_request import DescribeVpnConcentratorsRequest, DescribeVpnConcentratorsRequestDict
from .describe_vpn_concentrators_result import DescribeVpnConcentratorsResult, DescribeVpnConcentratorsResultDict
from .describe_vpn_connections_request import DescribeVpnConnectionsRequest, DescribeVpnConnectionsRequestDict
from .describe_vpn_connections_result import DescribeVpnConnectionsResult, DescribeVpnConnectionsResultDict
from .describe_vpn_gateways_request import DescribeVpnGatewaysRequest, DescribeVpnGatewaysRequestDict
from .describe_vpn_gateways_result import DescribeVpnGatewaysResult, DescribeVpnGatewaysResultDict
from .destination_options_request import DestinationOptionsRequest, DestinationOptionsRequestDict
from .destination_options_response import DestinationOptionsResponse, DestinationOptionsResponseDict
from .detach_classic_link_vpc_request import DetachClassicLinkVpcRequest, DetachClassicLinkVpcRequestDict
from .detach_classic_link_vpc_result import DetachClassicLinkVpcResult, DetachClassicLinkVpcResultDict
from .detach_image_watermark_request import DetachImageWatermarkRequest, DetachImageWatermarkRequestDict
from .detach_image_watermark_result import DetachImageWatermarkResult, DetachImageWatermarkResultDict
from .detach_internet_gateway_request import DetachInternetGatewayRequest, DetachInternetGatewayRequestDict
from .detach_network_interface_request import DetachNetworkInterfaceRequest, DetachNetworkInterfaceRequestDict
from .detach_verified_access_trust_provider_request import (
    DetachVerifiedAccessTrustProviderRequest,
    DetachVerifiedAccessTrustProviderRequestDict,
)
from .detach_verified_access_trust_provider_result import (
    DetachVerifiedAccessTrustProviderResult,
    DetachVerifiedAccessTrustProviderResultDict,
)
from .detach_volume_request import DetachVolumeRequest, DetachVolumeRequestDict
from .detach_vpn_gateway_request import DetachVpnGatewayRequest, DetachVpnGatewayRequestDict
from .device_options import DeviceOptions, DeviceOptionsDict
from .device_posture_options import DevicePostureOptions, DevicePostureOptionsDict
from .device_posture_response_options import DevicePostureResponseOptions, DevicePostureResponseOptionsDict
from .dhcp_configuration import DhcpConfiguration, DhcpConfigurationDict
from .dhcp_options import DhcpOptions, DhcpOptionsDict
from .dimension_condition import DimensionCondition, DimensionConditionDict
from .directory_service_authentication import DirectoryServiceAuthentication, DirectoryServiceAuthenticationDict
from .directory_service_authentication_request import (
    DirectoryServiceAuthenticationRequest,
    DirectoryServiceAuthenticationRequestDict,
)
from .disable_address_transfer_request import DisableAddressTransferRequest, DisableAddressTransferRequestDict
from .disable_address_transfer_result import DisableAddressTransferResult, DisableAddressTransferResultDict
from .disable_allowed_images_settings_request import (
    DisableAllowedImagesSettingsRequest,
    DisableAllowedImagesSettingsRequestDict,
)
from .disable_allowed_images_settings_result import (
    DisableAllowedImagesSettingsResult,
    DisableAllowedImagesSettingsResultDict,
)
from .disable_application_status_check_suppression_request import (
    DisableApplicationStatusCheckSuppressionRequest,
    DisableApplicationStatusCheckSuppressionRequestDict,
)
from .disable_application_status_check_suppression_result import (
    DisableApplicationStatusCheckSuppressionResult,
    DisableApplicationStatusCheckSuppressionResultDict,
)
from .disable_aws_network_performance_metric_subscription_request import (
    DisableAwsNetworkPerformanceMetricSubscriptionRequest,
    DisableAwsNetworkPerformanceMetricSubscriptionRequestDict,
)
from .disable_aws_network_performance_metric_subscription_result import (
    DisableAwsNetworkPerformanceMetricSubscriptionResult,
    DisableAwsNetworkPerformanceMetricSubscriptionResultDict,
)
from .disable_capacity_manager_request import DisableCapacityManagerRequest, DisableCapacityManagerRequestDict
from .disable_capacity_manager_result import DisableCapacityManagerResult, DisableCapacityManagerResultDict
from .disable_ebs_encryption_by_default_request import (
    DisableEbsEncryptionByDefaultRequest,
    DisableEbsEncryptionByDefaultRequestDict,
)
from .disable_ebs_encryption_by_default_result import (
    DisableEbsEncryptionByDefaultResult,
    DisableEbsEncryptionByDefaultResultDict,
)
from .disable_fast_launch_request import DisableFastLaunchRequest, DisableFastLaunchRequestDict
from .disable_fast_launch_result import DisableFastLaunchResult, DisableFastLaunchResultDict
from .disable_fast_snapshot_restore_error_item import (
    DisableFastSnapshotRestoreErrorItem,
    DisableFastSnapshotRestoreErrorItemDict,
)
from .disable_fast_snapshot_restore_state_error import (
    DisableFastSnapshotRestoreStateError,
    DisableFastSnapshotRestoreStateErrorDict,
)
from .disable_fast_snapshot_restore_state_error_item import (
    DisableFastSnapshotRestoreStateErrorItem,
    DisableFastSnapshotRestoreStateErrorItemDict,
)
from .disable_fast_snapshot_restore_success_item import (
    DisableFastSnapshotRestoreSuccessItem,
    DisableFastSnapshotRestoreSuccessItemDict,
)
from .disable_fast_snapshot_restores_request import (
    DisableFastSnapshotRestoresRequest,
    DisableFastSnapshotRestoresRequestDict,
)
from .disable_fast_snapshot_restores_result import (
    DisableFastSnapshotRestoresResult,
    DisableFastSnapshotRestoresResultDict,
)
from .disable_image_block_public_access_request import (
    DisableImageBlockPublicAccessRequest,
    DisableImageBlockPublicAccessRequestDict,
)
from .disable_image_block_public_access_result import (
    DisableImageBlockPublicAccessResult,
    DisableImageBlockPublicAccessResultDict,
)
from .disable_image_deprecation_request import DisableImageDeprecationRequest, DisableImageDeprecationRequestDict
from .disable_image_deprecation_result import DisableImageDeprecationResult, DisableImageDeprecationResultDict
from .disable_image_deregistration_protection_request import (
    DisableImageDeregistrationProtectionRequest,
    DisableImageDeregistrationProtectionRequestDict,
)
from .disable_image_deregistration_protection_result import (
    DisableImageDeregistrationProtectionResult,
    DisableImageDeregistrationProtectionResultDict,
)
from .disable_image_request import DisableImageRequest, DisableImageRequestDict
from .disable_image_result import DisableImageResult, DisableImageResultDict
from .disable_instance_sql_ha_standby_detections_request import (
    DisableInstanceSqlHaStandbyDetectionsRequest,
    DisableInstanceSqlHaStandbyDetectionsRequestDict,
)
from .disable_instance_sql_ha_standby_detections_result import (
    DisableInstanceSqlHaStandbyDetectionsResult,
    DisableInstanceSqlHaStandbyDetectionsResultDict,
)
from .disable_ipam_organization_admin_account_request import (
    DisableIpamOrganizationAdminAccountRequest,
    DisableIpamOrganizationAdminAccountRequestDict,
)
from .disable_ipam_organization_admin_account_result import (
    DisableIpamOrganizationAdminAccountResult,
    DisableIpamOrganizationAdminAccountResultDict,
)
from .disable_ipam_policy_request import DisableIpamPolicyRequest, DisableIpamPolicyRequestDict
from .disable_ipam_policy_result import DisableIpamPolicyResult, DisableIpamPolicyResultDict
from .disable_route_server_propagation_request import (
    DisableRouteServerPropagationRequest,
    DisableRouteServerPropagationRequestDict,
)
from .disable_route_server_propagation_result import (
    DisableRouteServerPropagationResult,
    DisableRouteServerPropagationResultDict,
)
from .disable_serial_console_access_request import (
    DisableSerialConsoleAccessRequest,
    DisableSerialConsoleAccessRequestDict,
)
from .disable_serial_console_access_result import DisableSerialConsoleAccessResult, DisableSerialConsoleAccessResultDict
from .disable_snapshot_block_public_access_request import (
    DisableSnapshotBlockPublicAccessRequest,
    DisableSnapshotBlockPublicAccessRequestDict,
)
from .disable_snapshot_block_public_access_result import (
    DisableSnapshotBlockPublicAccessResult,
    DisableSnapshotBlockPublicAccessResultDict,
)
from .disable_transit_gateway_route_table_propagation_request import (
    DisableTransitGatewayRouteTablePropagationRequest,
    DisableTransitGatewayRouteTablePropagationRequestDict,
)
from .disable_transit_gateway_route_table_propagation_result import (
    DisableTransitGatewayRouteTablePropagationResult,
    DisableTransitGatewayRouteTablePropagationResultDict,
)
from .disable_vgw_route_propagation_request import (
    DisableVgwRoutePropagationRequest,
    DisableVgwRoutePropagationRequestDict,
)
from .disable_vpc_classic_link_dns_support_request import (
    DisableVpcClassicLinkDnsSupportRequest,
    DisableVpcClassicLinkDnsSupportRequestDict,
)
from .disable_vpc_classic_link_dns_support_result import (
    DisableVpcClassicLinkDnsSupportResult,
    DisableVpcClassicLinkDnsSupportResultDict,
)
from .disable_vpc_classic_link_request import DisableVpcClassicLinkRequest, DisableVpcClassicLinkRequestDict
from .disable_vpc_classic_link_result import DisableVpcClassicLinkResult, DisableVpcClassicLinkResultDict
from .disassociate_address_request import DisassociateAddressRequest, DisassociateAddressRequestDict
from .disassociate_application_status_check_request import (
    DisassociateApplicationStatusCheckRequest,
    DisassociateApplicationStatusCheckRequestDict,
)
from .disassociate_application_status_check_result import (
    DisassociateApplicationStatusCheckResult,
    DisassociateApplicationStatusCheckResultDict,
)
from .disassociate_capacity_reservation_billing_owner_request import (
    DisassociateCapacityReservationBillingOwnerRequest,
    DisassociateCapacityReservationBillingOwnerRequestDict,
)
from .disassociate_capacity_reservation_billing_owner_result import (
    DisassociateCapacityReservationBillingOwnerResult,
    DisassociateCapacityReservationBillingOwnerResultDict,
)
from .disassociate_client_vpn_target_network_request import (
    DisassociateClientVpnTargetNetworkRequest,
    DisassociateClientVpnTargetNetworkRequestDict,
)
from .disassociate_client_vpn_target_network_result import (
    DisassociateClientVpnTargetNetworkResult,
    DisassociateClientVpnTargetNetworkResultDict,
)
from .disassociate_enclave_certificate_iam_role_request import (
    DisassociateEnclaveCertificateIamRoleRequest,
    DisassociateEnclaveCertificateIamRoleRequestDict,
)
from .disassociate_enclave_certificate_iam_role_result import (
    DisassociateEnclaveCertificateIamRoleResult,
    DisassociateEnclaveCertificateIamRoleResultDict,
)
from .disassociate_iam_instance_profile_request import (
    DisassociateIamInstanceProfileRequest,
    DisassociateIamInstanceProfileRequestDict,
)
from .disassociate_iam_instance_profile_result import (
    DisassociateIamInstanceProfileResult,
    DisassociateIamInstanceProfileResultDict,
)
from .disassociate_instance_event_window_request import (
    DisassociateInstanceEventWindowRequest,
    DisassociateInstanceEventWindowRequestDict,
)
from .disassociate_instance_event_window_result import (
    DisassociateInstanceEventWindowResult,
    DisassociateInstanceEventWindowResultDict,
)
from .disassociate_ipam_byoasn_request import DisassociateIpamByoasnRequest, DisassociateIpamByoasnRequestDict
from .disassociate_ipam_byoasn_result import DisassociateIpamByoasnResult, DisassociateIpamByoasnResultDict
from .disassociate_ipam_resource_discovery_request import (
    DisassociateIpamResourceDiscoveryRequest,
    DisassociateIpamResourceDiscoveryRequestDict,
)
from .disassociate_ipam_resource_discovery_result import (
    DisassociateIpamResourceDiscoveryResult,
    DisassociateIpamResourceDiscoveryResultDict,
)
from .disassociate_nat_gateway_address_request import (
    DisassociateNatGatewayAddressRequest,
    DisassociateNatGatewayAddressRequestDict,
)
from .disassociate_nat_gateway_address_result import (
    DisassociateNatGatewayAddressResult,
    DisassociateNatGatewayAddressResultDict,
)
from .disassociate_route_server_request import DisassociateRouteServerRequest, DisassociateRouteServerRequestDict
from .disassociate_route_server_result import DisassociateRouteServerResult, DisassociateRouteServerResultDict
from .disassociate_route_table_request import DisassociateRouteTableRequest, DisassociateRouteTableRequestDict
from .disassociate_security_group_vpc_request import (
    DisassociateSecurityGroupVpcRequest,
    DisassociateSecurityGroupVpcRequestDict,
)
from .disassociate_security_group_vpc_result import (
    DisassociateSecurityGroupVpcResult,
    DisassociateSecurityGroupVpcResultDict,
)
from .disassociate_subnet_cidr_block_request import (
    DisassociateSubnetCidrBlockRequest,
    DisassociateSubnetCidrBlockRequestDict,
)
from .disassociate_subnet_cidr_block_result import (
    DisassociateSubnetCidrBlockResult,
    DisassociateSubnetCidrBlockResultDict,
)
from .disassociate_transit_gateway_multicast_domain_request import (
    DisassociateTransitGatewayMulticastDomainRequest,
    DisassociateTransitGatewayMulticastDomainRequestDict,
)
from .disassociate_transit_gateway_multicast_domain_result import (
    DisassociateTransitGatewayMulticastDomainResult,
    DisassociateTransitGatewayMulticastDomainResultDict,
)
from .disassociate_transit_gateway_policy_table_request import (
    DisassociateTransitGatewayPolicyTableRequest,
    DisassociateTransitGatewayPolicyTableRequestDict,
)
from .disassociate_transit_gateway_policy_table_result import (
    DisassociateTransitGatewayPolicyTableResult,
    DisassociateTransitGatewayPolicyTableResultDict,
)
from .disassociate_transit_gateway_route_table_request import (
    DisassociateTransitGatewayRouteTableRequest,
    DisassociateTransitGatewayRouteTableRequestDict,
)
from .disassociate_transit_gateway_route_table_result import (
    DisassociateTransitGatewayRouteTableResult,
    DisassociateTransitGatewayRouteTableResultDict,
)
from .disassociate_trunk_interface_request import (
    DisassociateTrunkInterfaceRequest,
    DisassociateTrunkInterfaceRequestDict,
)
from .disassociate_trunk_interface_result import DisassociateTrunkInterfaceResult, DisassociateTrunkInterfaceResultDict
from .disassociate_vpc_cidr_block_request import DisassociateVpcCidrBlockRequest, DisassociateVpcCidrBlockRequestDict
from .disassociate_vpc_cidr_block_result import DisassociateVpcCidrBlockResult, DisassociateVpcCidrBlockResultDict
from .disk_image import DiskImage, DiskImageDict
from .disk_image_description import DiskImageDescription, DiskImageDescriptionDict
from .disk_image_detail import DiskImageDetail, DiskImageDetailDict
from .disk_image_volume_description import DiskImageVolumeDescription, DiskImageVolumeDescriptionDict
from .disk_info import DiskInfo, DiskInfoDict
from .dns_entry import DnsEntry, DnsEntryDict
from .dns_options import DnsOptions, DnsOptionsDict
from .dns_options_specification import DnsOptionsSpecification, DnsOptionsSpecificationDict
from .dns_servers_options_modify_structure import DnsServersOptionsModifyStructure, DnsServersOptionsModifyStructureDict
from .ebs_block_device import EbsBlockDevice, EbsBlockDeviceDict
from .ebs_block_device_response import EbsBlockDeviceResponse, EbsBlockDeviceResponseDict
from .ebs_card_info import EbsCardInfo, EbsCardInfoDict
from .ebs_info import EbsInfo, EbsInfoDict
from .ebs_instance_block_device import EbsInstanceBlockDevice, EbsInstanceBlockDeviceDict
from .ebs_instance_block_device_amazon_elastic_compute_cloud_instances_api import (
    EbsInstanceBlockDeviceAmazonElasticComputeCloudInstancesApi,
    EbsInstanceBlockDeviceAmazonElasticComputeCloudInstancesApiDict,
)
from .ebs_instance_block_device_specification import (
    EbsInstanceBlockDeviceSpecification,
    EbsInstanceBlockDeviceSpecificationDict,
)
from .ebs_optimized_info import EbsOptimizedInfo, EbsOptimizedInfoDict
from .ebs_status_details import EbsStatusDetails, EbsStatusDetailsDict
from .ebs_status_summary import EbsStatusSummary, EbsStatusSummaryDict
from .ebs_status_summary_amazon_elastic_compute_cloud_operations_api import (
    EbsStatusSummaryAmazonElasticComputeCloudOperationsApi,
    EbsStatusSummaryAmazonElasticComputeCloudOperationsApiDict,
)
from .ec2_instance_connect_endpoint import Ec2InstanceConnectEndpoint, Ec2InstanceConnectEndpointDict
from .ec2_instance_not_found_exception import Ec2InstanceNotFoundException, Ec2InstanceNotFoundExceptionDict
from .ec2_instance_not_found_exception_error import (
    Ec2InstanceNotFoundExceptionError,
    Ec2InstanceNotFoundExceptionErrorDict,
)
from .ec2_instance_state_invalid_exception import Ec2InstanceStateInvalidException, Ec2InstanceStateInvalidExceptionDict
from .ec2_instance_state_invalid_exception_error import (
    Ec2InstanceStateInvalidExceptionError,
    Ec2InstanceStateInvalidExceptionErrorDict,
)
from .ec2_instance_unavailable_exception import Ec2InstanceUnavailableException, Ec2InstanceUnavailableExceptionDict
from .ec2_instance_unavailable_exception_error import (
    Ec2InstanceUnavailableExceptionError,
    Ec2InstanceUnavailableExceptionErrorDict,
)
from .efa_info import EfaInfo, EfaInfoDict
from .egress_only_internet_gateway import EgressOnlyInternetGateway, EgressOnlyInternetGatewayDict
from .elastic_gpu_association import ElasticGpuAssociation, ElasticGpuAssociationDict
from .elastic_gpu_health import ElasticGpuHealth, ElasticGpuHealthDict
from .elastic_gpu_specification import ElasticGpuSpecification, ElasticGpuSpecificationDict
from .elastic_gpu_specification_response import ElasticGpuSpecificationResponse, ElasticGpuSpecificationResponseDict
from .elastic_gpus import ElasticGpus, ElasticGpusDict
from .elastic_inference_accelerator import ElasticInferenceAccelerator, ElasticInferenceAcceleratorDict
from .elastic_inference_accelerator_association import (
    ElasticInferenceAcceleratorAssociation,
    ElasticInferenceAcceleratorAssociationDict,
)
from .ena_srd_specification import EnaSrdSpecification, EnaSrdSpecificationDict
from .ena_srd_specification_request import EnaSrdSpecificationRequest, EnaSrdSpecificationRequestDict
from .ena_srd_udp_specification import EnaSrdUdpSpecification, EnaSrdUdpSpecificationDict
from .ena_srd_udp_specification_request import EnaSrdUdpSpecificationRequest, EnaSrdUdpSpecificationRequestDict
from .enable_address_transfer_request import EnableAddressTransferRequest, EnableAddressTransferRequestDict
from .enable_address_transfer_result import EnableAddressTransferResult, EnableAddressTransferResultDict
from .enable_allowed_images_settings_request import (
    EnableAllowedImagesSettingsRequest,
    EnableAllowedImagesSettingsRequestDict,
)
from .enable_allowed_images_settings_result import (
    EnableAllowedImagesSettingsResult,
    EnableAllowedImagesSettingsResultDict,
)
from .enable_application_status_check_suppression_request import (
    EnableApplicationStatusCheckSuppressionRequest,
    EnableApplicationStatusCheckSuppressionRequestDict,
)
from .enable_application_status_check_suppression_result import (
    EnableApplicationStatusCheckSuppressionResult,
    EnableApplicationStatusCheckSuppressionResultDict,
)
from .enable_aws_network_performance_metric_subscription_request import (
    EnableAwsNetworkPerformanceMetricSubscriptionRequest,
    EnableAwsNetworkPerformanceMetricSubscriptionRequestDict,
)
from .enable_aws_network_performance_metric_subscription_result import (
    EnableAwsNetworkPerformanceMetricSubscriptionResult,
    EnableAwsNetworkPerformanceMetricSubscriptionResultDict,
)
from .enable_capacity_manager_request import EnableCapacityManagerRequest, EnableCapacityManagerRequestDict
from .enable_capacity_manager_result import EnableCapacityManagerResult, EnableCapacityManagerResultDict
from .enable_ebs_encryption_by_default_request import (
    EnableEbsEncryptionByDefaultRequest,
    EnableEbsEncryptionByDefaultRequestDict,
)
from .enable_ebs_encryption_by_default_result import (
    EnableEbsEncryptionByDefaultResult,
    EnableEbsEncryptionByDefaultResultDict,
)
from .enable_fast_launch_request import EnableFastLaunchRequest, EnableFastLaunchRequestDict
from .enable_fast_launch_result import EnableFastLaunchResult, EnableFastLaunchResultDict
from .enable_fast_snapshot_restore_error_item import (
    EnableFastSnapshotRestoreErrorItem,
    EnableFastSnapshotRestoreErrorItemDict,
)
from .enable_fast_snapshot_restore_state_error import (
    EnableFastSnapshotRestoreStateError,
    EnableFastSnapshotRestoreStateErrorDict,
)
from .enable_fast_snapshot_restore_state_error_item import (
    EnableFastSnapshotRestoreStateErrorItem,
    EnableFastSnapshotRestoreStateErrorItemDict,
)
from .enable_fast_snapshot_restore_success_item import (
    EnableFastSnapshotRestoreSuccessItem,
    EnableFastSnapshotRestoreSuccessItemDict,
)
from .enable_fast_snapshot_restores_request import (
    EnableFastSnapshotRestoresRequest,
    EnableFastSnapshotRestoresRequestDict,
)
from .enable_fast_snapshot_restores_result import EnableFastSnapshotRestoresResult, EnableFastSnapshotRestoresResultDict
from .enable_image_block_public_access_request import (
    EnableImageBlockPublicAccessRequest,
    EnableImageBlockPublicAccessRequestDict,
)
from .enable_image_block_public_access_result import (
    EnableImageBlockPublicAccessResult,
    EnableImageBlockPublicAccessResultDict,
)
from .enable_image_deprecation_request import EnableImageDeprecationRequest, EnableImageDeprecationRequestDict
from .enable_image_deprecation_result import EnableImageDeprecationResult, EnableImageDeprecationResultDict
from .enable_image_deregistration_protection_request import (
    EnableImageDeregistrationProtectionRequest,
    EnableImageDeregistrationProtectionRequestDict,
)
from .enable_image_deregistration_protection_result import (
    EnableImageDeregistrationProtectionResult,
    EnableImageDeregistrationProtectionResultDict,
)
from .enable_image_request import EnableImageRequest, EnableImageRequestDict
from .enable_image_result import EnableImageResult, EnableImageResultDict
from .enable_instance_sql_ha_standby_detections_request import (
    EnableInstanceSqlHaStandbyDetectionsRequest,
    EnableInstanceSqlHaStandbyDetectionsRequestDict,
)
from .enable_instance_sql_ha_standby_detections_result import (
    EnableInstanceSqlHaStandbyDetectionsResult,
    EnableInstanceSqlHaStandbyDetectionsResultDict,
)
from .enable_ipam_internet_registry_association_request import (
    EnableIpamInternetRegistryAssociationRequest,
    EnableIpamInternetRegistryAssociationRequestDict,
)
from .enable_ipam_internet_registry_association_result import (
    EnableIpamInternetRegistryAssociationResult,
    EnableIpamInternetRegistryAssociationResultDict,
)
from .enable_ipam_organization_admin_account_request import (
    EnableIpamOrganizationAdminAccountRequest,
    EnableIpamOrganizationAdminAccountRequestDict,
)
from .enable_ipam_organization_admin_account_result import (
    EnableIpamOrganizationAdminAccountResult,
    EnableIpamOrganizationAdminAccountResultDict,
)
from .enable_ipam_policy_request import EnableIpamPolicyRequest, EnableIpamPolicyRequestDict
from .enable_ipam_policy_result import EnableIpamPolicyResult, EnableIpamPolicyResultDict
from .enable_reachability_analyzer_organization_sharing_request import (
    EnableReachabilityAnalyzerOrganizationSharingRequest,
    EnableReachabilityAnalyzerOrganizationSharingRequestDict,
)
from .enable_reachability_analyzer_organization_sharing_result import (
    EnableReachabilityAnalyzerOrganizationSharingResult,
    EnableReachabilityAnalyzerOrganizationSharingResultDict,
)
from .enable_route_server_propagation_request import (
    EnableRouteServerPropagationRequest,
    EnableRouteServerPropagationRequestDict,
)
from .enable_route_server_propagation_result import (
    EnableRouteServerPropagationResult,
    EnableRouteServerPropagationResultDict,
)
from .enable_serial_console_access_request import EnableSerialConsoleAccessRequest, EnableSerialConsoleAccessRequestDict
from .enable_serial_console_access_result import EnableSerialConsoleAccessResult, EnableSerialConsoleAccessResultDict
from .enable_snapshot_block_public_access_request import (
    EnableSnapshotBlockPublicAccessRequest,
    EnableSnapshotBlockPublicAccessRequestDict,
)
from .enable_snapshot_block_public_access_result import (
    EnableSnapshotBlockPublicAccessResult,
    EnableSnapshotBlockPublicAccessResultDict,
)
from .enable_transit_gateway_route_table_propagation_request import (
    EnableTransitGatewayRouteTablePropagationRequest,
    EnableTransitGatewayRouteTablePropagationRequestDict,
)
from .enable_transit_gateway_route_table_propagation_result import (
    EnableTransitGatewayRouteTablePropagationResult,
    EnableTransitGatewayRouteTablePropagationResultDict,
)
from .enable_vgw_route_propagation_request import EnableVgwRoutePropagationRequest, EnableVgwRoutePropagationRequestDict
from .enable_volume_io_request import EnableVolumeIoRequest, EnableVolumeIoRequestDict
from .enable_vpc_classic_link_dns_support_request import (
    EnableVpcClassicLinkDnsSupportRequest,
    EnableVpcClassicLinkDnsSupportRequestDict,
)
from .enable_vpc_classic_link_dns_support_result import (
    EnableVpcClassicLinkDnsSupportResult,
    EnableVpcClassicLinkDnsSupportResultDict,
)
from .enable_vpc_classic_link_request import EnableVpcClassicLinkRequest, EnableVpcClassicLinkRequestDict
from .enable_vpc_classic_link_result import EnableVpcClassicLinkResult, EnableVpcClassicLinkResultDict
from .enclave_options import EnclaveOptions, EnclaveOptionsDict
from .enclave_options_request import EnclaveOptionsRequest, EnclaveOptionsRequestDict
from .encryption_support_amazon_elastic_compute_cloud_transit_gateway_api import (
    EncryptionSupportAmazonElasticComputeCloudTransitGatewayApi,
    EncryptionSupportAmazonElasticComputeCloudTransitGatewayApiDict,
)
from .event_information import EventInformation, EventInformationDict
from .explanation import Explanation, ExplanationDict
from .export_client_vpn_client_certificate_revocation_list_request import (
    ExportClientVpnClientCertificateRevocationListRequest,
    ExportClientVpnClientCertificateRevocationListRequestDict,
)
from .export_client_vpn_client_certificate_revocation_list_result import (
    ExportClientVpnClientCertificateRevocationListResult,
    ExportClientVpnClientCertificateRevocationListResultDict,
)
from .export_client_vpn_client_configuration_request import (
    ExportClientVpnClientConfigurationRequest,
    ExportClientVpnClientConfigurationRequestDict,
)
from .export_client_vpn_client_configuration_result import (
    ExportClientVpnClientConfigurationResult,
    ExportClientVpnClientConfigurationResultDict,
)
from .export_image_request import ExportImageRequest, ExportImageRequestDict
from .export_image_result import ExportImageResult, ExportImageResultDict
from .export_image_task import ExportImageTask, ExportImageTaskDict
from .export_task import ExportTask, ExportTaskDict
from .export_task_s3_location import ExportTaskS3Location, ExportTaskS3LocationDict
from .export_task_s3_location_request import ExportTaskS3LocationRequest, ExportTaskS3LocationRequestDict
from .export_to_s3_task import ExportToS3Task, ExportToS3TaskDict
from .export_to_s3_task_specification import ExportToS3TaskSpecification, ExportToS3TaskSpecificationDict
from .export_transit_gateway_routes_request import (
    ExportTransitGatewayRoutesRequest,
    ExportTransitGatewayRoutesRequestDict,
)
from .export_transit_gateway_routes_result import ExportTransitGatewayRoutesResult, ExportTransitGatewayRoutesResultDict
from .export_verified_access_instance_client_configuration_request import (
    ExportVerifiedAccessInstanceClientConfigurationRequest,
    ExportVerifiedAccessInstanceClientConfigurationRequestDict,
)
from .export_verified_access_instance_client_configuration_result import (
    ExportVerifiedAccessInstanceClientConfigurationResult,
    ExportVerifiedAccessInstanceClientConfigurationResultDict,
)
from .external_authority_configuration import ExternalAuthorityConfiguration, ExternalAuthorityConfigurationDict
from .failed_capacity_reservation_fleet_cancellation_result import (
    FailedCapacityReservationFleetCancellationResult,
    FailedCapacityReservationFleetCancellationResultDict,
)
from .failed_queued_purchase_deletion import FailedQueuedPurchaseDeletion, FailedQueuedPurchaseDeletionDict
from .fast_launch_launch_template_specification_request import (
    FastLaunchLaunchTemplateSpecificationRequest,
    FastLaunchLaunchTemplateSpecificationRequestDict,
)
from .fast_launch_launch_template_specification_response import (
    FastLaunchLaunchTemplateSpecificationResponse,
    FastLaunchLaunchTemplateSpecificationResponseDict,
)
from .fast_launch_snapshot_configuration_request import (
    FastLaunchSnapshotConfigurationRequest,
    FastLaunchSnapshotConfigurationRequestDict,
)
from .fast_launch_snapshot_configuration_response import (
    FastLaunchSnapshotConfigurationResponse,
    FastLaunchSnapshotConfigurationResponseDict,
)
from .federated_authentication import FederatedAuthentication, FederatedAuthenticationDict
from .federated_authentication_request import FederatedAuthenticationRequest, FederatedAuthenticationRequestDict
from .filter import Filter, FilterDict
from .filter_port_range import FilterPortRange, FilterPortRangeDict
from .firewall_stateful_rule import FirewallStatefulRule, FirewallStatefulRuleDict
from .firewall_stateless_rule import FirewallStatelessRule, FirewallStatelessRuleDict
from .fleet_block_device_mapping_request import FleetBlockDeviceMappingRequest, FleetBlockDeviceMappingRequestDict
from .fleet_capacity_reservation import FleetCapacityReservation, FleetCapacityReservationDict
from .fleet_capacity_reservation_target_request import (
    FleetCapacityReservationTargetRequest,
    FleetCapacityReservationTargetRequestDict,
)
from .fleet_data import FleetData, FleetDataDict
from .fleet_ebs_block_device_request import FleetEbsBlockDeviceRequest, FleetEbsBlockDeviceRequestDict
from .fleet_iam_instance_profile_specification_request import (
    FleetIamInstanceProfileSpecificationRequest,
    FleetIamInstanceProfileSpecificationRequestDict,
)
from .fleet_instance_metadata_options_request import (
    FleetInstanceMetadataOptionsRequest,
    FleetInstanceMetadataOptionsRequestDict,
)
from .fleet_launch_template_config import FleetLaunchTemplateConfig, FleetLaunchTemplateConfigDict
from .fleet_launch_template_config_request import FleetLaunchTemplateConfigRequest, FleetLaunchTemplateConfigRequestDict
from .fleet_launch_template_overrides import FleetLaunchTemplateOverrides, FleetLaunchTemplateOverridesDict
from .fleet_launch_template_overrides_request import (
    FleetLaunchTemplateOverridesRequest,
    FleetLaunchTemplateOverridesRequestDict,
)
from .fleet_launch_template_specification import FleetLaunchTemplateSpecification, FleetLaunchTemplateSpecificationDict
from .fleet_launch_template_specification_request import (
    FleetLaunchTemplateSpecificationRequest,
    FleetLaunchTemplateSpecificationRequestDict,
)
from .fleet_spot_capacity_rebalance import FleetSpotCapacityRebalance, FleetSpotCapacityRebalanceDict
from .fleet_spot_capacity_rebalance_request import (
    FleetSpotCapacityRebalanceRequest,
    FleetSpotCapacityRebalanceRequestDict,
)
from .fleet_spot_maintenance_strategies import FleetSpotMaintenanceStrategies, FleetSpotMaintenanceStrategiesDict
from .fleet_spot_maintenance_strategies_request import (
    FleetSpotMaintenanceStrategiesRequest,
    FleetSpotMaintenanceStrategiesRequestDict,
)
from .flow_log import FlowLog, FlowLogDict
from .fpga_device_info import FpgaDeviceInfo, FpgaDeviceInfoDict
from .fpga_device_memory_info import FpgaDeviceMemoryInfo, FpgaDeviceMemoryInfoDict
from .fpga_image import FpgaImage, FpgaImageDict
from .fpga_image_attribute import FpgaImageAttribute, FpgaImageAttributeDict
from .fpga_image_state import FpgaImageState, FpgaImageStateDict
from .fpga_info import FpgaInfo, FpgaInfoDict
from .get_active_vpn_tunnel_status_request import GetActiveVpnTunnelStatusRequest, GetActiveVpnTunnelStatusRequestDict
from .get_active_vpn_tunnel_status_result import GetActiveVpnTunnelStatusResult, GetActiveVpnTunnelStatusResultDict
from .get_allowed_images_settings_request import GetAllowedImagesSettingsRequest, GetAllowedImagesSettingsRequestDict
from .get_allowed_images_settings_result import GetAllowedImagesSettingsResult, GetAllowedImagesSettingsResultDict
from .get_associated_enclave_certificate_iam_roles_request import (
    GetAssociatedEnclaveCertificateIamRolesRequest,
    GetAssociatedEnclaveCertificateIamRolesRequestDict,
)
from .get_associated_enclave_certificate_iam_roles_result import (
    GetAssociatedEnclaveCertificateIamRolesResult,
    GetAssociatedEnclaveCertificateIamRolesResultDict,
)
from .get_associated_ipv6_pool_cidrs_request import (
    GetAssociatedIpv6PoolCidrsRequest,
    GetAssociatedIpv6PoolCidrsRequestDict,
)
from .get_associated_ipv6_pool_cidrs_result import (
    GetAssociatedIpv6PoolCidrsResult,
    GetAssociatedIpv6PoolCidrsResultDict,
)
from .get_aws_network_performance_data_request import (
    GetAwsNetworkPerformanceDataRequest,
    GetAwsNetworkPerformanceDataRequestDict,
)
from .get_aws_network_performance_data_result import (
    GetAwsNetworkPerformanceDataResult,
    GetAwsNetworkPerformanceDataResultDict,
)
from .get_capacity_manager_attributes_request import (
    GetCapacityManagerAttributesRequest,
    GetCapacityManagerAttributesRequestDict,
)
from .get_capacity_manager_attributes_result import (
    GetCapacityManagerAttributesResult,
    GetCapacityManagerAttributesResultDict,
)
from .get_capacity_manager_metric_data_request import (
    GetCapacityManagerMetricDataRequest,
    GetCapacityManagerMetricDataRequestDict,
)
from .get_capacity_manager_metric_data_result import (
    GetCapacityManagerMetricDataResult,
    GetCapacityManagerMetricDataResultDict,
)
from .get_capacity_manager_metric_dimensions_request import (
    GetCapacityManagerMetricDimensionsRequest,
    GetCapacityManagerMetricDimensionsRequestDict,
)
from .get_capacity_manager_metric_dimensions_result import (
    GetCapacityManagerMetricDimensionsResult,
    GetCapacityManagerMetricDimensionsResultDict,
)
from .get_capacity_manager_monitored_tag_keys_request import (
    GetCapacityManagerMonitoredTagKeysRequest,
    GetCapacityManagerMonitoredTagKeysRequestDict,
)
from .get_capacity_manager_monitored_tag_keys_result import (
    GetCapacityManagerMonitoredTagKeysResult,
    GetCapacityManagerMonitoredTagKeysResultDict,
)
from .get_capacity_manager_supportability_scores_request import (
    GetCapacityManagerSupportabilityScoresRequest,
    GetCapacityManagerSupportabilityScoresRequestDict,
)
from .get_capacity_manager_supportability_scores_result import (
    GetCapacityManagerSupportabilityScoresResult,
    GetCapacityManagerSupportabilityScoresResultDict,
)
from .get_capacity_reservation_usage_request import (
    GetCapacityReservationUsageRequest,
    GetCapacityReservationUsageRequestDict,
)
from .get_capacity_reservation_usage_result import (
    GetCapacityReservationUsageResult,
    GetCapacityReservationUsageResultDict,
)
from .get_client_vpn_endpoint_authorization_policy_request import (
    GetClientVpnEndpointAuthorizationPolicyRequest,
    GetClientVpnEndpointAuthorizationPolicyRequestDict,
)
from .get_client_vpn_endpoint_authorization_policy_result import (
    GetClientVpnEndpointAuthorizationPolicyResult,
    GetClientVpnEndpointAuthorizationPolicyResultDict,
)
from .get_coip_pool_usage_request import GetCoipPoolUsageRequest, GetCoipPoolUsageRequestDict
from .get_coip_pool_usage_result import GetCoipPoolUsageResult, GetCoipPoolUsageResultDict
from .get_console_output_request import GetConsoleOutputRequest, GetConsoleOutputRequestDict
from .get_console_output_result import GetConsoleOutputResult, GetConsoleOutputResultDict
from .get_console_screenshot_request import GetConsoleScreenshotRequest, GetConsoleScreenshotRequestDict
from .get_console_screenshot_result import GetConsoleScreenshotResult, GetConsoleScreenshotResultDict
from .get_declarative_policies_report_summary_request import (
    GetDeclarativePoliciesReportSummaryRequest,
    GetDeclarativePoliciesReportSummaryRequestDict,
)
from .get_declarative_policies_report_summary_result import (
    GetDeclarativePoliciesReportSummaryResult,
    GetDeclarativePoliciesReportSummaryResultDict,
)
from .get_default_credit_specification_request import (
    GetDefaultCreditSpecificationRequest,
    GetDefaultCreditSpecificationRequestDict,
)
from .get_default_credit_specification_result import (
    GetDefaultCreditSpecificationResult,
    GetDefaultCreditSpecificationResultDict,
)
from .get_ebs_default_kms_key_id_request import GetEbsDefaultKmsKeyIdRequest, GetEbsDefaultKmsKeyIdRequestDict
from .get_ebs_default_kms_key_id_result import GetEbsDefaultKmsKeyIdResult, GetEbsDefaultKmsKeyIdResultDict
from .get_ebs_encryption_by_default_request import (
    GetEbsEncryptionByDefaultRequest,
    GetEbsEncryptionByDefaultRequestDict,
)
from .get_ebs_encryption_by_default_result import GetEbsEncryptionByDefaultResult, GetEbsEncryptionByDefaultResultDict
from .get_enabled_ipam_policy_request import GetEnabledIpamPolicyRequest, GetEnabledIpamPolicyRequestDict
from .get_enabled_ipam_policy_result import GetEnabledIpamPolicyResult, GetEnabledIpamPolicyResultDict
from .get_flow_logs_integration_template_request import (
    GetFlowLogsIntegrationTemplateRequest,
    GetFlowLogsIntegrationTemplateRequestDict,
)
from .get_flow_logs_integration_template_result import (
    GetFlowLogsIntegrationTemplateResult,
    GetFlowLogsIntegrationTemplateResultDict,
)
from .get_groups_for_capacity_reservation_request import (
    GetGroupsForCapacityReservationRequest,
    GetGroupsForCapacityReservationRequestDict,
)
from .get_groups_for_capacity_reservation_result import (
    GetGroupsForCapacityReservationResult,
    GetGroupsForCapacityReservationResultDict,
)
from .get_host_reservation_purchase_preview_request import (
    GetHostReservationPurchasePreviewRequest,
    GetHostReservationPurchasePreviewRequestDict,
)
from .get_host_reservation_purchase_preview_result import (
    GetHostReservationPurchasePreviewResult,
    GetHostReservationPurchasePreviewResultDict,
)
from .get_image_ancestry_request import GetImageAncestryRequest, GetImageAncestryRequestDict
from .get_image_ancestry_result import GetImageAncestryResult, GetImageAncestryResultDict
from .get_image_block_public_access_state_request import (
    GetImageBlockPublicAccessStateRequest,
    GetImageBlockPublicAccessStateRequestDict,
)
from .get_image_block_public_access_state_result import (
    GetImageBlockPublicAccessStateResult,
    GetImageBlockPublicAccessStateResultDict,
)
from .get_image_findings_request import GetImageFindingsRequest, GetImageFindingsRequestDict
from .get_image_findings_result import GetImageFindingsResult, GetImageFindingsResultDict
from .get_instance_metadata_defaults_request import (
    GetInstanceMetadataDefaultsRequest,
    GetInstanceMetadataDefaultsRequestDict,
)
from .get_instance_metadata_defaults_result import (
    GetInstanceMetadataDefaultsResult,
    GetInstanceMetadataDefaultsResultDict,
)
from .get_instance_tpm_ek_pub_request import GetInstanceTpmEkPubRequest, GetInstanceTpmEkPubRequestDict
from .get_instance_tpm_ek_pub_result import GetInstanceTpmEkPubResult, GetInstanceTpmEkPubResultDict
from .get_instance_types_from_instance_requirements_request import (
    GetInstanceTypesFromInstanceRequirementsRequest,
    GetInstanceTypesFromInstanceRequirementsRequestDict,
)
from .get_instance_types_from_instance_requirements_result import (
    GetInstanceTypesFromInstanceRequirementsResult,
    GetInstanceTypesFromInstanceRequirementsResultDict,
)
from .get_instance_uefi_data_request import GetInstanceUefiDataRequest, GetInstanceUefiDataRequestDict
from .get_instance_uefi_data_result import GetInstanceUefiDataResult, GetInstanceUefiDataResultDict
from .get_ipam_address_history_request import GetIpamAddressHistoryRequest, GetIpamAddressHistoryRequestDict
from .get_ipam_address_history_result import GetIpamAddressHistoryResult, GetIpamAddressHistoryResultDict
from .get_ipam_discovered_accounts_request import GetIpamDiscoveredAccountsRequest, GetIpamDiscoveredAccountsRequestDict
from .get_ipam_discovered_accounts_result import GetIpamDiscoveredAccountsResult, GetIpamDiscoveredAccountsResultDict
from .get_ipam_discovered_public_addresses_request import (
    GetIpamDiscoveredPublicAddressesRequest,
    GetIpamDiscoveredPublicAddressesRequestDict,
)
from .get_ipam_discovered_public_addresses_result import (
    GetIpamDiscoveredPublicAddressesResult,
    GetIpamDiscoveredPublicAddressesResultDict,
)
from .get_ipam_discovered_resource_cidrs_request import (
    GetIpamDiscoveredResourceCidrsRequest,
    GetIpamDiscoveredResourceCidrsRequestDict,
)
from .get_ipam_discovered_resource_cidrs_result import (
    GetIpamDiscoveredResourceCidrsResult,
    GetIpamDiscoveredResourceCidrsResultDict,
)
from .get_ipam_discovered_routes_request import GetIpamDiscoveredRoutesRequest, GetIpamDiscoveredRoutesRequestDict
from .get_ipam_discovered_routes_result import GetIpamDiscoveredRoutesResult, GetIpamDiscoveredRoutesResultDict
from .get_ipam_internet_registry_association_asns_request import (
    GetIpamInternetRegistryAssociationAsnsRequest,
    GetIpamInternetRegistryAssociationAsnsRequestDict,
)
from .get_ipam_internet_registry_association_asns_result import (
    GetIpamInternetRegistryAssociationAsnsResult,
    GetIpamInternetRegistryAssociationAsnsResultDict,
)
from .get_ipam_internet_registry_association_cidrs_request import (
    GetIpamInternetRegistryAssociationCidrsRequest,
    GetIpamInternetRegistryAssociationCidrsRequestDict,
)
from .get_ipam_internet_registry_association_cidrs_result import (
    GetIpamInternetRegistryAssociationCidrsResult,
    GetIpamInternetRegistryAssociationCidrsResultDict,
)
from .get_ipam_policy_allocation_rules_request import (
    GetIpamPolicyAllocationRulesRequest,
    GetIpamPolicyAllocationRulesRequestDict,
)
from .get_ipam_policy_allocation_rules_result import (
    GetIpamPolicyAllocationRulesResult,
    GetIpamPolicyAllocationRulesResultDict,
)
from .get_ipam_policy_organization_targets_request import (
    GetIpamPolicyOrganizationTargetsRequest,
    GetIpamPolicyOrganizationTargetsRequestDict,
)
from .get_ipam_policy_organization_targets_result import (
    GetIpamPolicyOrganizationTargetsResult,
    GetIpamPolicyOrganizationTargetsResultDict,
)
from .get_ipam_pool_allocations_request import GetIpamPoolAllocationsRequest, GetIpamPoolAllocationsRequestDict
from .get_ipam_pool_allocations_result import GetIpamPoolAllocationsResult, GetIpamPoolAllocationsResultDict
from .get_ipam_pool_cidrs_request import GetIpamPoolCidrsRequest, GetIpamPoolCidrsRequestDict
from .get_ipam_pool_cidrs_result import GetIpamPoolCidrsResult, GetIpamPoolCidrsResultDict
from .get_ipam_prefix_list_resolver_rules_request import (
    GetIpamPrefixListResolverRulesRequest,
    GetIpamPrefixListResolverRulesRequestDict,
)
from .get_ipam_prefix_list_resolver_rules_result import (
    GetIpamPrefixListResolverRulesResult,
    GetIpamPrefixListResolverRulesResultDict,
)
from .get_ipam_prefix_list_resolver_version_entries_request import (
    GetIpamPrefixListResolverVersionEntriesRequest,
    GetIpamPrefixListResolverVersionEntriesRequestDict,
)
from .get_ipam_prefix_list_resolver_version_entries_result import (
    GetIpamPrefixListResolverVersionEntriesResult,
    GetIpamPrefixListResolverVersionEntriesResultDict,
)
from .get_ipam_prefix_list_resolver_versions_request import (
    GetIpamPrefixListResolverVersionsRequest,
    GetIpamPrefixListResolverVersionsRequestDict,
)
from .get_ipam_prefix_list_resolver_versions_result import (
    GetIpamPrefixListResolverVersionsResult,
    GetIpamPrefixListResolverVersionsResultDict,
)
from .get_ipam_resource_cidrs_request import GetIpamResourceCidrsRequest, GetIpamResourceCidrsRequestDict
from .get_ipam_resource_cidrs_result import GetIpamResourceCidrsResult, GetIpamResourceCidrsResultDict
from .get_ipam_route_origin_authorizations_request import (
    GetIpamRouteOriginAuthorizationsRequest,
    GetIpamRouteOriginAuthorizationsRequestDict,
)
from .get_ipam_route_origin_authorizations_result import (
    GetIpamRouteOriginAuthorizationsResult,
    GetIpamRouteOriginAuthorizationsResultDict,
)
from .get_ipam_route_protection_findings_request import (
    GetIpamRouteProtectionFindingsRequest,
    GetIpamRouteProtectionFindingsRequestDict,
)
from .get_ipam_route_protection_findings_result import (
    GetIpamRouteProtectionFindingsResult,
    GetIpamRouteProtectionFindingsResultDict,
)
from .get_ipam_routing_policy_registration_deltas_request import (
    GetIpamRoutingPolicyRegistrationDeltasRequest,
    GetIpamRoutingPolicyRegistrationDeltasRequestDict,
)
from .get_ipam_routing_policy_registration_deltas_result import (
    GetIpamRoutingPolicyRegistrationDeltasResult,
    GetIpamRoutingPolicyRegistrationDeltasResultDict,
)
from .get_ipam_routing_policy_registrations_request import (
    GetIpamRoutingPolicyRegistrationsRequest,
    GetIpamRoutingPolicyRegistrationsRequestDict,
)
from .get_ipam_routing_policy_registrations_result import (
    GetIpamRoutingPolicyRegistrationsResult,
    GetIpamRoutingPolicyRegistrationsResultDict,
)
from .get_launch_template_data_request import GetLaunchTemplateDataRequest, GetLaunchTemplateDataRequestDict
from .get_launch_template_data_result import GetLaunchTemplateDataResult, GetLaunchTemplateDataResultDict
from .get_managed_prefix_list_associations_request import (
    GetManagedPrefixListAssociationsRequest,
    GetManagedPrefixListAssociationsRequestDict,
)
from .get_managed_prefix_list_associations_result import (
    GetManagedPrefixListAssociationsResult,
    GetManagedPrefixListAssociationsResultDict,
)
from .get_managed_prefix_list_entries_request import (
    GetManagedPrefixListEntriesRequest,
    GetManagedPrefixListEntriesRequestDict,
)
from .get_managed_prefix_list_entries_result import (
    GetManagedPrefixListEntriesResult,
    GetManagedPrefixListEntriesResultDict,
)
from .get_managed_resource_visibility_request import (
    GetManagedResourceVisibilityRequest,
    GetManagedResourceVisibilityRequestDict,
)
from .get_managed_resource_visibility_result import (
    GetManagedResourceVisibilityResult,
    GetManagedResourceVisibilityResultDict,
)
from .get_network_insights_access_scope_analysis_findings_request import (
    GetNetworkInsightsAccessScopeAnalysisFindingsRequest,
    GetNetworkInsightsAccessScopeAnalysisFindingsRequestDict,
)
from .get_network_insights_access_scope_analysis_findings_result import (
    GetNetworkInsightsAccessScopeAnalysisFindingsResult,
    GetNetworkInsightsAccessScopeAnalysisFindingsResultDict,
)
from .get_network_insights_access_scope_content_request import (
    GetNetworkInsightsAccessScopeContentRequest,
    GetNetworkInsightsAccessScopeContentRequestDict,
)
from .get_network_insights_access_scope_content_result import (
    GetNetworkInsightsAccessScopeContentResult,
    GetNetworkInsightsAccessScopeContentResultDict,
)
from .get_password_data_request import GetPasswordDataRequest, GetPasswordDataRequestDict
from .get_password_data_result import GetPasswordDataResult, GetPasswordDataResultDict
from .get_reserved_instances_exchange_quote_request import (
    GetReservedInstancesExchangeQuoteRequest,
    GetReservedInstancesExchangeQuoteRequestDict,
)
from .get_reserved_instances_exchange_quote_result import (
    GetReservedInstancesExchangeQuoteResult,
    GetReservedInstancesExchangeQuoteResultDict,
)
from .get_route_server_associations_request import (
    GetRouteServerAssociationsRequest,
    GetRouteServerAssociationsRequestDict,
)
from .get_route_server_associations_result import GetRouteServerAssociationsResult, GetRouteServerAssociationsResultDict
from .get_route_server_propagations_request import (
    GetRouteServerPropagationsRequest,
    GetRouteServerPropagationsRequestDict,
)
from .get_route_server_propagations_result import GetRouteServerPropagationsResult, GetRouteServerPropagationsResultDict
from .get_route_server_routing_database_request import (
    GetRouteServerRoutingDatabaseRequest,
    GetRouteServerRoutingDatabaseRequestDict,
)
from .get_route_server_routing_database_result import (
    GetRouteServerRoutingDatabaseResult,
    GetRouteServerRoutingDatabaseResultDict,
)
from .get_security_groups_for_vpc_request import GetSecurityGroupsForVpcRequest, GetSecurityGroupsForVpcRequestDict
from .get_security_groups_for_vpc_result import GetSecurityGroupsForVpcResult, GetSecurityGroupsForVpcResultDict
from .get_serial_console_access_status_request import (
    GetSerialConsoleAccessStatusRequest,
    GetSerialConsoleAccessStatusRequestDict,
)
from .get_serial_console_access_status_result import (
    GetSerialConsoleAccessStatusResult,
    GetSerialConsoleAccessStatusResultDict,
)
from .get_snapshot_block_public_access_state_request import (
    GetSnapshotBlockPublicAccessStateRequest,
    GetSnapshotBlockPublicAccessStateRequestDict,
)
from .get_snapshot_block_public_access_state_result import (
    GetSnapshotBlockPublicAccessStateResult,
    GetSnapshotBlockPublicAccessStateResultDict,
)
from .get_spot_placement_scores_request import GetSpotPlacementScoresRequest, GetSpotPlacementScoresRequestDict
from .get_spot_placement_scores_result import GetSpotPlacementScoresResult, GetSpotPlacementScoresResultDict
from .get_subnet_cidr_reservations_request import GetSubnetCidrReservationsRequest, GetSubnetCidrReservationsRequestDict
from .get_subnet_cidr_reservations_result import GetSubnetCidrReservationsResult, GetSubnetCidrReservationsResultDict
from .get_transit_gateway_attachment_nat_configuration_request import (
    GetTransitGatewayAttachmentNatConfigurationRequest,
    GetTransitGatewayAttachmentNatConfigurationRequestDict,
)
from .get_transit_gateway_attachment_nat_configuration_result import (
    GetTransitGatewayAttachmentNatConfigurationResult,
    GetTransitGatewayAttachmentNatConfigurationResultDict,
)
from .get_transit_gateway_attachment_propagations_request import (
    GetTransitGatewayAttachmentPropagationsRequest,
    GetTransitGatewayAttachmentPropagationsRequestDict,
)
from .get_transit_gateway_attachment_propagations_result import (
    GetTransitGatewayAttachmentPropagationsResult,
    GetTransitGatewayAttachmentPropagationsResultDict,
)
from .get_transit_gateway_metering_policy_entries_request import (
    GetTransitGatewayMeteringPolicyEntriesRequest,
    GetTransitGatewayMeteringPolicyEntriesRequestDict,
)
from .get_transit_gateway_metering_policy_entries_result import (
    GetTransitGatewayMeteringPolicyEntriesResult,
    GetTransitGatewayMeteringPolicyEntriesResultDict,
)
from .get_transit_gateway_multicast_domain_associations_request import (
    GetTransitGatewayMulticastDomainAssociationsRequest,
    GetTransitGatewayMulticastDomainAssociationsRequestDict,
)
from .get_transit_gateway_multicast_domain_associations_result import (
    GetTransitGatewayMulticastDomainAssociationsResult,
    GetTransitGatewayMulticastDomainAssociationsResultDict,
)
from .get_transit_gateway_policy_table_associations_request import (
    GetTransitGatewayPolicyTableAssociationsRequest,
    GetTransitGatewayPolicyTableAssociationsRequestDict,
)
from .get_transit_gateway_policy_table_associations_result import (
    GetTransitGatewayPolicyTableAssociationsResult,
    GetTransitGatewayPolicyTableAssociationsResultDict,
)
from .get_transit_gateway_policy_table_entries_request import (
    GetTransitGatewayPolicyTableEntriesRequest,
    GetTransitGatewayPolicyTableEntriesRequestDict,
)
from .get_transit_gateway_policy_table_entries_result import (
    GetTransitGatewayPolicyTableEntriesResult,
    GetTransitGatewayPolicyTableEntriesResultDict,
)
from .get_transit_gateway_prefix_list_references_request import (
    GetTransitGatewayPrefixListReferencesRequest,
    GetTransitGatewayPrefixListReferencesRequestDict,
)
from .get_transit_gateway_prefix_list_references_result import (
    GetTransitGatewayPrefixListReferencesResult,
    GetTransitGatewayPrefixListReferencesResultDict,
)
from .get_transit_gateway_route_table_associations_request import (
    GetTransitGatewayRouteTableAssociationsRequest,
    GetTransitGatewayRouteTableAssociationsRequestDict,
)
from .get_transit_gateway_route_table_associations_result import (
    GetTransitGatewayRouteTableAssociationsResult,
    GetTransitGatewayRouteTableAssociationsResultDict,
)
from .get_transit_gateway_route_table_propagations_request import (
    GetTransitGatewayRouteTablePropagationsRequest,
    GetTransitGatewayRouteTablePropagationsRequestDict,
)
from .get_transit_gateway_route_table_propagations_result import (
    GetTransitGatewayRouteTablePropagationsResult,
    GetTransitGatewayRouteTablePropagationsResultDict,
)
from .get_verified_access_endpoint_policy_request import (
    GetVerifiedAccessEndpointPolicyRequest,
    GetVerifiedAccessEndpointPolicyRequestDict,
)
from .get_verified_access_endpoint_policy_result import (
    GetVerifiedAccessEndpointPolicyResult,
    GetVerifiedAccessEndpointPolicyResultDict,
)
from .get_verified_access_endpoint_targets_request import (
    GetVerifiedAccessEndpointTargetsRequest,
    GetVerifiedAccessEndpointTargetsRequestDict,
)
from .get_verified_access_endpoint_targets_result import (
    GetVerifiedAccessEndpointTargetsResult,
    GetVerifiedAccessEndpointTargetsResultDict,
)
from .get_verified_access_group_policy_request import (
    GetVerifiedAccessGroupPolicyRequest,
    GetVerifiedAccessGroupPolicyRequestDict,
)
from .get_verified_access_group_policy_result import (
    GetVerifiedAccessGroupPolicyResult,
    GetVerifiedAccessGroupPolicyResultDict,
)
from .get_vpc_resources_blocking_encryption_enforcement_request import (
    GetVpcResourcesBlockingEncryptionEnforcementRequest,
    GetVpcResourcesBlockingEncryptionEnforcementRequestDict,
)
from .get_vpc_resources_blocking_encryption_enforcement_result import (
    GetVpcResourcesBlockingEncryptionEnforcementResult,
    GetVpcResourcesBlockingEncryptionEnforcementResultDict,
)
from .get_vpn_connection_device_sample_configuration_request import (
    GetVpnConnectionDeviceSampleConfigurationRequest,
    GetVpnConnectionDeviceSampleConfigurationRequestDict,
)
from .get_vpn_connection_device_sample_configuration_result import (
    GetVpnConnectionDeviceSampleConfigurationResult,
    GetVpnConnectionDeviceSampleConfigurationResultDict,
)
from .get_vpn_connection_device_types_request import (
    GetVpnConnectionDeviceTypesRequest,
    GetVpnConnectionDeviceTypesRequestDict,
)
from .get_vpn_connection_device_types_result import (
    GetVpnConnectionDeviceTypesResult,
    GetVpnConnectionDeviceTypesResultDict,
)
from .get_vpn_tunnel_replacement_status_request import (
    GetVpnTunnelReplacementStatusRequest,
    GetVpnTunnelReplacementStatusRequestDict,
)
from .get_vpn_tunnel_replacement_status_result import (
    GetVpnTunnelReplacementStatusResult,
    GetVpnTunnelReplacementStatusResultDict,
)
from .gpu_device_info import GpuDeviceInfo, GpuDeviceInfoDict
from .gpu_device_memory_info import GpuDeviceMemoryInfo, GpuDeviceMemoryInfoDict
from .gpu_info import GpuInfo, GpuInfoDict
from .group_identifier import GroupIdentifier, GroupIdentifierDict
from .health_check_path_destination_request_object import (
    HealthCheckPathDestinationRequestObject,
    HealthCheckPathDestinationRequestObjectDict,
)
from .health_check_path_destination_response_object import (
    HealthCheckPathDestinationResponseObject,
    HealthCheckPathDestinationResponseObjectDict,
)
from .health_check_path_request_object import HealthCheckPathRequestObject, HealthCheckPathRequestObjectDict
from .health_check_path_response_object import HealthCheckPathResponseObject, HealthCheckPathResponseObjectDict
from .health_check_path_source_request_object import (
    HealthCheckPathSourceRequestObject,
    HealthCheckPathSourceRequestObjectDict,
)
from .health_check_path_source_response_object import (
    HealthCheckPathSourceResponseObject,
    HealthCheckPathSourceResponseObjectDict,
)
from .hibernation_options import HibernationOptions, HibernationOptionsDict
from .hibernation_options_request import HibernationOptionsRequest, HibernationOptionsRequestDict
from .history_record import HistoryRecord, HistoryRecordDict
from .history_record_entry import HistoryRecordEntry, HistoryRecordEntryDict
from .host import Host, HostDict
from .host_cpu_options import HostCpuOptions, HostCpuOptionsDict
from .host_cpu_options_request import HostCpuOptionsRequest, HostCpuOptionsRequestDict
from .host_instance import HostInstance, HostInstanceDict
from .host_offering import HostOffering, HostOfferingDict
from .host_properties import HostProperties, HostPropertiesDict
from .host_reservation import HostReservation, HostReservationDict
from .iam_instance_profile import IamInstanceProfile, IamInstanceProfileDict
from .iam_instance_profile_association import IamInstanceProfileAssociation, IamInstanceProfileAssociationDict
from .iam_instance_profile_specification import IamInstanceProfileSpecification, IamInstanceProfileSpecificationDict
from .icmp_type_code import IcmpTypeCode, IcmpTypeCodeDict
from .id_format import IdFormat, IdFormatDict
from .ike_versions_list_value import IkeVersionsListValue, IkeVersionsListValueDict
from .ike_versions_request_list_value import IkeVersionsRequestListValue, IkeVersionsRequestListValueDict
from .image import Image, ImageDict
from .image_ancestry_entry import ImageAncestryEntry, ImageAncestryEntryDict
from .image_attribute import ImageAttribute, ImageAttributeDict
from .image_criterion import ImageCriterion, ImageCriterionDict
from .image_criterion_request import ImageCriterionRequest, ImageCriterionRequestDict
from .image_disk_container import ImageDiskContainer, ImageDiskContainerDict
from .image_finding import ImageFinding, ImageFindingDict
from .image_metadata import ImageMetadata, ImageMetadataDict
from .image_recycle_bin_info import ImageRecycleBinInfo, ImageRecycleBinInfoDict
from .image_reference import ImageReference, ImageReferenceDict
from .image_usage_report import ImageUsageReport, ImageUsageReportDict
from .image_usage_report_entry import ImageUsageReportEntry, ImageUsageReportEntryDict
from .image_usage_resource_type import ImageUsageResourceType, ImageUsageResourceTypeDict
from .image_usage_resource_type_option import ImageUsageResourceTypeOption, ImageUsageResourceTypeOptionDict
from .image_usage_resource_type_option_request import (
    ImageUsageResourceTypeOptionRequest,
    ImageUsageResourceTypeOptionRequestDict,
)
from .image_usage_resource_type_request import ImageUsageResourceTypeRequest, ImageUsageResourceTypeRequestDict
from .image_watermark import ImageWatermark, ImageWatermarkDict
from .image_watermark_filter_request import ImageWatermarkFilterRequest, ImageWatermarkFilterRequestDict
from .image_watermark_filter_response import ImageWatermarkFilterResponse, ImageWatermarkFilterResponseDict
from .import_client_vpn_client_certificate_revocation_list_request import (
    ImportClientVpnClientCertificateRevocationListRequest,
    ImportClientVpnClientCertificateRevocationListRequestDict,
)
from .import_client_vpn_client_certificate_revocation_list_result import (
    ImportClientVpnClientCertificateRevocationListResult,
    ImportClientVpnClientCertificateRevocationListResultDict,
)
from .import_image_license_configuration_request import (
    ImportImageLicenseConfigurationRequest,
    ImportImageLicenseConfigurationRequestDict,
)
from .import_image_license_configuration_response import (
    ImportImageLicenseConfigurationResponse,
    ImportImageLicenseConfigurationResponseDict,
)
from .import_image_request import ImportImageRequest, ImportImageRequestDict
from .import_image_result import ImportImageResult, ImportImageResultDict
from .import_image_task import ImportImageTask, ImportImageTaskDict
from .import_instance_launch_specification import (
    ImportInstanceLaunchSpecification,
    ImportInstanceLaunchSpecificationDict,
)
from .import_instance_request import ImportInstanceRequest, ImportInstanceRequestDict
from .import_instance_result import ImportInstanceResult, ImportInstanceResultDict
from .import_instance_task_details import ImportInstanceTaskDetails, ImportInstanceTaskDetailsDict
from .import_instance_volume_detail_item import ImportInstanceVolumeDetailItem, ImportInstanceVolumeDetailItemDict
from .import_key_pair_request import ImportKeyPairRequest, ImportKeyPairRequestDict
from .import_key_pair_result import ImportKeyPairResult, ImportKeyPairResultDict
from .import_snapshot_request import ImportSnapshotRequest, ImportSnapshotRequestDict
from .import_snapshot_result import ImportSnapshotResult, ImportSnapshotResultDict
from .import_snapshot_task import ImportSnapshotTask, ImportSnapshotTaskDict
from .import_volume_request import ImportVolumeRequest, ImportVolumeRequestDict
from .import_volume_result import ImportVolumeResult, ImportVolumeResultDict
from .import_volume_task_details import ImportVolumeTaskDetails, ImportVolumeTaskDetailsDict
from .inference_accelerator_info import InferenceAcceleratorInfo, InferenceAcceleratorInfoDict
from .inference_device_info import InferenceDeviceInfo, InferenceDeviceInfoDict
from .inference_device_memory_info import InferenceDeviceMemoryInfo, InferenceDeviceMemoryInfoDict
from .initialization_status_details import InitializationStatusDetails, InitializationStatusDetailsDict
from .instance import Instance, InstanceDict
from .instance_application_status import InstanceApplicationStatus, InstanceApplicationStatusDict
from .instance_attachment_ena_srd_specification import (
    InstanceAttachmentEnaSrdSpecification,
    InstanceAttachmentEnaSrdSpecificationDict,
)
from .instance_attachment_ena_srd_udp_specification import (
    InstanceAttachmentEnaSrdUdpSpecification,
    InstanceAttachmentEnaSrdUdpSpecificationDict,
)
from .instance_attribute import InstanceAttribute, InstanceAttributeDict
from .instance_block_device_mapping import InstanceBlockDeviceMapping, InstanceBlockDeviceMappingDict
from .instance_block_device_mapping_specification import (
    InstanceBlockDeviceMappingSpecification,
    InstanceBlockDeviceMappingSpecificationDict,
)
from .instance_capacity import InstanceCapacity, InstanceCapacityDict
from .instance_connect_endpoint_dns_names import InstanceConnectEndpointDnsNames, InstanceConnectEndpointDnsNamesDict
from .instance_connect_endpoint_public_dns_names import (
    InstanceConnectEndpointPublicDnsNames,
    InstanceConnectEndpointPublicDnsNamesDict,
)
from .instance_count import InstanceCount, InstanceCountDict
from .instance_credit_specification import InstanceCreditSpecification, InstanceCreditSpecificationDict
from .instance_credit_specification_request import (
    InstanceCreditSpecificationRequest,
    InstanceCreditSpecificationRequestDict,
)
from .instance_event_window import InstanceEventWindow, InstanceEventWindowDict
from .instance_event_window_association_request import (
    InstanceEventWindowAssociationRequest,
    InstanceEventWindowAssociationRequestDict,
)
from .instance_event_window_association_target import (
    InstanceEventWindowAssociationTarget,
    InstanceEventWindowAssociationTargetDict,
)
from .instance_event_window_disassociation_request import (
    InstanceEventWindowDisassociationRequest,
    InstanceEventWindowDisassociationRequestDict,
)
from .instance_event_window_state_change import InstanceEventWindowStateChange, InstanceEventWindowStateChangeDict
from .instance_event_window_time_range import InstanceEventWindowTimeRange, InstanceEventWindowTimeRangeDict
from .instance_event_window_time_range_request import (
    InstanceEventWindowTimeRangeRequest,
    InstanceEventWindowTimeRangeRequestDict,
)
from .instance_export_details import InstanceExportDetails, InstanceExportDetailsDict
from .instance_family_credit_specification import (
    InstanceFamilyCreditSpecification,
    InstanceFamilyCreditSpecificationDict,
)
from .instance_image_metadata import InstanceImageMetadata, InstanceImageMetadataDict
from .instance_ipv4_prefix import InstanceIpv4Prefix, InstanceIpv4PrefixDict
from .instance_ipv6_address import InstanceIpv6Address, InstanceIpv6AddressDict
from .instance_ipv6_address_request import InstanceIpv6AddressRequest, InstanceIpv6AddressRequestDict
from .instance_ipv6_prefix import InstanceIpv6Prefix, InstanceIpv6PrefixDict
from .instance_maintenance_options import InstanceMaintenanceOptions, InstanceMaintenanceOptionsDict
from .instance_maintenance_options_request import (
    InstanceMaintenanceOptionsRequest,
    InstanceMaintenanceOptionsRequestDict,
)
from .instance_market_options_request import InstanceMarketOptionsRequest, InstanceMarketOptionsRequestDict
from .instance_metadata_defaults_response import InstanceMetadataDefaultsResponse, InstanceMetadataDefaultsResponseDict
from .instance_metadata_options_request import InstanceMetadataOptionsRequest, InstanceMetadataOptionsRequestDict
from .instance_metadata_options_response import InstanceMetadataOptionsResponse, InstanceMetadataOptionsResponseDict
from .instance_metadata_options_response_amazon_elastic_compute_cloud_operations_api import (
    InstanceMetadataOptionsResponseAmazonElasticComputeCloudOperationsApi,
    InstanceMetadataOptionsResponseAmazonElasticComputeCloudOperationsApiDict,
)
from .instance_monitoring import InstanceMonitoring, InstanceMonitoringDict
from .instance_network_interface import InstanceNetworkInterface, InstanceNetworkInterfaceDict
from .instance_network_interface_association import (
    InstanceNetworkInterfaceAssociation,
    InstanceNetworkInterfaceAssociationDict,
)
from .instance_network_interface_attachment import (
    InstanceNetworkInterfaceAttachment,
    InstanceNetworkInterfaceAttachmentDict,
)
from .instance_network_interface_specification import (
    InstanceNetworkInterfaceSpecification,
    InstanceNetworkInterfaceSpecificationDict,
)
from .instance_network_performance_options import (
    InstanceNetworkPerformanceOptions,
    InstanceNetworkPerformanceOptionsDict,
)
from .instance_network_performance_options_request import (
    InstanceNetworkPerformanceOptionsRequest,
    InstanceNetworkPerformanceOptionsRequestDict,
)
from .instance_private_ip_address import InstancePrivateIpAddress, InstancePrivateIpAddressDict
from .instance_requirements import InstanceRequirements, InstanceRequirementsDict
from .instance_requirements_request import InstanceRequirementsRequest, InstanceRequirementsRequestDict
from .instance_requirements_with_metadata_request import (
    InstanceRequirementsWithMetadataRequest,
    InstanceRequirementsWithMetadataRequestDict,
)
from .instance_secondary_interface import InstanceSecondaryInterface, InstanceSecondaryInterfaceDict
from .instance_secondary_interface_attachment import (
    InstanceSecondaryInterfaceAttachment,
    InstanceSecondaryInterfaceAttachmentDict,
)
from .instance_secondary_interface_private_ip_address import (
    InstanceSecondaryInterfacePrivateIpAddress,
    InstanceSecondaryInterfacePrivateIpAddressDict,
)
from .instance_secondary_interface_private_ip_address_request import (
    InstanceSecondaryInterfacePrivateIpAddressRequest,
    InstanceSecondaryInterfacePrivateIpAddressRequestDict,
)
from .instance_secondary_interface_specification_request import (
    InstanceSecondaryInterfaceSpecificationRequest,
    InstanceSecondaryInterfaceSpecificationRequestDict,
)
from .instance_specification import InstanceSpecification, InstanceSpecificationDict
from .instance_state import InstanceState, InstanceStateDict
from .instance_state_change import InstanceStateChange, InstanceStateChangeDict
from .instance_status import InstanceStatus, InstanceStatusDict
from .instance_status_details import InstanceStatusDetails, InstanceStatusDetailsDict
from .instance_status_event import InstanceStatusEvent, InstanceStatusEventDict
from .instance_status_event_amazon_elastic_compute_cloud_operations_api import (
    InstanceStatusEventAmazonElasticComputeCloudOperationsApi,
    InstanceStatusEventAmazonElasticComputeCloudOperationsApiDict,
)
from .instance_status_summary import InstanceStatusSummary, InstanceStatusSummaryDict
from .instance_storage_info import InstanceStorageInfo, InstanceStorageInfoDict
from .instance_tag_notification_attribute import InstanceTagNotificationAttribute, InstanceTagNotificationAttributeDict
from .instance_topology import InstanceTopology, InstanceTopologyDict
from .instance_type_info import InstanceTypeInfo, InstanceTypeInfoDict
from .instance_type_info_from_instance_requirements import (
    InstanceTypeInfoFromInstanceRequirements,
    InstanceTypeInfoFromInstanceRequirementsDict,
)
from .instance_type_item import InstanceTypeItem, InstanceTypeItemDict
from .instance_type_offering import InstanceTypeOffering, InstanceTypeOfferingDict
from .instance_type_specification import InstanceTypeSpecification, InstanceTypeSpecificationDict
from .instance_type_specification_request import InstanceTypeSpecificationRequest, InstanceTypeSpecificationRequestDict
from .instance_usage import InstanceUsage, InstanceUsageDict
from .integrate_services import IntegrateServices, IntegrateServicesDict
from .internet_gateway import InternetGateway, InternetGatewayDict
from .internet_gateway_attachment import InternetGatewayAttachment, InternetGatewayAttachmentDict
from .interruptible_capacity_allocation import InterruptibleCapacityAllocation, InterruptibleCapacityAllocationDict
from .interruptible_capacity_allocation_amazon_elastic_compute_cloud_operations_api import (
    InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApi,
    InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApiDict,
)
from .interruption_info import InterruptionInfo, InterruptionInfoDict
from .ip_permission import IpPermission, IpPermissionDict
from .ip_range import IpRange, IpRangeDict
from .ipam import Ipam, IpamDict
from .ipam_address_history_record import IpamAddressHistoryRecord, IpamAddressHistoryRecordDict
from .ipam_cidr_authorization_context import IpamCidrAuthorizationContext, IpamCidrAuthorizationContextDict
from .ipam_discovered_account import IpamDiscoveredAccount, IpamDiscoveredAccountDict
from .ipam_discovered_public_address import IpamDiscoveredPublicAddress, IpamDiscoveredPublicAddressDict
from .ipam_discovered_resource_cidr import IpamDiscoveredResourceCidr, IpamDiscoveredResourceCidrDict
from .ipam_discovered_route import IpamDiscoveredRoute, IpamDiscoveredRouteDict
from .ipam_discovery_failure_reason import IpamDiscoveryFailureReason, IpamDiscoveryFailureReasonDict
from .ipam_external_resource_verification_token import (
    IpamExternalResourceVerificationToken,
    IpamExternalResourceVerificationTokenDict,
)
from .ipam_internet_registry_association import IpamInternetRegistryAssociation, IpamInternetRegistryAssociationDict
from .ipam_internet_registry_association_asn import (
    IpamInternetRegistryAssociationAsn,
    IpamInternetRegistryAssociationAsnDict,
)
from .ipam_internet_registry_association_cidr import (
    IpamInternetRegistryAssociationCidr,
    IpamInternetRegistryAssociationCidrDict,
)
from .ipam_operating_region import IpamOperatingRegion, IpamOperatingRegionDict
from .ipam_organizational_unit_exclusion import IpamOrganizationalUnitExclusion, IpamOrganizationalUnitExclusionDict
from .ipam_policy import IpamPolicy, IpamPolicyDict
from .ipam_policy_allocation_rule import IpamPolicyAllocationRule, IpamPolicyAllocationRuleDict
from .ipam_policy_allocation_rule_request import IpamPolicyAllocationRuleRequest, IpamPolicyAllocationRuleRequestDict
from .ipam_policy_document import IpamPolicyDocument, IpamPolicyDocumentDict
from .ipam_policy_organization_target import IpamPolicyOrganizationTarget, IpamPolicyOrganizationTargetDict
from .ipam_pool import IpamPool, IpamPoolDict
from .ipam_pool_allocation import IpamPoolAllocation, IpamPoolAllocationDict
from .ipam_pool_allocation_amazon_elastic_compute_cloud_operations_api import (
    IpamPoolAllocationAmazonElasticComputeCloudOperationsApi,
    IpamPoolAllocationAmazonElasticComputeCloudOperationsApiDict,
)
from .ipam_pool_cidr import IpamPoolCidr, IpamPoolCidrDict
from .ipam_pool_cidr_failure_reason import IpamPoolCidrFailureReason, IpamPoolCidrFailureReasonDict
from .ipam_pool_source_resource import IpamPoolSourceResource, IpamPoolSourceResourceDict
from .ipam_pool_source_resource_request import IpamPoolSourceResourceRequest, IpamPoolSourceResourceRequestDict
from .ipam_prefix_list_resolver import IpamPrefixListResolver, IpamPrefixListResolverDict
from .ipam_prefix_list_resolver_rule import IpamPrefixListResolverRule, IpamPrefixListResolverRuleDict
from .ipam_prefix_list_resolver_rule_condition import (
    IpamPrefixListResolverRuleCondition,
    IpamPrefixListResolverRuleConditionDict,
)
from .ipam_prefix_list_resolver_rule_condition_request import (
    IpamPrefixListResolverRuleConditionRequest,
    IpamPrefixListResolverRuleConditionRequestDict,
)
from .ipam_prefix_list_resolver_rule_request import (
    IpamPrefixListResolverRuleRequest,
    IpamPrefixListResolverRuleRequestDict,
)
from .ipam_prefix_list_resolver_target import IpamPrefixListResolverTarget, IpamPrefixListResolverTargetDict
from .ipam_prefix_list_resolver_version import IpamPrefixListResolverVersion, IpamPrefixListResolverVersionDict
from .ipam_prefix_list_resolver_version_entry import (
    IpamPrefixListResolverVersionEntry,
    IpamPrefixListResolverVersionEntryDict,
)
from .ipam_public_address_security_group import IpamPublicAddressSecurityGroup, IpamPublicAddressSecurityGroupDict
from .ipam_public_address_tag import IpamPublicAddressTag, IpamPublicAddressTagDict
from .ipam_public_address_tags import IpamPublicAddressTags, IpamPublicAddressTagsDict
from .ipam_resource_cidr import IpamResourceCidr, IpamResourceCidrDict
from .ipam_resource_discovery import IpamResourceDiscovery, IpamResourceDiscoveryDict
from .ipam_resource_discovery_association import IpamResourceDiscoveryAssociation, IpamResourceDiscoveryAssociationDict
from .ipam_resource_discovery_association_amazon_elastic_compute_cloud_operations_api import (
    IpamResourceDiscoveryAssociationAmazonElasticComputeCloudOperationsApi,
    IpamResourceDiscoveryAssociationAmazonElasticComputeCloudOperationsApiDict,
)
from .ipam_resource_tag import IpamResourceTag, IpamResourceTagDict
from .ipam_route_origin_authorization import IpamRouteOriginAuthorization, IpamRouteOriginAuthorizationDict
from .ipam_route_origin_authorization_info import IpamRouteOriginAuthorizationInfo, IpamRouteOriginAuthorizationInfoDict
from .ipam_route_overlap import IpamRouteOverlap, IpamRouteOverlapDict
from .ipam_route_protection_finding import IpamRouteProtectionFinding, IpamRouteProtectionFindingDict
from .ipam_routing_policy_registration import IpamRoutingPolicyRegistration, IpamRoutingPolicyRegistrationDict
from .ipam_routing_policy_registration_delta import (
    IpamRoutingPolicyRegistrationDelta,
    IpamRoutingPolicyRegistrationDeltaDict,
)
from .ipam_routing_policy_registration_delta_amazon_elastic_compute_cloud_operations_api import (
    IpamRoutingPolicyRegistrationDeltaAmazonElasticComputeCloudOperationsApi,
    IpamRoutingPolicyRegistrationDeltaAmazonElasticComputeCloudOperationsApiDict,
)
from .ipam_scope import IpamScope, IpamScopeDict
from .ipam_scope_external_authority_configuration import (
    IpamScopeExternalAuthorityConfiguration,
    IpamScopeExternalAuthorityConfigurationDict,
)
from .ipv4_prefix_specification import Ipv4PrefixSpecification, Ipv4PrefixSpecificationDict
from .ipv4_prefix_specification_request import Ipv4PrefixSpecificationRequest, Ipv4PrefixSpecificationRequestDict
from .ipv4_prefix_specification_response import Ipv4PrefixSpecificationResponse, Ipv4PrefixSpecificationResponseDict
from .ipv6_cidr_association import Ipv6CidrAssociation, Ipv6CidrAssociationDict
from .ipv6_cidr_block import Ipv6CidrBlock, Ipv6CidrBlockDict
from .ipv6_pool import Ipv6Pool, Ipv6PoolDict
from .ipv6_prefix_specification import Ipv6PrefixSpecification, Ipv6PrefixSpecificationDict
from .ipv6_prefix_specification_request import Ipv6PrefixSpecificationRequest, Ipv6PrefixSpecificationRequestDict
from .ipv6_prefix_specification_response import Ipv6PrefixSpecificationResponse, Ipv6PrefixSpecificationResponseDict
from .ipv6_range import Ipv6Range, Ipv6RangeDict
from .key_pair import KeyPair, KeyPairDict
from .key_pair_info import KeyPairInfo, KeyPairInfoDict
from .last_error import LastError, LastErrorDict
from .launch_permission import LaunchPermission, LaunchPermissionDict
from .launch_permission_modifications import LaunchPermissionModifications, LaunchPermissionModificationsDict
from .launch_specification import LaunchSpecification, LaunchSpecificationDict
from .launch_template import LaunchTemplate, LaunchTemplateDict
from .launch_template_and_overrides_response import (
    LaunchTemplateAndOverridesResponse,
    LaunchTemplateAndOverridesResponseDict,
)
from .launch_template_block_device_mapping import LaunchTemplateBlockDeviceMapping, LaunchTemplateBlockDeviceMappingDict
from .launch_template_block_device_mapping_request import (
    LaunchTemplateBlockDeviceMappingRequest,
    LaunchTemplateBlockDeviceMappingRequestDict,
)
from .launch_template_capacity_reservation_specification_request import (
    LaunchTemplateCapacityReservationSpecificationRequest,
    LaunchTemplateCapacityReservationSpecificationRequestDict,
)
from .launch_template_capacity_reservation_specification_response import (
    LaunchTemplateCapacityReservationSpecificationResponse,
    LaunchTemplateCapacityReservationSpecificationResponseDict,
)
from .launch_template_config import LaunchTemplateConfig, LaunchTemplateConfigDict
from .launch_template_cpu_options import LaunchTemplateCpuOptions, LaunchTemplateCpuOptionsDict
from .launch_template_cpu_options_amazon_elastic_compute_cloud_operations_api import (
    LaunchTemplateCpuOptionsAmazonElasticComputeCloudOperationsApi,
    LaunchTemplateCpuOptionsAmazonElasticComputeCloudOperationsApiDict,
)
from .launch_template_cpu_options_request import LaunchTemplateCpuOptionsRequest, LaunchTemplateCpuOptionsRequestDict
from .launch_template_ebs_block_device import LaunchTemplateEbsBlockDevice, LaunchTemplateEbsBlockDeviceDict
from .launch_template_ebs_block_device_amazon_elastic_compute_cloud_operations_api import (
    LaunchTemplateEbsBlockDeviceAmazonElasticComputeCloudOperationsApi,
    LaunchTemplateEbsBlockDeviceAmazonElasticComputeCloudOperationsApiDict,
)
from .launch_template_ebs_block_device_request import (
    LaunchTemplateEbsBlockDeviceRequest,
    LaunchTemplateEbsBlockDeviceRequestDict,
)
from .launch_template_elastic_inference_accelerator import (
    LaunchTemplateElasticInferenceAccelerator,
    LaunchTemplateElasticInferenceAcceleratorDict,
)
from .launch_template_elastic_inference_accelerator_response import (
    LaunchTemplateElasticInferenceAcceleratorResponse,
    LaunchTemplateElasticInferenceAcceleratorResponseDict,
)
from .launch_template_ena_srd_specification import (
    LaunchTemplateEnaSrdSpecification,
    LaunchTemplateEnaSrdSpecificationDict,
)
from .launch_template_ena_srd_udp_specification import (
    LaunchTemplateEnaSrdUdpSpecification,
    LaunchTemplateEnaSrdUdpSpecificationDict,
)
from .launch_template_enclave_options import LaunchTemplateEnclaveOptions, LaunchTemplateEnclaveOptionsDict
from .launch_template_enclave_options_request import (
    LaunchTemplateEnclaveOptionsRequest,
    LaunchTemplateEnclaveOptionsRequestDict,
)
from .launch_template_hibernation_options import LaunchTemplateHibernationOptions, LaunchTemplateHibernationOptionsDict
from .launch_template_hibernation_options_request import (
    LaunchTemplateHibernationOptionsRequest,
    LaunchTemplateHibernationOptionsRequestDict,
)
from .launch_template_iam_instance_profile_specification import (
    LaunchTemplateIamInstanceProfileSpecification,
    LaunchTemplateIamInstanceProfileSpecificationDict,
)
from .launch_template_iam_instance_profile_specification_request import (
    LaunchTemplateIamInstanceProfileSpecificationRequest,
    LaunchTemplateIamInstanceProfileSpecificationRequestDict,
)
from .launch_template_instance_maintenance_options import (
    LaunchTemplateInstanceMaintenanceOptions,
    LaunchTemplateInstanceMaintenanceOptionsDict,
)
from .launch_template_instance_maintenance_options_request import (
    LaunchTemplateInstanceMaintenanceOptionsRequest,
    LaunchTemplateInstanceMaintenanceOptionsRequestDict,
)
from .launch_template_instance_market_options import (
    LaunchTemplateInstanceMarketOptions,
    LaunchTemplateInstanceMarketOptionsDict,
)
from .launch_template_instance_market_options_amazon_elastic_compute_cloud_operations_api import (
    LaunchTemplateInstanceMarketOptionsAmazonElasticComputeCloudOperationsApi,
    LaunchTemplateInstanceMarketOptionsAmazonElasticComputeCloudOperationsApiDict,
)
from .launch_template_instance_market_options_request import (
    LaunchTemplateInstanceMarketOptionsRequest,
    LaunchTemplateInstanceMarketOptionsRequestDict,
)
from .launch_template_instance_metadata_options import (
    LaunchTemplateInstanceMetadataOptions,
    LaunchTemplateInstanceMetadataOptionsDict,
)
from .launch_template_instance_metadata_options_amazon_elastic_compute_cloud_operations_api import (
    LaunchTemplateInstanceMetadataOptionsAmazonElasticComputeCloudOperationsApi,
    LaunchTemplateInstanceMetadataOptionsAmazonElasticComputeCloudOperationsApiDict,
)
from .launch_template_instance_metadata_options_request import (
    LaunchTemplateInstanceMetadataOptionsRequest,
    LaunchTemplateInstanceMetadataOptionsRequestDict,
)
from .launch_template_instance_network_interface_specification import (
    LaunchTemplateInstanceNetworkInterfaceSpecification,
    LaunchTemplateInstanceNetworkInterfaceSpecificationDict,
)
from .launch_template_instance_network_interface_specification_request import (
    LaunchTemplateInstanceNetworkInterfaceSpecificationRequest,
    LaunchTemplateInstanceNetworkInterfaceSpecificationRequestDict,
)
from .launch_template_instance_secondary_interface_specification import (
    LaunchTemplateInstanceSecondaryInterfaceSpecification,
    LaunchTemplateInstanceSecondaryInterfaceSpecificationDict,
)
from .launch_template_instance_secondary_interface_specification_amazon_elastic_compute_cloud_operations_api import (
    LaunchTemplateInstanceSecondaryInterfaceSpecificationAmazonElasticComputeCloudOperationsApi,
    LaunchTemplateInstanceSecondaryInterfaceSpecificationAmazonElasticComputeCloudOperationsApiDict,
)
from .launch_template_instance_secondary_interface_specification_request import (
    LaunchTemplateInstanceSecondaryInterfaceSpecificationRequest,
    LaunchTemplateInstanceSecondaryInterfaceSpecificationRequestDict,
)
from .launch_template_license_configuration import (
    LaunchTemplateLicenseConfiguration,
    LaunchTemplateLicenseConfigurationDict,
)
from .launch_template_license_configuration_request import (
    LaunchTemplateLicenseConfigurationRequest,
    LaunchTemplateLicenseConfigurationRequestDict,
)
from .launch_template_network_performance_options import (
    LaunchTemplateNetworkPerformanceOptions,
    LaunchTemplateNetworkPerformanceOptionsDict,
)
from .launch_template_network_performance_options_request import (
    LaunchTemplateNetworkPerformanceOptionsRequest,
    LaunchTemplateNetworkPerformanceOptionsRequestDict,
)
from .launch_template_overrides import LaunchTemplateOverrides, LaunchTemplateOverridesDict
from .launch_template_placement import LaunchTemplatePlacement, LaunchTemplatePlacementDict
from .launch_template_placement_amazon_elastic_compute_cloud_operations_api import (
    LaunchTemplatePlacementAmazonElasticComputeCloudOperationsApi,
    LaunchTemplatePlacementAmazonElasticComputeCloudOperationsApiDict,
)
from .launch_template_placement_request import LaunchTemplatePlacementRequest, LaunchTemplatePlacementRequestDict
from .launch_template_private_dns_name_options import (
    LaunchTemplatePrivateDnsNameOptions,
    LaunchTemplatePrivateDnsNameOptionsDict,
)
from .launch_template_private_dns_name_options_request import (
    LaunchTemplatePrivateDnsNameOptionsRequest,
    LaunchTemplatePrivateDnsNameOptionsRequestDict,
)
from .launch_template_specification import LaunchTemplateSpecification, LaunchTemplateSpecificationDict
from .launch_template_spot_market_options import LaunchTemplateSpotMarketOptions, LaunchTemplateSpotMarketOptionsDict
from .launch_template_spot_market_options_request import (
    LaunchTemplateSpotMarketOptionsRequest,
    LaunchTemplateSpotMarketOptionsRequestDict,
)
from .launch_template_tag_specification import LaunchTemplateTagSpecification, LaunchTemplateTagSpecificationDict
from .launch_template_tag_specification_request import (
    LaunchTemplateTagSpecificationRequest,
    LaunchTemplateTagSpecificationRequestDict,
)
from .launch_template_version import LaunchTemplateVersion, LaunchTemplateVersionDict
from .launch_templates_monitoring import LaunchTemplatesMonitoring, LaunchTemplatesMonitoringDict
from .launch_templates_monitoring_request import LaunchTemplatesMonitoringRequest, LaunchTemplatesMonitoringRequestDict
from .license_configuration import LicenseConfiguration, LicenseConfigurationDict
from .license_configuration_request import LicenseConfigurationRequest, LicenseConfigurationRequestDict
from .list_images_in_recycle_bin_request import ListImagesInRecycleBinRequest, ListImagesInRecycleBinRequestDict
from .list_images_in_recycle_bin_result import ListImagesInRecycleBinResult, ListImagesInRecycleBinResultDict
from .list_snapshots_in_recycle_bin_request import (
    ListSnapshotsInRecycleBinRequest,
    ListSnapshotsInRecycleBinRequestDict,
)
from .list_snapshots_in_recycle_bin_result import ListSnapshotsInRecycleBinResult, ListSnapshotsInRecycleBinResultDict
from .list_volumes_in_recycle_bin_request import ListVolumesInRecycleBinRequest, ListVolumesInRecycleBinRequestDict
from .list_volumes_in_recycle_bin_result import ListVolumesInRecycleBinResult, ListVolumesInRecycleBinResultDict
from .load_balancers_config import LoadBalancersConfig, LoadBalancersConfigDict
from .load_permission import LoadPermission, LoadPermissionDict
from .load_permission_modifications import LoadPermissionModifications, LoadPermissionModificationsDict
from .load_permission_request import LoadPermissionRequest, LoadPermissionRequestDict
from .local_gateway import LocalGateway, LocalGatewayDict
from .local_gateway_route import LocalGatewayRoute, LocalGatewayRouteDict
from .local_gateway_route_table import LocalGatewayRouteTable, LocalGatewayRouteTableDict
from .local_gateway_route_table_virtual_interface_group_association import (
    LocalGatewayRouteTableVirtualInterfaceGroupAssociation,
    LocalGatewayRouteTableVirtualInterfaceGroupAssociationDict,
)
from .local_gateway_route_table_vpc_association import (
    LocalGatewayRouteTableVpcAssociation,
    LocalGatewayRouteTableVpcAssociationDict,
)
from .local_gateway_virtual_interface import LocalGatewayVirtualInterface, LocalGatewayVirtualInterfaceDict
from .local_gateway_virtual_interface_group import (
    LocalGatewayVirtualInterfaceGroup,
    LocalGatewayVirtualInterfaceGroupDict,
)
from .lock_snapshot_request import LockSnapshotRequest, LockSnapshotRequestDict
from .lock_snapshot_result import LockSnapshotResult, LockSnapshotResultDict
from .locked_snapshots_info import LockedSnapshotsInfo, LockedSnapshotsInfoDict
from .mac_host import MacHost, MacHostDict
from .mac_modification_task import MacModificationTask, MacModificationTaskDict
from .mac_system_integrity_protection_configuration import (
    MacSystemIntegrityProtectionConfiguration,
    MacSystemIntegrityProtectionConfigurationDict,
)
from .mac_system_integrity_protection_configuration_request import (
    MacSystemIntegrityProtectionConfigurationRequest,
    MacSystemIntegrityProtectionConfigurationRequestDict,
)
from .maintenance_details import MaintenanceDetails, MaintenanceDetailsDict
from .managed_prefix_list import ManagedPrefixList, ManagedPrefixListDict
from .managed_prefix_list_amazon_elastic_compute_cloud_operations_api import (
    ManagedPrefixListAmazonElasticComputeCloudOperationsApi,
    ManagedPrefixListAmazonElasticComputeCloudOperationsApiDict,
)
from .managed_resource_visibility_settings import (
    ManagedResourceVisibilitySettings,
    ManagedResourceVisibilitySettingsDict,
)
from .media_accelerator_info import MediaAcceleratorInfo, MediaAcceleratorInfoDict
from .media_device_info import MediaDeviceInfo, MediaDeviceInfoDict
from .media_device_memory_info import MediaDeviceMemoryInfo, MediaDeviceMemoryInfoDict
from .memory_gi_b_per_v_cpu import MemoryGiBPerVCpu, MemoryGiBPerVCpuDict
from .memory_gi_b_per_v_cpu_request import MemoryGiBPerVCpuRequest, MemoryGiBPerVCpuRequestDict
from .memory_info import MemoryInfo, MemoryInfoDict
from .memory_mi_b import MemoryMiB, MemoryMiBDict
from .memory_mi_b_request import MemoryMiBRequest, MemoryMiBRequestDict
from .metric_data_result import MetricDataResult, MetricDataResultDict
from .metric_point import MetricPoint, MetricPointDict
from .metric_value import MetricValue, MetricValueDict
from .modification_quote_current_configuration import (
    ModificationQuoteCurrentConfiguration,
    ModificationQuoteCurrentConfigurationDict,
)
from .modification_reservation_update import ModificationReservationUpdate, ModificationReservationUpdateDict
from .modification_terms import ModificationTerms, ModificationTermsDict
from .modify_account_vpc_encryption_control_request import (
    ModifyAccountVpcEncryptionControlRequest,
    ModifyAccountVpcEncryptionControlRequestDict,
)
from .modify_account_vpc_encryption_control_result import (
    ModifyAccountVpcEncryptionControlResult,
    ModifyAccountVpcEncryptionControlResultDict,
)
from .modify_address_attribute_request import ModifyAddressAttributeRequest, ModifyAddressAttributeRequestDict
from .modify_address_attribute_result import ModifyAddressAttributeResult, ModifyAddressAttributeResultDict
from .modify_application_status_check_request import (
    ModifyApplicationStatusCheckRequest,
    ModifyApplicationStatusCheckRequestDict,
)
from .modify_application_status_check_result import (
    ModifyApplicationStatusCheckResult,
    ModifyApplicationStatusCheckResultDict,
)
from .modify_availability_zone_group_request import (
    ModifyAvailabilityZoneGroupRequest,
    ModifyAvailabilityZoneGroupRequestDict,
)
from .modify_availability_zone_group_result import (
    ModifyAvailabilityZoneGroupResult,
    ModifyAvailabilityZoneGroupResultDict,
)
from .modify_capacity_reservation_fleet_request import (
    ModifyCapacityReservationFleetRequest,
    ModifyCapacityReservationFleetRequestDict,
)
from .modify_capacity_reservation_fleet_result import (
    ModifyCapacityReservationFleetResult,
    ModifyCapacityReservationFleetResultDict,
)
from .modify_capacity_reservation_request import ModifyCapacityReservationRequest, ModifyCapacityReservationRequestDict
from .modify_capacity_reservation_result import ModifyCapacityReservationResult, ModifyCapacityReservationResultDict
from .modify_client_vpn_endpoint_authorization_policy_request import (
    ModifyClientVpnEndpointAuthorizationPolicyRequest,
    ModifyClientVpnEndpointAuthorizationPolicyRequestDict,
)
from .modify_client_vpn_endpoint_authorization_policy_result import (
    ModifyClientVpnEndpointAuthorizationPolicyResult,
    ModifyClientVpnEndpointAuthorizationPolicyResultDict,
)
from .modify_client_vpn_endpoint_request import ModifyClientVpnEndpointRequest, ModifyClientVpnEndpointRequestDict
from .modify_client_vpn_endpoint_result import ModifyClientVpnEndpointResult, ModifyClientVpnEndpointResultDict
from .modify_default_credit_specification_request import (
    ModifyDefaultCreditSpecificationRequest,
    ModifyDefaultCreditSpecificationRequestDict,
)
from .modify_default_credit_specification_result import (
    ModifyDefaultCreditSpecificationResult,
    ModifyDefaultCreditSpecificationResultDict,
)
from .modify_ebs_default_kms_key_id_request import ModifyEbsDefaultKmsKeyIdRequest, ModifyEbsDefaultKmsKeyIdRequestDict
from .modify_ebs_default_kms_key_id_result import ModifyEbsDefaultKmsKeyIdResult, ModifyEbsDefaultKmsKeyIdResultDict
from .modify_fleet_request import ModifyFleetRequest, ModifyFleetRequestDict
from .modify_fleet_result import ModifyFleetResult, ModifyFleetResultDict
from .modify_fpga_image_attribute_request import ModifyFpgaImageAttributeRequest, ModifyFpgaImageAttributeRequestDict
from .modify_fpga_image_attribute_result import ModifyFpgaImageAttributeResult, ModifyFpgaImageAttributeResultDict
from .modify_hosts_request import ModifyHostsRequest, ModifyHostsRequestDict
from .modify_hosts_result import ModifyHostsResult, ModifyHostsResultDict
from .modify_id_format_request import ModifyIdFormatRequest, ModifyIdFormatRequestDict
from .modify_identity_id_format_request import ModifyIdentityIdFormatRequest, ModifyIdentityIdFormatRequestDict
from .modify_image_attribute_request import ModifyImageAttributeRequest, ModifyImageAttributeRequestDict
from .modify_instance_attribute_request import ModifyInstanceAttributeRequest, ModifyInstanceAttributeRequestDict
from .modify_instance_capacity_reservation_attributes_request import (
    ModifyInstanceCapacityReservationAttributesRequest,
    ModifyInstanceCapacityReservationAttributesRequestDict,
)
from .modify_instance_capacity_reservation_attributes_result import (
    ModifyInstanceCapacityReservationAttributesResult,
    ModifyInstanceCapacityReservationAttributesResultDict,
)
from .modify_instance_connect_endpoint_request import (
    ModifyInstanceConnectEndpointRequest,
    ModifyInstanceConnectEndpointRequestDict,
)
from .modify_instance_connect_endpoint_result import (
    ModifyInstanceConnectEndpointResult,
    ModifyInstanceConnectEndpointResultDict,
)
from .modify_instance_cpu_options_request import ModifyInstanceCpuOptionsRequest, ModifyInstanceCpuOptionsRequestDict
from .modify_instance_cpu_options_result import ModifyInstanceCpuOptionsResult, ModifyInstanceCpuOptionsResultDict
from .modify_instance_credit_specification_request import (
    ModifyInstanceCreditSpecificationRequest,
    ModifyInstanceCreditSpecificationRequestDict,
)
from .modify_instance_credit_specification_result import (
    ModifyInstanceCreditSpecificationResult,
    ModifyInstanceCreditSpecificationResultDict,
)
from .modify_instance_event_start_time_request import (
    ModifyInstanceEventStartTimeRequest,
    ModifyInstanceEventStartTimeRequestDict,
)
from .modify_instance_event_start_time_result import (
    ModifyInstanceEventStartTimeResult,
    ModifyInstanceEventStartTimeResultDict,
)
from .modify_instance_event_window_request import ModifyInstanceEventWindowRequest, ModifyInstanceEventWindowRequestDict
from .modify_instance_event_window_result import ModifyInstanceEventWindowResult, ModifyInstanceEventWindowResultDict
from .modify_instance_maintenance_options_request import (
    ModifyInstanceMaintenanceOptionsRequest,
    ModifyInstanceMaintenanceOptionsRequestDict,
)
from .modify_instance_maintenance_options_result import (
    ModifyInstanceMaintenanceOptionsResult,
    ModifyInstanceMaintenanceOptionsResultDict,
)
from .modify_instance_metadata_defaults_request import (
    ModifyInstanceMetadataDefaultsRequest,
    ModifyInstanceMetadataDefaultsRequestDict,
)
from .modify_instance_metadata_defaults_result import (
    ModifyInstanceMetadataDefaultsResult,
    ModifyInstanceMetadataDefaultsResultDict,
)
from .modify_instance_metadata_options_request import (
    ModifyInstanceMetadataOptionsRequest,
    ModifyInstanceMetadataOptionsRequestDict,
)
from .modify_instance_metadata_options_result import (
    ModifyInstanceMetadataOptionsResult,
    ModifyInstanceMetadataOptionsResultDict,
)
from .modify_instance_network_performance_request import (
    ModifyInstanceNetworkPerformanceRequest,
    ModifyInstanceNetworkPerformanceRequestDict,
)
from .modify_instance_network_performance_result import (
    ModifyInstanceNetworkPerformanceResult,
    ModifyInstanceNetworkPerformanceResultDict,
)
from .modify_instance_placement_request import ModifyInstancePlacementRequest, ModifyInstancePlacementRequestDict
from .modify_instance_placement_result import ModifyInstancePlacementResult, ModifyInstancePlacementResultDict
from .modify_ipam_policy_allocation_rules_request import (
    ModifyIpamPolicyAllocationRulesRequest,
    ModifyIpamPolicyAllocationRulesRequestDict,
)
from .modify_ipam_policy_allocation_rules_result import (
    ModifyIpamPolicyAllocationRulesResult,
    ModifyIpamPolicyAllocationRulesResultDict,
)
from .modify_ipam_pool_allocation_request import ModifyIpamPoolAllocationRequest, ModifyIpamPoolAllocationRequestDict
from .modify_ipam_pool_allocation_result import ModifyIpamPoolAllocationResult, ModifyIpamPoolAllocationResultDict
from .modify_ipam_pool_request import ModifyIpamPoolRequest, ModifyIpamPoolRequestDict
from .modify_ipam_pool_result import ModifyIpamPoolResult, ModifyIpamPoolResultDict
from .modify_ipam_prefix_list_resolver_request import (
    ModifyIpamPrefixListResolverRequest,
    ModifyIpamPrefixListResolverRequestDict,
)
from .modify_ipam_prefix_list_resolver_result import (
    ModifyIpamPrefixListResolverResult,
    ModifyIpamPrefixListResolverResultDict,
)
from .modify_ipam_prefix_list_resolver_target_request import (
    ModifyIpamPrefixListResolverTargetRequest,
    ModifyIpamPrefixListResolverTargetRequestDict,
)
from .modify_ipam_prefix_list_resolver_target_result import (
    ModifyIpamPrefixListResolverTargetResult,
    ModifyIpamPrefixListResolverTargetResultDict,
)
from .modify_ipam_request import ModifyIpamRequest, ModifyIpamRequestDict
from .modify_ipam_resource_cidr_request import ModifyIpamResourceCidrRequest, ModifyIpamResourceCidrRequestDict
from .modify_ipam_resource_cidr_result import ModifyIpamResourceCidrResult, ModifyIpamResourceCidrResultDict
from .modify_ipam_resource_discovery_request import (
    ModifyIpamResourceDiscoveryRequest,
    ModifyIpamResourceDiscoveryRequestDict,
)
from .modify_ipam_resource_discovery_result import (
    ModifyIpamResourceDiscoveryResult,
    ModifyIpamResourceDiscoveryResultDict,
)
from .modify_ipam_result import ModifyIpamResult, ModifyIpamResultDict
from .modify_ipam_routing_policy_registration_request import (
    ModifyIpamRoutingPolicyRegistrationRequest,
    ModifyIpamRoutingPolicyRegistrationRequestDict,
)
from .modify_ipam_routing_policy_registration_result import (
    ModifyIpamRoutingPolicyRegistrationResult,
    ModifyIpamRoutingPolicyRegistrationResultDict,
)
from .modify_ipam_scope_request import ModifyIpamScopeRequest, ModifyIpamScopeRequestDict
from .modify_ipam_scope_result import ModifyIpamScopeResult, ModifyIpamScopeResultDict
from .modify_launch_template_request import ModifyLaunchTemplateRequest, ModifyLaunchTemplateRequestDict
from .modify_launch_template_result import ModifyLaunchTemplateResult, ModifyLaunchTemplateResultDict
from .modify_local_gateway_route_request import ModifyLocalGatewayRouteRequest, ModifyLocalGatewayRouteRequestDict
from .modify_local_gateway_route_result import ModifyLocalGatewayRouteResult, ModifyLocalGatewayRouteResultDict
from .modify_managed_prefix_list_request import ModifyManagedPrefixListRequest, ModifyManagedPrefixListRequestDict
from .modify_managed_prefix_list_result import ModifyManagedPrefixListResult, ModifyManagedPrefixListResultDict
from .modify_managed_resource_visibility_request import (
    ModifyManagedResourceVisibilityRequest,
    ModifyManagedResourceVisibilityRequestDict,
)
from .modify_managed_resource_visibility_result import (
    ModifyManagedResourceVisibilityResult,
    ModifyManagedResourceVisibilityResultDict,
)
from .modify_network_interface_attribute_request import (
    ModifyNetworkInterfaceAttributeRequest,
    ModifyNetworkInterfaceAttributeRequestDict,
)
from .modify_private_dns_name_options_request import (
    ModifyPrivateDnsNameOptionsRequest,
    ModifyPrivateDnsNameOptionsRequestDict,
)
from .modify_private_dns_name_options_result import (
    ModifyPrivateDnsNameOptionsResult,
    ModifyPrivateDnsNameOptionsResultDict,
)
from .modify_public_ip_dns_name_options_request import (
    ModifyPublicIpDnsNameOptionsRequest,
    ModifyPublicIpDnsNameOptionsRequestDict,
)
from .modify_public_ip_dns_name_options_result import (
    ModifyPublicIpDnsNameOptionsResult,
    ModifyPublicIpDnsNameOptionsResultDict,
)
from .modify_reserved_instances_request import ModifyReservedInstancesRequest, ModifyReservedInstancesRequestDict
from .modify_reserved_instances_result import ModifyReservedInstancesResult, ModifyReservedInstancesResultDict
from .modify_route_server_request import ModifyRouteServerRequest, ModifyRouteServerRequestDict
from .modify_route_server_result import ModifyRouteServerResult, ModifyRouteServerResultDict
from .modify_security_group_rules_request import ModifySecurityGroupRulesRequest, ModifySecurityGroupRulesRequestDict
from .modify_security_group_rules_result import ModifySecurityGroupRulesResult, ModifySecurityGroupRulesResultDict
from .modify_snapshot_attribute_request import ModifySnapshotAttributeRequest, ModifySnapshotAttributeRequestDict
from .modify_snapshot_tier_request import ModifySnapshotTierRequest, ModifySnapshotTierRequestDict
from .modify_snapshot_tier_result import ModifySnapshotTierResult, ModifySnapshotTierResultDict
from .modify_spot_fleet_request_request import ModifySpotFleetRequestRequest, ModifySpotFleetRequestRequestDict
from .modify_spot_fleet_request_response import ModifySpotFleetRequestResponse, ModifySpotFleetRequestResponseDict
from .modify_subnet_attribute_request import ModifySubnetAttributeRequest, ModifySubnetAttributeRequestDict
from .modify_traffic_mirror_filter_network_services_request import (
    ModifyTrafficMirrorFilterNetworkServicesRequest,
    ModifyTrafficMirrorFilterNetworkServicesRequestDict,
)
from .modify_traffic_mirror_filter_network_services_result import (
    ModifyTrafficMirrorFilterNetworkServicesResult,
    ModifyTrafficMirrorFilterNetworkServicesResultDict,
)
from .modify_traffic_mirror_filter_rule_request import (
    ModifyTrafficMirrorFilterRuleRequest,
    ModifyTrafficMirrorFilterRuleRequestDict,
)
from .modify_traffic_mirror_filter_rule_result import (
    ModifyTrafficMirrorFilterRuleResult,
    ModifyTrafficMirrorFilterRuleResultDict,
)
from .modify_traffic_mirror_session_request import (
    ModifyTrafficMirrorSessionRequest,
    ModifyTrafficMirrorSessionRequestDict,
)
from .modify_traffic_mirror_session_result import ModifyTrafficMirrorSessionResult, ModifyTrafficMirrorSessionResultDict
from .modify_transit_gateway_attachment_nat_configuration_request import (
    ModifyTransitGatewayAttachmentNatConfigurationRequest,
    ModifyTransitGatewayAttachmentNatConfigurationRequestDict,
)
from .modify_transit_gateway_attachment_nat_configuration_result import (
    ModifyTransitGatewayAttachmentNatConfigurationResult,
    ModifyTransitGatewayAttachmentNatConfigurationResultDict,
)
from .modify_transit_gateway_metering_policy_request import (
    ModifyTransitGatewayMeteringPolicyRequest,
    ModifyTransitGatewayMeteringPolicyRequestDict,
)
from .modify_transit_gateway_metering_policy_result import (
    ModifyTransitGatewayMeteringPolicyResult,
    ModifyTransitGatewayMeteringPolicyResultDict,
)
from .modify_transit_gateway_options import ModifyTransitGatewayOptions, ModifyTransitGatewayOptionsDict
from .modify_transit_gateway_policy_table_entry_request import (
    ModifyTransitGatewayPolicyTableEntryRequest,
    ModifyTransitGatewayPolicyTableEntryRequestDict,
)
from .modify_transit_gateway_policy_table_entry_result import (
    ModifyTransitGatewayPolicyTableEntryResult,
    ModifyTransitGatewayPolicyTableEntryResultDict,
)
from .modify_transit_gateway_prefix_list_reference_request import (
    ModifyTransitGatewayPrefixListReferenceRequest,
    ModifyTransitGatewayPrefixListReferenceRequestDict,
)
from .modify_transit_gateway_prefix_list_reference_result import (
    ModifyTransitGatewayPrefixListReferenceResult,
    ModifyTransitGatewayPrefixListReferenceResultDict,
)
from .modify_transit_gateway_request import ModifyTransitGatewayRequest, ModifyTransitGatewayRequestDict
from .modify_transit_gateway_result import ModifyTransitGatewayResult, ModifyTransitGatewayResultDict
from .modify_transit_gateway_vpc_attachment_request import (
    ModifyTransitGatewayVpcAttachmentRequest,
    ModifyTransitGatewayVpcAttachmentRequestDict,
)
from .modify_transit_gateway_vpc_attachment_request_options import (
    ModifyTransitGatewayVpcAttachmentRequestOptions,
    ModifyTransitGatewayVpcAttachmentRequestOptionsDict,
)
from .modify_transit_gateway_vpc_attachment_result import (
    ModifyTransitGatewayVpcAttachmentResult,
    ModifyTransitGatewayVpcAttachmentResultDict,
)
from .modify_verified_access_endpoint_cidr_options import (
    ModifyVerifiedAccessEndpointCidrOptions,
    ModifyVerifiedAccessEndpointCidrOptionsDict,
)
from .modify_verified_access_endpoint_eni_options import (
    ModifyVerifiedAccessEndpointEniOptions,
    ModifyVerifiedAccessEndpointEniOptionsDict,
)
from .modify_verified_access_endpoint_load_balancer_options import (
    ModifyVerifiedAccessEndpointLoadBalancerOptions,
    ModifyVerifiedAccessEndpointLoadBalancerOptionsDict,
)
from .modify_verified_access_endpoint_policy_request import (
    ModifyVerifiedAccessEndpointPolicyRequest,
    ModifyVerifiedAccessEndpointPolicyRequestDict,
)
from .modify_verified_access_endpoint_policy_result import (
    ModifyVerifiedAccessEndpointPolicyResult,
    ModifyVerifiedAccessEndpointPolicyResultDict,
)
from .modify_verified_access_endpoint_port_range import (
    ModifyVerifiedAccessEndpointPortRange,
    ModifyVerifiedAccessEndpointPortRangeDict,
)
from .modify_verified_access_endpoint_rds_options import (
    ModifyVerifiedAccessEndpointRdsOptions,
    ModifyVerifiedAccessEndpointRdsOptionsDict,
)
from .modify_verified_access_endpoint_request import (
    ModifyVerifiedAccessEndpointRequest,
    ModifyVerifiedAccessEndpointRequestDict,
)
from .modify_verified_access_endpoint_result import (
    ModifyVerifiedAccessEndpointResult,
    ModifyVerifiedAccessEndpointResultDict,
)
from .modify_verified_access_group_policy_request import (
    ModifyVerifiedAccessGroupPolicyRequest,
    ModifyVerifiedAccessGroupPolicyRequestDict,
)
from .modify_verified_access_group_policy_result import (
    ModifyVerifiedAccessGroupPolicyResult,
    ModifyVerifiedAccessGroupPolicyResultDict,
)
from .modify_verified_access_group_request import ModifyVerifiedAccessGroupRequest, ModifyVerifiedAccessGroupRequestDict
from .modify_verified_access_group_result import ModifyVerifiedAccessGroupResult, ModifyVerifiedAccessGroupResultDict
from .modify_verified_access_instance_logging_configuration_request import (
    ModifyVerifiedAccessInstanceLoggingConfigurationRequest,
    ModifyVerifiedAccessInstanceLoggingConfigurationRequestDict,
)
from .modify_verified_access_instance_logging_configuration_result import (
    ModifyVerifiedAccessInstanceLoggingConfigurationResult,
    ModifyVerifiedAccessInstanceLoggingConfigurationResultDict,
)
from .modify_verified_access_instance_request import (
    ModifyVerifiedAccessInstanceRequest,
    ModifyVerifiedAccessInstanceRequestDict,
)
from .modify_verified_access_instance_result import (
    ModifyVerifiedAccessInstanceResult,
    ModifyVerifiedAccessInstanceResultDict,
)
from .modify_verified_access_native_application_oidc_options import (
    ModifyVerifiedAccessNativeApplicationOidcOptions,
    ModifyVerifiedAccessNativeApplicationOidcOptionsDict,
)
from .modify_verified_access_trust_provider_device_options import (
    ModifyVerifiedAccessTrustProviderDeviceOptions,
    ModifyVerifiedAccessTrustProviderDeviceOptionsDict,
)
from .modify_verified_access_trust_provider_oidc_options import (
    ModifyVerifiedAccessTrustProviderOidcOptions,
    ModifyVerifiedAccessTrustProviderOidcOptionsDict,
)
from .modify_verified_access_trust_provider_request import (
    ModifyVerifiedAccessTrustProviderRequest,
    ModifyVerifiedAccessTrustProviderRequestDict,
)
from .modify_verified_access_trust_provider_result import (
    ModifyVerifiedAccessTrustProviderResult,
    ModifyVerifiedAccessTrustProviderResultDict,
)
from .modify_volume_attribute_request import ModifyVolumeAttributeRequest, ModifyVolumeAttributeRequestDict
from .modify_volume_request import ModifyVolumeRequest, ModifyVolumeRequestDict
from .modify_volume_result import ModifyVolumeResult, ModifyVolumeResultDict
from .modify_vpc_attribute_request import ModifyVpcAttributeRequest, ModifyVpcAttributeRequestDict
from .modify_vpc_block_public_access_exclusion_request import (
    ModifyVpcBlockPublicAccessExclusionRequest,
    ModifyVpcBlockPublicAccessExclusionRequestDict,
)
from .modify_vpc_block_public_access_exclusion_result import (
    ModifyVpcBlockPublicAccessExclusionResult,
    ModifyVpcBlockPublicAccessExclusionResultDict,
)
from .modify_vpc_block_public_access_options_request import (
    ModifyVpcBlockPublicAccessOptionsRequest,
    ModifyVpcBlockPublicAccessOptionsRequestDict,
)
from .modify_vpc_block_public_access_options_result import (
    ModifyVpcBlockPublicAccessOptionsResult,
    ModifyVpcBlockPublicAccessOptionsResultDict,
)
from .modify_vpc_encryption_control_request import (
    ModifyVpcEncryptionControlRequest,
    ModifyVpcEncryptionControlRequestDict,
)
from .modify_vpc_encryption_control_result import ModifyVpcEncryptionControlResult, ModifyVpcEncryptionControlResultDict
from .modify_vpc_endpoint_connection_notification_request import (
    ModifyVpcEndpointConnectionNotificationRequest,
    ModifyVpcEndpointConnectionNotificationRequestDict,
)
from .modify_vpc_endpoint_connection_notification_result import (
    ModifyVpcEndpointConnectionNotificationResult,
    ModifyVpcEndpointConnectionNotificationResultDict,
)
from .modify_vpc_endpoint_payer_responsibility_request import (
    ModifyVpcEndpointPayerResponsibilityRequest,
    ModifyVpcEndpointPayerResponsibilityRequestDict,
)
from .modify_vpc_endpoint_payer_responsibility_result import (
    ModifyVpcEndpointPayerResponsibilityResult,
    ModifyVpcEndpointPayerResponsibilityResultDict,
)
from .modify_vpc_endpoint_request import ModifyVpcEndpointRequest, ModifyVpcEndpointRequestDict
from .modify_vpc_endpoint_result import ModifyVpcEndpointResult, ModifyVpcEndpointResultDict
from .modify_vpc_endpoint_service_configuration_request import (
    ModifyVpcEndpointServiceConfigurationRequest,
    ModifyVpcEndpointServiceConfigurationRequestDict,
)
from .modify_vpc_endpoint_service_configuration_result import (
    ModifyVpcEndpointServiceConfigurationResult,
    ModifyVpcEndpointServiceConfigurationResultDict,
)
from .modify_vpc_endpoint_service_payer_responsibility_request import (
    ModifyVpcEndpointServicePayerResponsibilityRequest,
    ModifyVpcEndpointServicePayerResponsibilityRequestDict,
)
from .modify_vpc_endpoint_service_payer_responsibility_result import (
    ModifyVpcEndpointServicePayerResponsibilityResult,
    ModifyVpcEndpointServicePayerResponsibilityResultDict,
)
from .modify_vpc_endpoint_service_permissions_request import (
    ModifyVpcEndpointServicePermissionsRequest,
    ModifyVpcEndpointServicePermissionsRequestDict,
)
from .modify_vpc_endpoint_service_permissions_result import (
    ModifyVpcEndpointServicePermissionsResult,
    ModifyVpcEndpointServicePermissionsResultDict,
)
from .modify_vpc_peering_connection_options_request import (
    ModifyVpcPeeringConnectionOptionsRequest,
    ModifyVpcPeeringConnectionOptionsRequestDict,
)
from .modify_vpc_peering_connection_options_result import (
    ModifyVpcPeeringConnectionOptionsResult,
    ModifyVpcPeeringConnectionOptionsResultDict,
)
from .modify_vpc_tenancy_request import ModifyVpcTenancyRequest, ModifyVpcTenancyRequestDict
from .modify_vpc_tenancy_result import ModifyVpcTenancyResult, ModifyVpcTenancyResultDict
from .modify_vpn_connection_options_request import (
    ModifyVpnConnectionOptionsRequest,
    ModifyVpnConnectionOptionsRequestDict,
)
from .modify_vpn_connection_options_result import ModifyVpnConnectionOptionsResult, ModifyVpnConnectionOptionsResultDict
from .modify_vpn_connection_request import ModifyVpnConnectionRequest, ModifyVpnConnectionRequestDict
from .modify_vpn_connection_result import ModifyVpnConnectionResult, ModifyVpnConnectionResultDict
from .modify_vpn_tunnel_certificate_request import (
    ModifyVpnTunnelCertificateRequest,
    ModifyVpnTunnelCertificateRequestDict,
)
from .modify_vpn_tunnel_certificate_result import ModifyVpnTunnelCertificateResult, ModifyVpnTunnelCertificateResultDict
from .modify_vpn_tunnel_options_request import ModifyVpnTunnelOptionsRequest, ModifyVpnTunnelOptionsRequestDict
from .modify_vpn_tunnel_options_result import ModifyVpnTunnelOptionsResult, ModifyVpnTunnelOptionsResultDict
from .modify_vpn_tunnel_options_specification import (
    ModifyVpnTunnelOptionsSpecification,
    ModifyVpnTunnelOptionsSpecificationDict,
)
from .monitor_instances_request import MonitorInstancesRequest, MonitorInstancesRequestDict
from .monitor_instances_result import MonitorInstancesResult, MonitorInstancesResultDict
from .monitoring import Monitoring, MonitoringDict
from .move_address_to_vpc_request import MoveAddressToVpcRequest, MoveAddressToVpcRequestDict
from .move_address_to_vpc_result import MoveAddressToVpcResult, MoveAddressToVpcResultDict
from .move_byoip_cidr_to_ipam_request import MoveByoipCidrToIpamRequest, MoveByoipCidrToIpamRequestDict
from .move_byoip_cidr_to_ipam_result import MoveByoipCidrToIpamResult, MoveByoipCidrToIpamResultDict
from .move_capacity_reservation_instances_request import (
    MoveCapacityReservationInstancesRequest,
    MoveCapacityReservationInstancesRequestDict,
)
from .move_capacity_reservation_instances_result import (
    MoveCapacityReservationInstancesResult,
    MoveCapacityReservationInstancesResultDict,
)
from .moving_address_status import MovingAddressStatus, MovingAddressStatusDict
from .nat_gateway import NatGateway, NatGatewayDict
from .nat_gateway_address import NatGatewayAddress, NatGatewayAddressDict
from .nat_gateway_address_amazon_elastic_compute_cloud_operations_api import (
    NatGatewayAddressAmazonElasticComputeCloudOperationsApi,
    NatGatewayAddressAmazonElasticComputeCloudOperationsApiDict,
)
from .nat_gateway_attached_appliance import NatGatewayAttachedAppliance, NatGatewayAttachedApplianceDict
from .native_application_oidc_options import NativeApplicationOidcOptions, NativeApplicationOidcOptionsDict
from .network_acl import NetworkAcl, NetworkAclDict
from .network_acl_association import NetworkAclAssociation, NetworkAclAssociationDict
from .network_acl_entry import NetworkAclEntry, NetworkAclEntryDict
from .network_bandwidth_gbps import NetworkBandwidthGbps, NetworkBandwidthGbpsDict
from .network_bandwidth_gbps_request import NetworkBandwidthGbpsRequest, NetworkBandwidthGbpsRequestDict
from .network_card_info import NetworkCardInfo, NetworkCardInfoDict
from .network_info import NetworkInfo, NetworkInfoDict
from .network_insights_access_scope import NetworkInsightsAccessScope, NetworkInsightsAccessScopeDict
from .network_insights_access_scope_analysis import (
    NetworkInsightsAccessScopeAnalysis,
    NetworkInsightsAccessScopeAnalysisDict,
)
from .network_insights_access_scope_content import (
    NetworkInsightsAccessScopeContent,
    NetworkInsightsAccessScopeContentDict,
)
from .network_insights_analysis import NetworkInsightsAnalysis, NetworkInsightsAnalysisDict
from .network_insights_path import NetworkInsightsPath, NetworkInsightsPathDict
from .network_interface import NetworkInterface, NetworkInterfaceDict
from .network_interface_association import NetworkInterfaceAssociation, NetworkInterfaceAssociationDict
from .network_interface_attachment import NetworkInterfaceAttachment, NetworkInterfaceAttachmentDict
from .network_interface_attachment_changes import (
    NetworkInterfaceAttachmentChanges,
    NetworkInterfaceAttachmentChangesDict,
)
from .network_interface_count import NetworkInterfaceCount, NetworkInterfaceCountDict
from .network_interface_count_request import NetworkInterfaceCountRequest, NetworkInterfaceCountRequestDict
from .network_interface_ipv6_address import NetworkInterfaceIpv6Address, NetworkInterfaceIpv6AddressDict
from .network_interface_permission import NetworkInterfacePermission, NetworkInterfacePermissionDict
from .network_interface_permission_state import NetworkInterfacePermissionState, NetworkInterfacePermissionStateDict
from .network_interface_private_ip_address import NetworkInterfacePrivateIpAddress, NetworkInterfacePrivateIpAddressDict
from .neuron_device_core_info import NeuronDeviceCoreInfo, NeuronDeviceCoreInfoDict
from .neuron_device_info import NeuronDeviceInfo, NeuronDeviceInfoDict
from .neuron_device_memory_info import NeuronDeviceMemoryInfo, NeuronDeviceMemoryInfoDict
from .neuron_info import NeuronInfo, NeuronInfoDict
from .new_dhcp_configuration import NewDhcpConfiguration, NewDhcpConfigurationDict
from .nitro_tpm_info import NitroTpmInfo, NitroTpmInfoDict
from .oidc_options import OidcOptions, OidcOptionsDict
from .on_demand_options import OnDemandOptions, OnDemandOptionsDict
from .on_demand_options_request import OnDemandOptionsRequest, OnDemandOptionsRequestDict
from .operator_request import OperatorRequest, OperatorRequestDict
from .operator_response import OperatorResponse, OperatorResponseDict
from .outpost_lag import OutpostLag, OutpostLagDict
from .packet_header_statement import PacketHeaderStatement, PacketHeaderStatementDict
from .packet_header_statement_request import PacketHeaderStatementRequest, PacketHeaderStatementRequestDict
from .path_component import PathComponent, PathComponentDict
from .path_filter import PathFilter, PathFilterDict
from .path_request_filter import PathRequestFilter, PathRequestFilterDict
from .path_statement import PathStatement, PathStatementDict
from .path_statement_request import PathStatementRequest, PathStatementRequestDict
from .payer_responsibility_entry import PayerResponsibilityEntry, PayerResponsibilityEntryDict
from .pci_id import PciId, PciIdDict
from .peering_attachment_status import PeeringAttachmentStatus, PeeringAttachmentStatusDict
from .peering_connection_options import PeeringConnectionOptions, PeeringConnectionOptionsDict
from .peering_connection_options_request import PeeringConnectionOptionsRequest, PeeringConnectionOptionsRequestDict
from .peering_tgw_info import PeeringTgwInfo, PeeringTgwInfoDict
from .performance_factor_reference import PerformanceFactorReference, PerformanceFactorReferenceDict
from .performance_factor_reference_request import (
    PerformanceFactorReferenceRequest,
    PerformanceFactorReferenceRequestDict,
)
from .performance_status_summary import PerformanceStatusSummary, PerformanceStatusSummaryDict
from .performance_status_summary_amazon_elastic_compute_cloud_operations_api import (
    PerformanceStatusSummaryAmazonElasticComputeCloudOperationsApi,
    PerformanceStatusSummaryAmazonElasticComputeCloudOperationsApiDict,
)
from .phase1_dh_group_numbers_list_value import Phase1DhGroupNumbersListValue, Phase1DhGroupNumbersListValueDict
from .phase1_dh_group_numbers_request_list_value import (
    Phase1DhGroupNumbersRequestListValue,
    Phase1DhGroupNumbersRequestListValueDict,
)
from .phase1_encryption_algorithms_list_value import (
    Phase1EncryptionAlgorithmsListValue,
    Phase1EncryptionAlgorithmsListValueDict,
)
from .phase1_encryption_algorithms_request_list_value import (
    Phase1EncryptionAlgorithmsRequestListValue,
    Phase1EncryptionAlgorithmsRequestListValueDict,
)
from .phase1_integrity_algorithms_list_value import (
    Phase1IntegrityAlgorithmsListValue,
    Phase1IntegrityAlgorithmsListValueDict,
)
from .phase1_integrity_algorithms_request_list_value import (
    Phase1IntegrityAlgorithmsRequestListValue,
    Phase1IntegrityAlgorithmsRequestListValueDict,
)
from .phase2_dh_group_numbers_list_value import Phase2DhGroupNumbersListValue, Phase2DhGroupNumbersListValueDict
from .phase2_dh_group_numbers_request_list_value import (
    Phase2DhGroupNumbersRequestListValue,
    Phase2DhGroupNumbersRequestListValueDict,
)
from .phase2_encryption_algorithms_list_value import (
    Phase2EncryptionAlgorithmsListValue,
    Phase2EncryptionAlgorithmsListValueDict,
)
from .phase2_encryption_algorithms_request_list_value import (
    Phase2EncryptionAlgorithmsRequestListValue,
    Phase2EncryptionAlgorithmsRequestListValueDict,
)
from .phase2_integrity_algorithms_list_value import (
    Phase2IntegrityAlgorithmsListValue,
    Phase2IntegrityAlgorithmsListValueDict,
)
from .phase2_integrity_algorithms_request_list_value import (
    Phase2IntegrityAlgorithmsRequestListValue,
    Phase2IntegrityAlgorithmsRequestListValueDict,
)
from .placement import Placement, PlacementDict
from .placement_group import PlacementGroup, PlacementGroupDict
from .placement_group_info import PlacementGroupInfo, PlacementGroupInfoDict
from .placement_response import PlacementResponse, PlacementResponseDict
from .pool_cidr_block import PoolCidrBlock, PoolCidrBlockDict
from .port_range import PortRange, PortRangeDict
from .prefix_list import PrefixList, PrefixListDict
from .prefix_list_association import PrefixListAssociation, PrefixListAssociationDict
from .prefix_list_entry import PrefixListEntry, PrefixListEntryDict
from .prefix_list_id import PrefixListId, PrefixListIdDict
from .price_schedule import PriceSchedule, PriceScheduleDict
from .price_schedule_specification import PriceScheduleSpecification, PriceScheduleSpecificationDict
from .pricing_detail import PricingDetail, PricingDetailDict
from .principal_id_format import PrincipalIdFormat, PrincipalIdFormatDict
from .private_dns_details import PrivateDnsDetails, PrivateDnsDetailsDict
from .private_dns_name_configuration import PrivateDnsNameConfiguration, PrivateDnsNameConfigurationDict
from .private_dns_name_options_on_launch import PrivateDnsNameOptionsOnLaunch, PrivateDnsNameOptionsOnLaunchDict
from .private_dns_name_options_request import PrivateDnsNameOptionsRequest, PrivateDnsNameOptionsRequestDict
from .private_dns_name_options_response import PrivateDnsNameOptionsResponse, PrivateDnsNameOptionsResponseDict
from .private_ip_address_specification import PrivateIpAddressSpecification, PrivateIpAddressSpecificationDict
from .processor_info import ProcessorInfo, ProcessorInfoDict
from .product_code import ProductCode, ProductCodeDict
from .propagating_vgw import PropagatingVgw, PropagatingVgwDict
from .provision_byoip_cidr_request import ProvisionByoipCidrRequest, ProvisionByoipCidrRequestDict
from .provision_byoip_cidr_result import ProvisionByoipCidrResult, ProvisionByoipCidrResultDict
from .provision_ipam_byoasn_request import ProvisionIpamByoasnRequest, ProvisionIpamByoasnRequestDict
from .provision_ipam_byoasn_result import ProvisionIpamByoasnResult, ProvisionIpamByoasnResultDict
from .provision_ipam_pool_cidr_request import ProvisionIpamPoolCidrRequest, ProvisionIpamPoolCidrRequestDict
from .provision_ipam_pool_cidr_result import ProvisionIpamPoolCidrResult, ProvisionIpamPoolCidrResultDict
from .provision_public_ipv4_pool_cidr_request import (
    ProvisionPublicIpv4PoolCidrRequest,
    ProvisionPublicIpv4PoolCidrRequestDict,
)
from .provision_public_ipv4_pool_cidr_result import (
    ProvisionPublicIpv4PoolCidrResult,
    ProvisionPublicIpv4PoolCidrResultDict,
)
from .provisioned_bandwidth import ProvisionedBandwidth, ProvisionedBandwidthDict
from .ptr_update_status import PtrUpdateStatus, PtrUpdateStatusDict
from .public_ip_dns_name_options import PublicIpDnsNameOptions, PublicIpDnsNameOptionsDict
from .public_ipv4_pool import PublicIpv4Pool, PublicIpv4PoolDict
from .public_ipv4_pool_range import PublicIpv4PoolRange, PublicIpv4PoolRangeDict
from .purchase import Purchase, PurchaseDict
from .purchase_capacity_block_extension_request import (
    PurchaseCapacityBlockExtensionRequest,
    PurchaseCapacityBlockExtensionRequestDict,
)
from .purchase_capacity_block_extension_result import (
    PurchaseCapacityBlockExtensionResult,
    PurchaseCapacityBlockExtensionResultDict,
)
from .purchase_capacity_block_request import PurchaseCapacityBlockRequest, PurchaseCapacityBlockRequestDict
from .purchase_capacity_block_result import PurchaseCapacityBlockResult, PurchaseCapacityBlockResultDict
from .purchase_host_reservation_request import PurchaseHostReservationRequest, PurchaseHostReservationRequestDict
from .purchase_host_reservation_result import PurchaseHostReservationResult, PurchaseHostReservationResultDict
from .purchase_request import PurchaseRequest, PurchaseRequestDict
from .purchase_reserved_instances_offering_request import (
    PurchaseReservedInstancesOfferingRequest,
    PurchaseReservedInstancesOfferingRequestDict,
)
from .purchase_reserved_instances_offering_result import (
    PurchaseReservedInstancesOfferingResult,
    PurchaseReservedInstancesOfferingResultDict,
)
from .purchase_scheduled_instances_request import (
    PurchaseScheduledInstancesRequest,
    PurchaseScheduledInstancesRequestDict,
)
from .purchase_scheduled_instances_result import PurchaseScheduledInstancesResult, PurchaseScheduledInstancesResultDict
from .reboot_instances_request import RebootInstancesRequest, RebootInstancesRequestDict
from .recurring_charge import RecurringCharge, RecurringChargeDict
from .referenced_security_group import ReferencedSecurityGroup, ReferencedSecurityGroupDict
from .region import Region, RegionDict
from .region_geography import RegionGeography, RegionGeographyDict
from .regional_summary import RegionalSummary, RegionalSummaryDict
from .register_image_request import RegisterImageRequest, RegisterImageRequestDict
from .register_image_result import RegisterImageResult, RegisterImageResultDict
from .register_instance_event_notification_attributes_request import (
    RegisterInstanceEventNotificationAttributesRequest,
    RegisterInstanceEventNotificationAttributesRequestDict,
)
from .register_instance_event_notification_attributes_result import (
    RegisterInstanceEventNotificationAttributesResult,
    RegisterInstanceEventNotificationAttributesResultDict,
)
from .register_instance_tag_attribute_request import (
    RegisterInstanceTagAttributeRequest,
    RegisterInstanceTagAttributeRequestDict,
)
from .register_transit_gateway_multicast_group_members_request import (
    RegisterTransitGatewayMulticastGroupMembersRequest,
    RegisterTransitGatewayMulticastGroupMembersRequestDict,
)
from .register_transit_gateway_multicast_group_members_result import (
    RegisterTransitGatewayMulticastGroupMembersResult,
    RegisterTransitGatewayMulticastGroupMembersResultDict,
)
from .register_transit_gateway_multicast_group_sources_request import (
    RegisterTransitGatewayMulticastGroupSourcesRequest,
    RegisterTransitGatewayMulticastGroupSourcesRequestDict,
)
from .register_transit_gateway_multicast_group_sources_result import (
    RegisterTransitGatewayMulticastGroupSourcesResult,
    RegisterTransitGatewayMulticastGroupSourcesResultDict,
)
from .registered_instance import RegisteredInstance, RegisteredInstanceDict
from .reject_capacity_reservation_billing_ownership_request import (
    RejectCapacityReservationBillingOwnershipRequest,
    RejectCapacityReservationBillingOwnershipRequestDict,
)
from .reject_capacity_reservation_billing_ownership_result import (
    RejectCapacityReservationBillingOwnershipResult,
    RejectCapacityReservationBillingOwnershipResultDict,
)
from .reject_transit_gateway_client_vpn_attachment_request import (
    RejectTransitGatewayClientVpnAttachmentRequest,
    RejectTransitGatewayClientVpnAttachmentRequestDict,
)
from .reject_transit_gateway_client_vpn_attachment_result import (
    RejectTransitGatewayClientVpnAttachmentResult,
    RejectTransitGatewayClientVpnAttachmentResultDict,
)
from .reject_transit_gateway_multicast_domain_associations_request import (
    RejectTransitGatewayMulticastDomainAssociationsRequest,
    RejectTransitGatewayMulticastDomainAssociationsRequestDict,
)
from .reject_transit_gateway_multicast_domain_associations_result import (
    RejectTransitGatewayMulticastDomainAssociationsResult,
    RejectTransitGatewayMulticastDomainAssociationsResultDict,
)
from .reject_transit_gateway_peering_attachment_request import (
    RejectTransitGatewayPeeringAttachmentRequest,
    RejectTransitGatewayPeeringAttachmentRequestDict,
)
from .reject_transit_gateway_peering_attachment_result import (
    RejectTransitGatewayPeeringAttachmentResult,
    RejectTransitGatewayPeeringAttachmentResultDict,
)
from .reject_transit_gateway_vpc_attachment_request import (
    RejectTransitGatewayVpcAttachmentRequest,
    RejectTransitGatewayVpcAttachmentRequestDict,
)
from .reject_transit_gateway_vpc_attachment_result import (
    RejectTransitGatewayVpcAttachmentResult,
    RejectTransitGatewayVpcAttachmentResultDict,
)
from .reject_vpc_endpoint_connections_request import (
    RejectVpcEndpointConnectionsRequest,
    RejectVpcEndpointConnectionsRequestDict,
)
from .reject_vpc_endpoint_connections_result import (
    RejectVpcEndpointConnectionsResult,
    RejectVpcEndpointConnectionsResultDict,
)
from .reject_vpc_peering_connection_request import (
    RejectVpcPeeringConnectionRequest,
    RejectVpcPeeringConnectionRequestDict,
)
from .reject_vpc_peering_connection_result import RejectVpcPeeringConnectionResult, RejectVpcPeeringConnectionResultDict
from .release_address_request import ReleaseAddressRequest, ReleaseAddressRequestDict
from .release_hosts_request import ReleaseHostsRequest, ReleaseHostsRequestDict
from .release_hosts_result import ReleaseHostsResult, ReleaseHostsResultDict
from .release_ipam_pool_allocation_request import ReleaseIpamPoolAllocationRequest, ReleaseIpamPoolAllocationRequestDict
from .release_ipam_pool_allocation_result import ReleaseIpamPoolAllocationResult, ReleaseIpamPoolAllocationResultDict
from .remove_ipam_operating_region import RemoveIpamOperatingRegion, RemoveIpamOperatingRegionDict
from .remove_ipam_organizational_unit_exclusion import (
    RemoveIpamOrganizationalUnitExclusion,
    RemoveIpamOrganizationalUnitExclusionDict,
)
from .remove_prefix_list_entry import RemovePrefixListEntry, RemovePrefixListEntryDict
from .replace_iam_instance_profile_association_request import (
    ReplaceIamInstanceProfileAssociationRequest,
    ReplaceIamInstanceProfileAssociationRequestDict,
)
from .replace_iam_instance_profile_association_result import (
    ReplaceIamInstanceProfileAssociationResult,
    ReplaceIamInstanceProfileAssociationResultDict,
)
from .replace_image_criteria_in_allowed_images_settings_request import (
    ReplaceImageCriteriaInAllowedImagesSettingsRequest,
    ReplaceImageCriteriaInAllowedImagesSettingsRequestDict,
)
from .replace_image_criteria_in_allowed_images_settings_result import (
    ReplaceImageCriteriaInAllowedImagesSettingsResult,
    ReplaceImageCriteriaInAllowedImagesSettingsResultDict,
)
from .replace_image_instance_type_specification_request import (
    ReplaceImageInstanceTypeSpecificationRequest,
    ReplaceImageInstanceTypeSpecificationRequestDict,
)
from .replace_image_instance_type_specification_result import (
    ReplaceImageInstanceTypeSpecificationResult,
    ReplaceImageInstanceTypeSpecificationResultDict,
)
from .replace_network_acl_association_request import (
    ReplaceNetworkAclAssociationRequest,
    ReplaceNetworkAclAssociationRequestDict,
)
from .replace_network_acl_association_result import (
    ReplaceNetworkAclAssociationResult,
    ReplaceNetworkAclAssociationResultDict,
)
from .replace_network_acl_entry_request import ReplaceNetworkAclEntryRequest, ReplaceNetworkAclEntryRequestDict
from .replace_root_volume_task import ReplaceRootVolumeTask, ReplaceRootVolumeTaskDict
from .replace_route_request import ReplaceRouteRequest, ReplaceRouteRequestDict
from .replace_route_table_association_request import (
    ReplaceRouteTableAssociationRequest,
    ReplaceRouteTableAssociationRequestDict,
)
from .replace_route_table_association_result import (
    ReplaceRouteTableAssociationResult,
    ReplaceRouteTableAssociationResultDict,
)
from .replace_transit_gateway_route_request import (
    ReplaceTransitGatewayRouteRequest,
    ReplaceTransitGatewayRouteRequestDict,
)
from .replace_transit_gateway_route_result import ReplaceTransitGatewayRouteResult, ReplaceTransitGatewayRouteResultDict
from .replace_vpn_tunnel_request import ReplaceVpnTunnelRequest, ReplaceVpnTunnelRequestDict
from .replace_vpn_tunnel_result import ReplaceVpnTunnelResult, ReplaceVpnTunnelResultDict
from .report_instance_status_request import ReportInstanceStatusRequest, ReportInstanceStatusRequestDict
from .request_filter_port_range import RequestFilterPortRange, RequestFilterPortRangeDict
from .request_ipam_resource_tag import RequestIpamResourceTag, RequestIpamResourceTagDict
from .request_launch_template_data import RequestLaunchTemplateData, RequestLaunchTemplateDataDict
from .request_spot_fleet_request import RequestSpotFleetRequest, RequestSpotFleetRequestDict
from .request_spot_fleet_response import RequestSpotFleetResponse, RequestSpotFleetResponseDict
from .request_spot_instances_request import RequestSpotInstancesRequest, RequestSpotInstancesRequestDict
from .request_spot_instances_request_amazon_elastic_compute_cloud_spot_instances_api import (
    RequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi,
    RequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict,
)
from .request_spot_instances_result import RequestSpotInstancesResult, RequestSpotInstancesResultDict
from .request_spot_launch_specification import RequestSpotLaunchSpecification, RequestSpotLaunchSpecificationDict
from .reservation import Reservation, ReservationDict
from .reservation_fleet_instance_specification import (
    ReservationFleetInstanceSpecification,
    ReservationFleetInstanceSpecificationDict,
)
from .reservation_value import ReservationValue, ReservationValueDict
from .reserved_capacity_fallback_options import ReservedCapacityFallbackOptions, ReservedCapacityFallbackOptionsDict
from .reserved_capacity_fallback_options_request import (
    ReservedCapacityFallbackOptionsRequest,
    ReservedCapacityFallbackOptionsRequestDict,
)
from .reserved_capacity_options import ReservedCapacityOptions, ReservedCapacityOptionsDict
from .reserved_capacity_options_request import ReservedCapacityOptionsRequest, ReservedCapacityOptionsRequestDict
from .reserved_instance_limit_price import ReservedInstanceLimitPrice, ReservedInstanceLimitPriceDict
from .reserved_instance_reservation_value import ReservedInstanceReservationValue, ReservedInstanceReservationValueDict
from .reserved_instances import ReservedInstances, ReservedInstancesDict
from .reserved_instances_configuration import ReservedInstancesConfiguration, ReservedInstancesConfigurationDict
from .reserved_instances_id import ReservedInstancesId, ReservedInstancesIdDict
from .reserved_instances_listing import ReservedInstancesListing, ReservedInstancesListingDict
from .reserved_instances_modification import ReservedInstancesModification, ReservedInstancesModificationDict
from .reserved_instances_modification_result import (
    ReservedInstancesModificationResult,
    ReservedInstancesModificationResultDict,
)
from .reserved_instances_offering import ReservedInstancesOffering, ReservedInstancesOfferingDict
from .reset_address_attribute_request import ResetAddressAttributeRequest, ResetAddressAttributeRequestDict
from .reset_address_attribute_result import ResetAddressAttributeResult, ResetAddressAttributeResultDict
from .reset_ebs_default_kms_key_id_request import ResetEbsDefaultKmsKeyIdRequest, ResetEbsDefaultKmsKeyIdRequestDict
from .reset_ebs_default_kms_key_id_result import ResetEbsDefaultKmsKeyIdResult, ResetEbsDefaultKmsKeyIdResultDict
from .reset_fpga_image_attribute_request import ResetFpgaImageAttributeRequest, ResetFpgaImageAttributeRequestDict
from .reset_fpga_image_attribute_result import ResetFpgaImageAttributeResult, ResetFpgaImageAttributeResultDict
from .reset_image_attribute_request import ResetImageAttributeRequest, ResetImageAttributeRequestDict
from .reset_instance_attribute_request import ResetInstanceAttributeRequest, ResetInstanceAttributeRequestDict
from .reset_network_interface_attribute_request import (
    ResetNetworkInterfaceAttributeRequest,
    ResetNetworkInterfaceAttributeRequestDict,
)
from .reset_snapshot_attribute_request import ResetSnapshotAttributeRequest, ResetSnapshotAttributeRequestDict
from .resource_statement import ResourceStatement, ResourceStatementDict
from .resource_statement_request import ResourceStatementRequest, ResourceStatementRequestDict
from .resource_type_option import ResourceTypeOption, ResourceTypeOptionDict
from .resource_type_request import ResourceTypeRequest, ResourceTypeRequestDict
from .response_error import ResponseError, ResponseErrorDict
from .response_launch_template_data import ResponseLaunchTemplateData, ResponseLaunchTemplateDataDict
from .response_launch_template_data_amazon_elastic_compute_cloud_operations_api import (
    ResponseLaunchTemplateDataAmazonElasticComputeCloudOperationsApi,
    ResponseLaunchTemplateDataAmazonElasticComputeCloudOperationsApiDict,
)
from .restore_address_to_classic_request import RestoreAddressToClassicRequest, RestoreAddressToClassicRequestDict
from .restore_address_to_classic_result import RestoreAddressToClassicResult, RestoreAddressToClassicResultDict
from .restore_image_from_recycle_bin_request import (
    RestoreImageFromRecycleBinRequest,
    RestoreImageFromRecycleBinRequestDict,
)
from .restore_image_from_recycle_bin_result import (
    RestoreImageFromRecycleBinResult,
    RestoreImageFromRecycleBinResultDict,
)
from .restore_managed_prefix_list_version_request import (
    RestoreManagedPrefixListVersionRequest,
    RestoreManagedPrefixListVersionRequestDict,
)
from .restore_managed_prefix_list_version_result import (
    RestoreManagedPrefixListVersionResult,
    RestoreManagedPrefixListVersionResultDict,
)
from .restore_snapshot_from_recycle_bin_request import (
    RestoreSnapshotFromRecycleBinRequest,
    RestoreSnapshotFromRecycleBinRequestDict,
)
from .restore_snapshot_from_recycle_bin_result import (
    RestoreSnapshotFromRecycleBinResult,
    RestoreSnapshotFromRecycleBinResultDict,
)
from .restore_snapshot_tier_request import RestoreSnapshotTierRequest, RestoreSnapshotTierRequestDict
from .restore_snapshot_tier_result import RestoreSnapshotTierResult, RestoreSnapshotTierResultDict
from .restore_volume_from_recycle_bin_request import (
    RestoreVolumeFromRecycleBinRequest,
    RestoreVolumeFromRecycleBinRequestDict,
)
from .restore_volume_from_recycle_bin_result import (
    RestoreVolumeFromRecycleBinResult,
    RestoreVolumeFromRecycleBinResultDict,
)
from .revoke_client_vpn_ingress_request import RevokeClientVpnIngressRequest, RevokeClientVpnIngressRequestDict
from .revoke_client_vpn_ingress_result import RevokeClientVpnIngressResult, RevokeClientVpnIngressResultDict
from .revoke_security_group_egress_request import RevokeSecurityGroupEgressRequest, RevokeSecurityGroupEgressRequestDict
from .revoke_security_group_egress_result import RevokeSecurityGroupEgressResult, RevokeSecurityGroupEgressResultDict
from .revoke_security_group_ingress_request import (
    RevokeSecurityGroupIngressRequest,
    RevokeSecurityGroupIngressRequestDict,
)
from .revoke_security_group_ingress_result import RevokeSecurityGroupIngressResult, RevokeSecurityGroupIngressResultDict
from .revoked_security_group_rule import RevokedSecurityGroupRule, RevokedSecurityGroupRuleDict
from .route import Route, RouteDict
from .route_server import RouteServer, RouteServerDict
from .route_server_association import RouteServerAssociation, RouteServerAssociationDict
from .route_server_bfd_status import RouteServerBfdStatus, RouteServerBfdStatusDict
from .route_server_bgp_options import RouteServerBgpOptions, RouteServerBgpOptionsDict
from .route_server_bgp_options_request import RouteServerBgpOptionsRequest, RouteServerBgpOptionsRequestDict
from .route_server_bgp_status import RouteServerBgpStatus, RouteServerBgpStatusDict
from .route_server_endpoint import RouteServerEndpoint, RouteServerEndpointDict
from .route_server_peer import RouteServerPeer, RouteServerPeerDict
from .route_server_propagation import RouteServerPropagation, RouteServerPropagationDict
from .route_server_route import RouteServerRoute, RouteServerRouteDict
from .route_server_route_installation_detail import (
    RouteServerRouteInstallationDetail,
    RouteServerRouteInstallationDetailDict,
)
from .route_table import RouteTable, RouteTableDict
from .route_table_association import RouteTableAssociation, RouteTableAssociationDict
from .route_table_association_state import RouteTableAssociationState, RouteTableAssociationStateDict
from .rule_group_rule_options_pair import RuleGroupRuleOptionsPair, RuleGroupRuleOptionsPairDict
from .rule_group_type_pair import RuleGroupTypePair, RuleGroupTypePairDict
from .rule_option import RuleOption, RuleOptionDict
from .run_instances_monitoring_enabled import RunInstancesMonitoringEnabled, RunInstancesMonitoringEnabledDict
from .run_instances_request import RunInstancesRequest, RunInstancesRequestDict
from .run_scheduled_instances_request import RunScheduledInstancesRequest, RunScheduledInstancesRequestDict
from .run_scheduled_instances_result import RunScheduledInstancesResult, RunScheduledInstancesResultDict
from .s3_object_tag import S3ObjectTag, S3ObjectTagDict
from .s3_storage import S3Storage, S3StorageDict
from .scan_result_condition import ScanResultCondition, ScanResultConditionDict
from .scan_result_condition_request import ScanResultConditionRequest, ScanResultConditionRequestDict
from .scan_results import ScanResults, ScanResultsDict
from .scheduled_instance import ScheduledInstance, ScheduledInstanceDict
from .scheduled_instance_availability import ScheduledInstanceAvailability, ScheduledInstanceAvailabilityDict
from .scheduled_instance_recurrence import ScheduledInstanceRecurrence, ScheduledInstanceRecurrenceDict
from .scheduled_instance_recurrence_request import (
    ScheduledInstanceRecurrenceRequest,
    ScheduledInstanceRecurrenceRequestDict,
)
from .scheduled_instances_block_device_mapping import (
    ScheduledInstancesBlockDeviceMapping,
    ScheduledInstancesBlockDeviceMappingDict,
)
from .scheduled_instances_ebs import ScheduledInstancesEbs, ScheduledInstancesEbsDict
from .scheduled_instances_iam_instance_profile import (
    ScheduledInstancesIamInstanceProfile,
    ScheduledInstancesIamInstanceProfileDict,
)
from .scheduled_instances_ipv6_address import ScheduledInstancesIpv6Address, ScheduledInstancesIpv6AddressDict
from .scheduled_instances_launch_specification import (
    ScheduledInstancesLaunchSpecification,
    ScheduledInstancesLaunchSpecificationDict,
)
from .scheduled_instances_monitoring import ScheduledInstancesMonitoring, ScheduledInstancesMonitoringDict
from .scheduled_instances_network_interface import (
    ScheduledInstancesNetworkInterface,
    ScheduledInstancesNetworkInterfaceDict,
)
from .scheduled_instances_placement import ScheduledInstancesPlacement, ScheduledInstancesPlacementDict
from .scheduled_instances_private_ip_address_config import (
    ScheduledInstancesPrivateIpAddressConfig,
    ScheduledInstancesPrivateIpAddressConfigDict,
)
from .search_local_gateway_routes_request import SearchLocalGatewayRoutesRequest, SearchLocalGatewayRoutesRequestDict
from .search_local_gateway_routes_result import SearchLocalGatewayRoutesResult, SearchLocalGatewayRoutesResultDict
from .search_transit_gateway_multicast_groups_request import (
    SearchTransitGatewayMulticastGroupsRequest,
    SearchTransitGatewayMulticastGroupsRequestDict,
)
from .search_transit_gateway_multicast_groups_result import (
    SearchTransitGatewayMulticastGroupsResult,
    SearchTransitGatewayMulticastGroupsResultDict,
)
from .search_transit_gateway_routes_request import (
    SearchTransitGatewayRoutesRequest,
    SearchTransitGatewayRoutesRequestDict,
)
from .search_transit_gateway_routes_result import SearchTransitGatewayRoutesResult, SearchTransitGatewayRoutesResultDict
from .secondary_interface import SecondaryInterface, SecondaryInterfaceDict
from .secondary_interface_attachment import SecondaryInterfaceAttachment, SecondaryInterfaceAttachmentDict
from .secondary_interface_ipv4_address import SecondaryInterfaceIpv4Address, SecondaryInterfaceIpv4AddressDict
from .secondary_interface_private_ip_address_specification import (
    SecondaryInterfacePrivateIpAddressSpecification,
    SecondaryInterfacePrivateIpAddressSpecificationDict,
)
from .secondary_interface_private_ip_address_specification_request import (
    SecondaryInterfacePrivateIpAddressSpecificationRequest,
    SecondaryInterfacePrivateIpAddressSpecificationRequestDict,
)
from .secondary_network import SecondaryNetwork, SecondaryNetworkDict
from .secondary_network_ipv4_cidr_block_association import (
    SecondaryNetworkIpv4CidrBlockAssociation,
    SecondaryNetworkIpv4CidrBlockAssociationDict,
)
from .secondary_subnet import SecondarySubnet, SecondarySubnetDict
from .secondary_subnet_ipv4_cidr_block_association import (
    SecondarySubnetIpv4CidrBlockAssociation,
    SecondarySubnetIpv4CidrBlockAssociationDict,
)
from .secure_blob_attribute_value import SecureBlobAttributeValue, SecureBlobAttributeValueDict
from .security_group import SecurityGroup, SecurityGroupDict
from .security_group_for_vpc import SecurityGroupForVpc, SecurityGroupForVpcDict
from .security_group_identifier import SecurityGroupIdentifier, SecurityGroupIdentifierDict
from .security_group_reference import SecurityGroupReference, SecurityGroupReferenceDict
from .security_group_rule import SecurityGroupRule, SecurityGroupRuleDict
from .security_group_rule_description import SecurityGroupRuleDescription, SecurityGroupRuleDescriptionDict
from .security_group_rule_request import SecurityGroupRuleRequest, SecurityGroupRuleRequestDict
from .security_group_rule_update import SecurityGroupRuleUpdate, SecurityGroupRuleUpdateDict
from .security_group_vpc_association import SecurityGroupVpcAssociation, SecurityGroupVpcAssociationDict
from .send_diagnostic_interrupt_request import SendDiagnosticInterruptRequest, SendDiagnosticInterruptRequestDict
from .send_serial_console_ssh_public_key_request import (
    SendSerialConsoleSshPublicKeyRequest,
    SendSerialConsoleSshPublicKeyRequestDict,
)
from .send_serial_console_ssh_public_key_response import (
    SendSerialConsoleSshPublicKeyResponse,
    SendSerialConsoleSshPublicKeyResponseDict,
)
from .send_ssh_public_key_request import SendSshPublicKeyRequest, SendSshPublicKeyRequestDict
from .send_ssh_public_key_response import SendSshPublicKeyResponse, SendSshPublicKeyResponseDict
from .serial_console_session_unavailable_exception import (
    SerialConsoleSessionUnavailableException,
    SerialConsoleSessionUnavailableExceptionDict,
)
from .serial_console_session_unavailable_exception_error import (
    SerialConsoleSessionUnavailableExceptionError,
    SerialConsoleSessionUnavailableExceptionErrorDict,
)
from .service_configuration import ServiceConfiguration, ServiceConfigurationDict
from .service_detail import ServiceDetail, ServiceDetailDict
from .service_exception import ServiceException, ServiceExceptionDict
from .service_exception_error import ServiceExceptionError, ServiceExceptionErrorDict
from .service_link_virtual_interface import ServiceLinkVirtualInterface, ServiceLinkVirtualInterfaceDict
from .service_type_detail import ServiceTypeDetail, ServiceTypeDetailDict
from .slot_date_time_range_request import SlotDateTimeRangeRequest, SlotDateTimeRangeRequestDict
from .slot_start_time_range_request import SlotStartTimeRangeRequest, SlotStartTimeRangeRequestDict
from .snapshot import Snapshot, SnapshotDict
from .snapshot_detail import SnapshotDetail, SnapshotDetailDict
from .snapshot_disk_container import SnapshotDiskContainer, SnapshotDiskContainerDict
from .snapshot_info import SnapshotInfo, SnapshotInfoDict
from .snapshot_recycle_bin_info import SnapshotRecycleBinInfo, SnapshotRecycleBinInfoDict
from .snapshot_task_detail import SnapshotTaskDetail, SnapshotTaskDetailDict
from .snapshot_tier_status import SnapshotTierStatus, SnapshotTierStatusDict
from .spot_capacity_rebalance import SpotCapacityRebalance, SpotCapacityRebalanceDict
from .spot_datafeed_subscription import SpotDatafeedSubscription, SpotDatafeedSubscriptionDict
from .spot_fleet_launch_specification import SpotFleetLaunchSpecification, SpotFleetLaunchSpecificationDict
from .spot_fleet_monitoring import SpotFleetMonitoring, SpotFleetMonitoringDict
from .spot_fleet_request_config import SpotFleetRequestConfig, SpotFleetRequestConfigDict
from .spot_fleet_request_config_data import SpotFleetRequestConfigData, SpotFleetRequestConfigDataDict
from .spot_fleet_request_config_data_amazon_elastic_compute_cloud_spot_fleet_request_api import (
    SpotFleetRequestConfigDataAmazonElasticComputeCloudSpotFleetRequestApi,
    SpotFleetRequestConfigDataAmazonElasticComputeCloudSpotFleetRequestApiDict,
)
from .spot_fleet_tag_specification import SpotFleetTagSpecification, SpotFleetTagSpecificationDict
from .spot_instance_request import SpotInstanceRequest, SpotInstanceRequestDict
from .spot_instance_state_fault import SpotInstanceStateFault, SpotInstanceStateFaultDict
from .spot_instance_status import SpotInstanceStatus, SpotInstanceStatusDict
from .spot_maintenance_strategies import SpotMaintenanceStrategies, SpotMaintenanceStrategiesDict
from .spot_market_options import SpotMarketOptions, SpotMarketOptionsDict
from .spot_options import SpotOptions, SpotOptionsDict
from .spot_options_request import SpotOptionsRequest, SpotOptionsRequestDict
from .spot_placement import SpotPlacement, SpotPlacementDict
from .spot_placement_score import SpotPlacementScore, SpotPlacementScoreDict
from .spot_price import SpotPrice, SpotPriceDict
from .stale_ip_permission import StaleIpPermission, StaleIpPermissionDict
from .stale_security_group import StaleSecurityGroup, StaleSecurityGroupDict
from .start_declarative_policies_report_request import (
    StartDeclarativePoliciesReportRequest,
    StartDeclarativePoliciesReportRequestDict,
)
from .start_declarative_policies_report_result import (
    StartDeclarativePoliciesReportResult,
    StartDeclarativePoliciesReportResultDict,
)
from .start_instances_request import StartInstancesRequest, StartInstancesRequestDict
from .start_instances_result import StartInstancesResult, StartInstancesResultDict
from .start_network_insights_access_scope_analysis_request import (
    StartNetworkInsightsAccessScopeAnalysisRequest,
    StartNetworkInsightsAccessScopeAnalysisRequestDict,
)
from .start_network_insights_access_scope_analysis_result import (
    StartNetworkInsightsAccessScopeAnalysisResult,
    StartNetworkInsightsAccessScopeAnalysisResultDict,
)
from .start_network_insights_analysis_request import (
    StartNetworkInsightsAnalysisRequest,
    StartNetworkInsightsAnalysisRequestDict,
)
from .start_network_insights_analysis_result import (
    StartNetworkInsightsAnalysisResult,
    StartNetworkInsightsAnalysisResultDict,
)
from .start_vpc_endpoint_service_private_dns_verification_request import (
    StartVpcEndpointServicePrivateDnsVerificationRequest,
    StartVpcEndpointServicePrivateDnsVerificationRequestDict,
)
from .start_vpc_endpoint_service_private_dns_verification_result import (
    StartVpcEndpointServicePrivateDnsVerificationResult,
    StartVpcEndpointServicePrivateDnsVerificationResultDict,
)
from .state_reason import StateReason, StateReasonDict
from .stop_instances_request import StopInstancesRequest, StopInstancesRequestDict
from .stop_instances_result import StopInstancesResult, StopInstancesResultDict
from .storage import Storage, StorageDict
from .storage_location import StorageLocation, StorageLocationDict
from .store_image_task_result import StoreImageTaskResult, StoreImageTaskResultDict
from .subnet import Subnet, SubnetDict
from .subnet_association import SubnetAssociation, SubnetAssociationDict
from .subnet_cidr_block_state import SubnetCidrBlockState, SubnetCidrBlockStateDict
from .subnet_cidr_reservation import SubnetCidrReservation, SubnetCidrReservationDict
from .subnet_configuration import SubnetConfiguration, SubnetConfigurationDict
from .subnet_ip_prefixes import SubnetIpPrefixes, SubnetIpPrefixesDict
from .subnet_ipv6_cidr_block_association import SubnetIpv6CidrBlockAssociation, SubnetIpv6CidrBlockAssociationDict
from .subscription import Subscription, SubscriptionDict
from .successful_association_response_object import (
    SuccessfulAssociationResponseObject,
    SuccessfulAssociationResponseObjectDict,
)
from .successful_instance_credit_specification_item import (
    SuccessfulInstanceCreditSpecificationItem,
    SuccessfulInstanceCreditSpecificationItemDict,
)
from .successful_queued_purchase_deletion import SuccessfulQueuedPurchaseDeletion, SuccessfulQueuedPurchaseDeletionDict
from .successful_suppression_response_object import (
    SuccessfulSuppressionResponseObject,
    SuccessfulSuppressionResponseObjectDict,
)
from .supported_region_detail import SupportedRegionDetail, SupportedRegionDetailDict
from .tag_description import TagDescription, TagDescriptionDict
from .tag_field_specification_request import TagFieldSpecificationRequest, TagFieldSpecificationRequestDict
from .tag_field_specification_response import TagFieldSpecificationResponse, TagFieldSpecificationResponseDict
from .tag_model import TagModel, TagModelDict
from .tag_specification import TagSpecification, TagSpecificationDict
from .tag_specification_amazon_elastic_compute_cloud_flow_log_api import (
    TagSpecificationAmazonElasticComputeCloudFlowLogApi,
    TagSpecificationAmazonElasticComputeCloudFlowLogApiDict,
)
from .target_capacity_specification import TargetCapacitySpecification, TargetCapacitySpecificationDict
from .target_capacity_specification_request import (
    TargetCapacitySpecificationRequest,
    TargetCapacitySpecificationRequestDict,
)
from .target_configuration import TargetConfiguration, TargetConfigurationDict
from .target_configuration_request import TargetConfigurationRequest, TargetConfigurationRequestDict
from .target_group import TargetGroup, TargetGroupDict
from .target_groups_config import TargetGroupsConfig, TargetGroupsConfigDict
from .target_network import TargetNetwork, TargetNetworkDict
from .target_reservation_value import TargetReservationValue, TargetReservationValueDict
from .terminate_client_vpn_connections_request import (
    TerminateClientVpnConnectionsRequest,
    TerminateClientVpnConnectionsRequestDict,
)
from .terminate_client_vpn_connections_result import (
    TerminateClientVpnConnectionsResult,
    TerminateClientVpnConnectionsResultDict,
)
from .terminate_connection_status import TerminateConnectionStatus, TerminateConnectionStatusDict
from .terminate_instances_request import TerminateInstancesRequest, TerminateInstancesRequestDict
from .terminate_instances_result import TerminateInstancesResult, TerminateInstancesResultDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .throttling_exception_error import ThrottlingExceptionError, ThrottlingExceptionErrorDict
from .through_resources_statement import ThroughResourcesStatement, ThroughResourcesStatementDict
from .through_resources_statement_request import ThroughResourcesStatementRequest, ThroughResourcesStatementRequestDict
from .total_local_storage_gb import TotalLocalStorageGb, TotalLocalStorageGbDict
from .total_local_storage_gb_request import TotalLocalStorageGbRequest, TotalLocalStorageGbRequestDict
from .traffic_mirror_filter import TrafficMirrorFilter, TrafficMirrorFilterDict
from .traffic_mirror_filter_rule import TrafficMirrorFilterRule, TrafficMirrorFilterRuleDict
from .traffic_mirror_filter_rule_amazon_elastic_compute_cloud_traffic_mirror_filter_rule_api import (
    TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApi,
    TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApiDict,
)
from .traffic_mirror_port_range import TrafficMirrorPortRange, TrafficMirrorPortRangeDict
from .traffic_mirror_port_range_request import TrafficMirrorPortRangeRequest, TrafficMirrorPortRangeRequestDict
from .traffic_mirror_session import TrafficMirrorSession, TrafficMirrorSessionDict
from .traffic_mirror_target import TrafficMirrorTarget, TrafficMirrorTargetDict
from .transit_gateway import TransitGateway, TransitGatewayDict
from .transit_gateway_association import TransitGatewayAssociation, TransitGatewayAssociationDict
from .transit_gateway_attachment import TransitGatewayAttachment, TransitGatewayAttachmentDict
from .transit_gateway_attachment_association import (
    TransitGatewayAttachmentAssociation,
    TransitGatewayAttachmentAssociationDict,
)
from .transit_gateway_attachment_bgp_configuration import (
    TransitGatewayAttachmentBgpConfiguration,
    TransitGatewayAttachmentBgpConfigurationDict,
)
from .transit_gateway_attachment_propagation import (
    TransitGatewayAttachmentPropagation,
    TransitGatewayAttachmentPropagationDict,
)
from .transit_gateway_client_vpn_attachment import (
    TransitGatewayClientVpnAttachment,
    TransitGatewayClientVpnAttachmentDict,
)
from .transit_gateway_configuration_describe_endpoint_structure import (
    TransitGatewayConfigurationDescribeEndpointStructure,
    TransitGatewayConfigurationDescribeEndpointStructureDict,
)
from .transit_gateway_configuration_input_structure import (
    TransitGatewayConfigurationInputStructure,
    TransitGatewayConfigurationInputStructureDict,
)
from .transit_gateway_connect import TransitGatewayConnect, TransitGatewayConnectDict
from .transit_gateway_connect_options import TransitGatewayConnectOptions, TransitGatewayConnectOptionsDict
from .transit_gateway_connect_peer import TransitGatewayConnectPeer, TransitGatewayConnectPeerDict
from .transit_gateway_connect_peer_configuration import (
    TransitGatewayConnectPeerConfiguration,
    TransitGatewayConnectPeerConfigurationDict,
)
from .transit_gateway_connect_request_bgp_options import (
    TransitGatewayConnectRequestBgpOptions,
    TransitGatewayConnectRequestBgpOptionsDict,
)
from .transit_gateway_metering_policy import TransitGatewayMeteringPolicy, TransitGatewayMeteringPolicyDict
from .transit_gateway_metering_policy_entry import (
    TransitGatewayMeteringPolicyEntry,
    TransitGatewayMeteringPolicyEntryDict,
)
from .transit_gateway_metering_policy_rule import TransitGatewayMeteringPolicyRule, TransitGatewayMeteringPolicyRuleDict
from .transit_gateway_multicast_deregistered_group_members import (
    TransitGatewayMulticastDeregisteredGroupMembers,
    TransitGatewayMulticastDeregisteredGroupMembersDict,
)
from .transit_gateway_multicast_deregistered_group_sources import (
    TransitGatewayMulticastDeregisteredGroupSources,
    TransitGatewayMulticastDeregisteredGroupSourcesDict,
)
from .transit_gateway_multicast_domain import TransitGatewayMulticastDomain, TransitGatewayMulticastDomainDict
from .transit_gateway_multicast_domain_association import (
    TransitGatewayMulticastDomainAssociation,
    TransitGatewayMulticastDomainAssociationDict,
)
from .transit_gateway_multicast_domain_associations import (
    TransitGatewayMulticastDomainAssociations,
    TransitGatewayMulticastDomainAssociationsDict,
)
from .transit_gateway_multicast_domain_options import (
    TransitGatewayMulticastDomainOptions,
    TransitGatewayMulticastDomainOptionsDict,
)
from .transit_gateway_multicast_group import TransitGatewayMulticastGroup, TransitGatewayMulticastGroupDict
from .transit_gateway_multicast_registered_group_members import (
    TransitGatewayMulticastRegisteredGroupMembers,
    TransitGatewayMulticastRegisteredGroupMembersDict,
)
from .transit_gateway_multicast_registered_group_sources import (
    TransitGatewayMulticastRegisteredGroupSources,
    TransitGatewayMulticastRegisteredGroupSourcesDict,
)
from .transit_gateway_nat_rule import TransitGatewayNatRule, TransitGatewayNatRuleDict
from .transit_gateway_nat_rule_request import TransitGatewayNatRuleRequest, TransitGatewayNatRuleRequestDict
from .transit_gateway_options import TransitGatewayOptions, TransitGatewayOptionsDict
from .transit_gateway_peering_attachment import TransitGatewayPeeringAttachment, TransitGatewayPeeringAttachmentDict
from .transit_gateway_peering_attachment_options import (
    TransitGatewayPeeringAttachmentOptions,
    TransitGatewayPeeringAttachmentOptionsDict,
)
from .transit_gateway_policy_rule import TransitGatewayPolicyRule, TransitGatewayPolicyRuleDict
from .transit_gateway_policy_rule_meta_data import (
    TransitGatewayPolicyRuleMetaData,
    TransitGatewayPolicyRuleMetaDataDict,
)
from .transit_gateway_policy_table import TransitGatewayPolicyTable, TransitGatewayPolicyTableDict
from .transit_gateway_policy_table_association import (
    TransitGatewayPolicyTableAssociation,
    TransitGatewayPolicyTableAssociationDict,
)
from .transit_gateway_policy_table_entry import TransitGatewayPolicyTableEntry, TransitGatewayPolicyTableEntryDict
from .transit_gateway_prefix_list_attachment import (
    TransitGatewayPrefixListAttachment,
    TransitGatewayPrefixListAttachmentDict,
)
from .transit_gateway_prefix_list_reference import (
    TransitGatewayPrefixListReference,
    TransitGatewayPrefixListReferenceDict,
)
from .transit_gateway_propagation import TransitGatewayPropagation, TransitGatewayPropagationDict
from .transit_gateway_request_options import TransitGatewayRequestOptions, TransitGatewayRequestOptionsDict
from .transit_gateway_request_policy_rule import TransitGatewayRequestPolicyRule, TransitGatewayRequestPolicyRuleDict
from .transit_gateway_request_policy_rule_meta_data import (
    TransitGatewayRequestPolicyRuleMetaData,
    TransitGatewayRequestPolicyRuleMetaDataDict,
)
from .transit_gateway_route import TransitGatewayRoute, TransitGatewayRouteDict
from .transit_gateway_route_amazon_elastic_compute_cloud_transit_gateway_route_api import (
    TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApi,
    TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApiDict,
)
from .transit_gateway_route_attachment import TransitGatewayRouteAttachment, TransitGatewayRouteAttachmentDict
from .transit_gateway_route_table import TransitGatewayRouteTable, TransitGatewayRouteTableDict
from .transit_gateway_route_table_announcement import (
    TransitGatewayRouteTableAnnouncement,
    TransitGatewayRouteTableAnnouncementDict,
)
from .transit_gateway_route_table_association import (
    TransitGatewayRouteTableAssociation,
    TransitGatewayRouteTableAssociationDict,
)
from .transit_gateway_route_table_propagation import (
    TransitGatewayRouteTablePropagation,
    TransitGatewayRouteTablePropagationDict,
)
from .transit_gateway_route_table_route import TransitGatewayRouteTableRoute, TransitGatewayRouteTableRouteDict
from .transit_gateway_vpc_attachment import TransitGatewayVpcAttachment, TransitGatewayVpcAttachmentDict
from .transit_gateway_vpc_attachment_options import (
    TransitGatewayVpcAttachmentOptions,
    TransitGatewayVpcAttachmentOptionsDict,
)
from .trunk_interface_association import TrunkInterfaceAssociation, TrunkInterfaceAssociationDict
from .tunnel_option import TunnelOption, TunnelOptionDict
from .unassign_ipv6_addresses_request import UnassignIpv6AddressesRequest, UnassignIpv6AddressesRequestDict
from .unassign_ipv6_addresses_result import UnassignIpv6AddressesResult, UnassignIpv6AddressesResultDict
from .unassign_private_ip_addresses_request import (
    UnassignPrivateIpAddressesRequest,
    UnassignPrivateIpAddressesRequestDict,
)
from .unassign_private_nat_gateway_address_request import (
    UnassignPrivateNatGatewayAddressRequest,
    UnassignPrivateNatGatewayAddressRequestDict,
)
from .unassign_private_nat_gateway_address_result import (
    UnassignPrivateNatGatewayAddressResult,
    UnassignPrivateNatGatewayAddressResultDict,
)
from .unlock_snapshot_request import UnlockSnapshotRequest, UnlockSnapshotRequestDict
from .unlock_snapshot_result import UnlockSnapshotResult, UnlockSnapshotResultDict
from .unmonitor_instances_request import UnmonitorInstancesRequest, UnmonitorInstancesRequestDict
from .unmonitor_instances_result import UnmonitorInstancesResult, UnmonitorInstancesResultDict
from .unsuccessful_association_response_object import (
    UnsuccessfulAssociationResponseObject,
    UnsuccessfulAssociationResponseObjectDict,
)
from .unsuccessful_instance_credit_specification_item import (
    UnsuccessfulInstanceCreditSpecificationItem,
    UnsuccessfulInstanceCreditSpecificationItemDict,
)
from .unsuccessful_instance_credit_specification_item_error import (
    UnsuccessfulInstanceCreditSpecificationItemError,
    UnsuccessfulInstanceCreditSpecificationItemErrorDict,
)
from .unsuccessful_item import UnsuccessfulItem, UnsuccessfulItemDict
from .unsuccessful_item_error import UnsuccessfulItemError, UnsuccessfulItemErrorDict
from .unsuccessful_suppression_response_object import (
    UnsuccessfulSuppressionResponseObject,
    UnsuccessfulSuppressionResponseObjectDict,
)
from .update_capacity_manager_monitored_tag_keys_request import (
    UpdateCapacityManagerMonitoredTagKeysRequest,
    UpdateCapacityManagerMonitoredTagKeysRequestDict,
)
from .update_capacity_manager_monitored_tag_keys_result import (
    UpdateCapacityManagerMonitoredTagKeysResult,
    UpdateCapacityManagerMonitoredTagKeysResultDict,
)
from .update_capacity_manager_organizations_access_request import (
    UpdateCapacityManagerOrganizationsAccessRequest,
    UpdateCapacityManagerOrganizationsAccessRequestDict,
)
from .update_capacity_manager_organizations_access_result import (
    UpdateCapacityManagerOrganizationsAccessResult,
    UpdateCapacityManagerOrganizationsAccessResultDict,
)
from .update_interruptible_capacity_reservation_allocation_request import (
    UpdateInterruptibleCapacityReservationAllocationRequest,
    UpdateInterruptibleCapacityReservationAllocationRequestDict,
)
from .update_interruptible_capacity_reservation_allocation_result import (
    UpdateInterruptibleCapacityReservationAllocationResult,
    UpdateInterruptibleCapacityReservationAllocationResultDict,
)
from .update_security_group_rule_descriptions_egress_request import (
    UpdateSecurityGroupRuleDescriptionsEgressRequest,
    UpdateSecurityGroupRuleDescriptionsEgressRequestDict,
)
from .update_security_group_rule_descriptions_egress_result import (
    UpdateSecurityGroupRuleDescriptionsEgressResult,
    UpdateSecurityGroupRuleDescriptionsEgressResultDict,
)
from .update_security_group_rule_descriptions_ingress_request import (
    UpdateSecurityGroupRuleDescriptionsIngressRequest,
    UpdateSecurityGroupRuleDescriptionsIngressRequestDict,
)
from .update_security_group_rule_descriptions_ingress_result import (
    UpdateSecurityGroupRuleDescriptionsIngressResult,
    UpdateSecurityGroupRuleDescriptionsIngressResultDict,
)
from .user_bucket import UserBucket, UserBucketDict
from .user_bucket_details import UserBucketDetails, UserBucketDetailsDict
from .user_data import UserData, UserDataDict
from .user_id_group_pair import UserIdGroupPair, UserIdGroupPairDict
from .v_cpu_count_range import VCpuCountRange, VCpuCountRangeDict
from .v_cpu_count_range_request import VCpuCountRangeRequest, VCpuCountRangeRequestDict
from .v_cpu_info import VCpuInfo, VCpuInfoDict
from .validate_security_group_quotas_for_interface_request import (
    ValidateSecurityGroupQuotasForInterfaceRequest,
    ValidateSecurityGroupQuotasForInterfaceRequestDict,
)
from .validate_security_group_quotas_for_interface_result import (
    ValidateSecurityGroupQuotasForInterfaceResult,
    ValidateSecurityGroupQuotasForInterfaceResultDict,
)
from .validation_error import ValidationError, ValidationErrorDict
from .validation_warning import ValidationWarning, ValidationWarningDict
from .verified_access_endpoint import VerifiedAccessEndpoint, VerifiedAccessEndpointDict
from .verified_access_endpoint_cidr_options import (
    VerifiedAccessEndpointCidrOptions,
    VerifiedAccessEndpointCidrOptionsDict,
)
from .verified_access_endpoint_eni_options import VerifiedAccessEndpointEniOptions, VerifiedAccessEndpointEniOptionsDict
from .verified_access_endpoint_load_balancer_options import (
    VerifiedAccessEndpointLoadBalancerOptions,
    VerifiedAccessEndpointLoadBalancerOptionsDict,
)
from .verified_access_endpoint_port_range import VerifiedAccessEndpointPortRange, VerifiedAccessEndpointPortRangeDict
from .verified_access_endpoint_rds_options import VerifiedAccessEndpointRdsOptions, VerifiedAccessEndpointRdsOptionsDict
from .verified_access_endpoint_status import VerifiedAccessEndpointStatus, VerifiedAccessEndpointStatusDict
from .verified_access_endpoint_target import VerifiedAccessEndpointTarget, VerifiedAccessEndpointTargetDict
from .verified_access_group import VerifiedAccessGroup, VerifiedAccessGroupDict
from .verified_access_instance import VerifiedAccessInstance, VerifiedAccessInstanceDict
from .verified_access_instance_custom_sub_domain import (
    VerifiedAccessInstanceCustomSubDomain,
    VerifiedAccessInstanceCustomSubDomainDict,
)
from .verified_access_instance_logging_configuration import (
    VerifiedAccessInstanceLoggingConfiguration,
    VerifiedAccessInstanceLoggingConfigurationDict,
)
from .verified_access_instance_open_vpn_client_configuration import (
    VerifiedAccessInstanceOpenVpnClientConfiguration,
    VerifiedAccessInstanceOpenVpnClientConfigurationDict,
)
from .verified_access_instance_open_vpn_client_configuration_route import (
    VerifiedAccessInstanceOpenVpnClientConfigurationRoute,
    VerifiedAccessInstanceOpenVpnClientConfigurationRouteDict,
)
from .verified_access_instance_user_trust_provider_client_configuration import (
    VerifiedAccessInstanceUserTrustProviderClientConfiguration,
    VerifiedAccessInstanceUserTrustProviderClientConfigurationDict,
)
from .verified_access_log_cloud_watch_logs_destination import (
    VerifiedAccessLogCloudWatchLogsDestination,
    VerifiedAccessLogCloudWatchLogsDestinationDict,
)
from .verified_access_log_cloud_watch_logs_destination_options import (
    VerifiedAccessLogCloudWatchLogsDestinationOptions,
    VerifiedAccessLogCloudWatchLogsDestinationOptionsDict,
)
from .verified_access_log_delivery_status import VerifiedAccessLogDeliveryStatus, VerifiedAccessLogDeliveryStatusDict
from .verified_access_log_kinesis_data_firehose_destination import (
    VerifiedAccessLogKinesisDataFirehoseDestination,
    VerifiedAccessLogKinesisDataFirehoseDestinationDict,
)
from .verified_access_log_kinesis_data_firehose_destination_options import (
    VerifiedAccessLogKinesisDataFirehoseDestinationOptions,
    VerifiedAccessLogKinesisDataFirehoseDestinationOptionsDict,
)
from .verified_access_log_options import VerifiedAccessLogOptions, VerifiedAccessLogOptionsDict
from .verified_access_log_s3_destination import VerifiedAccessLogS3Destination, VerifiedAccessLogS3DestinationDict
from .verified_access_log_s3_destination_options import (
    VerifiedAccessLogS3DestinationOptions,
    VerifiedAccessLogS3DestinationOptionsDict,
)
from .verified_access_logs import VerifiedAccessLogs, VerifiedAccessLogsDict
from .verified_access_sse_specification_request import (
    VerifiedAccessSseSpecificationRequest,
    VerifiedAccessSseSpecificationRequestDict,
)
from .verified_access_sse_specification_response import (
    VerifiedAccessSseSpecificationResponse,
    VerifiedAccessSseSpecificationResponseDict,
)
from .verified_access_trust_provider import VerifiedAccessTrustProvider, VerifiedAccessTrustProviderDict
from .verified_access_trust_provider_condensed import (
    VerifiedAccessTrustProviderCondensed,
    VerifiedAccessTrustProviderCondensedDict,
)
from .verified_access_trust_provider_condensed_amazon_elastic_compute_cloud_verified_access_trust_provider_api import (
    VerifiedAccessTrustProviderCondensedAmazonElasticComputeCloudVerifiedAccessTrustProviderApi,
    VerifiedAccessTrustProviderCondensedAmazonElasticComputeCloudVerifiedAccessTrustProviderApiDict,
)
from .vgw_telemetry import VgwTelemetry, VgwTelemetryDict
from .volume import Volume, VolumeDict
from .volume_attachment import VolumeAttachment, VolumeAttachmentDict
from .volume_detail import VolumeDetail, VolumeDetailDict
from .volume_modification import VolumeModification, VolumeModificationDict
from .volume_recycle_bin_info import VolumeRecycleBinInfo, VolumeRecycleBinInfoDict
from .volume_status_action import VolumeStatusAction, VolumeStatusActionDict
from .volume_status_attachment_status import VolumeStatusAttachmentStatus, VolumeStatusAttachmentStatusDict
from .volume_status_details import VolumeStatusDetails, VolumeStatusDetailsDict
from .volume_status_event import VolumeStatusEvent, VolumeStatusEventDict
from .volume_status_info import VolumeStatusInfo, VolumeStatusInfoDict
from .volume_status_item import VolumeStatusItem, VolumeStatusItemDict
from .vpc import Vpc, VpcDict
from .vpc_amazon_elastic_compute_cloud_vpc_api import (
    VpcAmazonElasticComputeCloudVpcApi,
    VpcAmazonElasticComputeCloudVpcApiDict,
)
from .vpc_attachment import VpcAttachment, VpcAttachmentDict
from .vpc_block_public_access_exclusion import VpcBlockPublicAccessExclusion, VpcBlockPublicAccessExclusionDict
from .vpc_block_public_access_options import VpcBlockPublicAccessOptions, VpcBlockPublicAccessOptionsDict
from .vpc_cidr_block_association import VpcCidrBlockAssociation, VpcCidrBlockAssociationDict
from .vpc_cidr_block_state import VpcCidrBlockState, VpcCidrBlockStateDict
from .vpc_classic_link import VpcClassicLink, VpcClassicLinkDict
from .vpc_encryption_control import VpcEncryptionControl, VpcEncryptionControlDict
from .vpc_encryption_control_configuration import (
    VpcEncryptionControlConfiguration,
    VpcEncryptionControlConfigurationDict,
)
from .vpc_encryption_control_exclusion import VpcEncryptionControlExclusion, VpcEncryptionControlExclusionDict
from .vpc_encryption_control_exclusions import VpcEncryptionControlExclusions, VpcEncryptionControlExclusionsDict
from .vpc_encryption_non_compliant_resource import (
    VpcEncryptionNonCompliantResource,
    VpcEncryptionNonCompliantResourceDict,
)
from .vpc_endpoint import VpcEndpoint, VpcEndpointDict
from .vpc_endpoint_association import VpcEndpointAssociation, VpcEndpointAssociationDict
from .vpc_endpoint_connection import VpcEndpointConnection, VpcEndpointConnectionDict
from .vpc_ipv6_cidr_block_association import VpcIpv6CidrBlockAssociation, VpcIpv6CidrBlockAssociationDict
from .vpc_peering_connection import VpcPeeringConnection, VpcPeeringConnectionDict
from .vpc_peering_connection_options_description import (
    VpcPeeringConnectionOptionsDescription,
    VpcPeeringConnectionOptionsDescriptionDict,
)
from .vpc_peering_connection_state_reason import VpcPeeringConnectionStateReason, VpcPeeringConnectionStateReasonDict
from .vpc_peering_connection_vpc_info import VpcPeeringConnectionVpcInfo, VpcPeeringConnectionVpcInfoDict
from .vpn_concentrator import VpnConcentrator, VpnConcentratorDict
from .vpn_connection import VpnConnection, VpnConnectionDict
from .vpn_connection_amazon_elastic_compute_cloud_vpn_connection_api import (
    VpnConnectionAmazonElasticComputeCloudVpnConnectionApi,
    VpnConnectionAmazonElasticComputeCloudVpnConnectionApiDict,
)
from .vpn_connection_device_type import VpnConnectionDeviceType, VpnConnectionDeviceTypeDict
from .vpn_connection_options import VpnConnectionOptions, VpnConnectionOptionsDict
from .vpn_connection_options_amazon_elastic_compute_cloud_vpn_connection_api import (
    VpnConnectionOptionsAmazonElasticComputeCloudVpnConnectionApi,
    VpnConnectionOptionsAmazonElasticComputeCloudVpnConnectionApiDict,
)
from .vpn_connection_options_specification import (
    VpnConnectionOptionsSpecification,
    VpnConnectionOptionsSpecificationDict,
)
from .vpn_gateway import VpnGateway, VpnGatewayDict
from .vpn_static_route import VpnStaticRoute, VpnStaticRouteDict
from .vpn_tunnel_log_options import VpnTunnelLogOptions, VpnTunnelLogOptionsDict
from .vpn_tunnel_log_options_specification import VpnTunnelLogOptionsSpecification, VpnTunnelLogOptionsSpecificationDict
from .vpn_tunnel_options_specification import VpnTunnelOptionsSpecification, VpnTunnelOptionsSpecificationDict
from .withdraw_byoip_cidr_request import WithdrawByoipCidrRequest, WithdrawByoipCidrRequestDict
from .withdraw_byoip_cidr_result import WithdrawByoipCidrResult, WithdrawByoipCidrResultDict

__all__ = [
    "enums",
    "AcceleratorCount",
    "AcceleratorCountDict",
    "AcceleratorCountRequest",
    "AcceleratorCountRequestDict",
    "AcceleratorTotalMemoryMiB",
    "AcceleratorTotalMemoryMiBDict",
    "AcceleratorTotalMemoryMiBRequest",
    "AcceleratorTotalMemoryMiBRequestDict",
    "AcceptAddressTransferRequest",
    "AcceptAddressTransferRequestDict",
    "AcceptAddressTransferResult",
    "AcceptAddressTransferResultDict",
    "AcceptCapacityReservationBillingOwnershipRequest",
    "AcceptCapacityReservationBillingOwnershipRequestDict",
    "AcceptCapacityReservationBillingOwnershipResult",
    "AcceptCapacityReservationBillingOwnershipResultDict",
    "AcceptReservedInstancesExchangeQuoteRequest",
    "AcceptReservedInstancesExchangeQuoteRequestDict",
    "AcceptReservedInstancesExchangeQuoteResult",
    "AcceptReservedInstancesExchangeQuoteResultDict",
    "AcceptTransitGatewayClientVpnAttachmentRequest",
    "AcceptTransitGatewayClientVpnAttachmentRequestDict",
    "AcceptTransitGatewayClientVpnAttachmentResult",
    "AcceptTransitGatewayClientVpnAttachmentResultDict",
    "AcceptTransitGatewayMulticastDomainAssociationsRequest",
    "AcceptTransitGatewayMulticastDomainAssociationsRequestDict",
    "AcceptTransitGatewayMulticastDomainAssociationsResult",
    "AcceptTransitGatewayMulticastDomainAssociationsResultDict",
    "AcceptTransitGatewayPeeringAttachmentRequest",
    "AcceptTransitGatewayPeeringAttachmentRequestDict",
    "AcceptTransitGatewayPeeringAttachmentResult",
    "AcceptTransitGatewayPeeringAttachmentResultDict",
    "AcceptTransitGatewayVpcAttachmentRequest",
    "AcceptTransitGatewayVpcAttachmentRequestDict",
    "AcceptTransitGatewayVpcAttachmentResult",
    "AcceptTransitGatewayVpcAttachmentResultDict",
    "AcceptVpcEndpointConnectionsRequest",
    "AcceptVpcEndpointConnectionsRequestDict",
    "AcceptVpcEndpointConnectionsResult",
    "AcceptVpcEndpointConnectionsResultDict",
    "AcceptVpcPeeringConnectionRequest",
    "AcceptVpcPeeringConnectionRequestDict",
    "AcceptVpcPeeringConnectionResult",
    "AcceptVpcPeeringConnectionResultDict",
    "AccessScopeAnalysisFinding",
    "AccessScopeAnalysisFindingDict",
    "AccessScopePath",
    "AccessScopePathDict",
    "AccessScopePathRequest",
    "AccessScopePathRequestDict",
    "AccountAttribute",
    "AccountAttributeDict",
    "AccountAttributeValue",
    "AccountAttributeValueDict",
    "AccountVpcEncryptionControl",
    "AccountVpcEncryptionControlDict",
    "AccountVpcEncryptionControlExclusions",
    "AccountVpcEncryptionControlExclusionsDict",
    "ActionAcceptAddressTransferRequest",
    "ActionAcceptAddressTransferRequestDict",
    "ActionAcceptCapacityReservationBillingOwnershipRequest",
    "ActionAcceptCapacityReservationBillingOwnershipRequestDict",
    "ActionAcceptReservedInstancesExchangeQuoteRequest",
    "ActionAcceptReservedInstancesExchangeQuoteRequestDict",
    "ActionAcceptTransitGatewayClientVpnAttachmentRequest",
    "ActionAcceptTransitGatewayClientVpnAttachmentRequestDict",
    "ActionAcceptTransitGatewayMulticastDomainAssociationsRequest",
    "ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict",
    "ActionAcceptTransitGatewayPeeringAttachmentRequest",
    "ActionAcceptTransitGatewayPeeringAttachmentRequestDict",
    "ActionAcceptTransitGatewayVpcAttachmentRequest",
    "ActionAcceptTransitGatewayVpcAttachmentRequestDict",
    "ActionAcceptVpcEndpointConnectionsRequest",
    "ActionAcceptVpcEndpointConnectionsRequestDict",
    "ActionAcceptVpcPeeringConnectionRequest",
    "ActionAcceptVpcPeeringConnectionRequestDict",
    "ActionAdvertiseByoipCidrRequest",
    "ActionAdvertiseByoipCidrRequestDict",
    "ActionAllocateAddressRequest",
    "ActionAllocateAddressRequestDict",
    "ActionAllocateHostsRequest",
    "ActionAllocateHostsRequestDict",
    "ActionAllocateIpamPoolCidrRequest",
    "ActionAllocateIpamPoolCidrRequestDict",
    "ActionApplySecurityGroupsToClientVpnTargetNetworkRequest",
    "ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict",
    "ActionAssignIpv6AddressesRequest",
    "ActionAssignIpv6AddressesRequestDict",
    "ActionAssignPrivateIpAddressesRequest",
    "ActionAssignPrivateIpAddressesRequestDict",
    "ActionAssignPrivateNatGatewayAddressRequest",
    "ActionAssignPrivateNatGatewayAddressRequestDict",
    "ActionAssociateAddressRequest",
    "ActionAssociateAddressRequestDict",
    "ActionAssociateApplicationStatusCheckRequest",
    "ActionAssociateApplicationStatusCheckRequestDict",
    "ActionAssociateCapacityReservationBillingOwnerRequest",
    "ActionAssociateCapacityReservationBillingOwnerRequestDict",
    "ActionAssociateClientVpnTargetNetworkRequest",
    "ActionAssociateClientVpnTargetNetworkRequestDict",
    "ActionAssociateDhcpOptionsRequest",
    "ActionAssociateDhcpOptionsRequestDict",
    "ActionAssociateEnclaveCertificateIamRoleRequest",
    "ActionAssociateEnclaveCertificateIamRoleRequestDict",
    "ActionAssociateIamInstanceProfileRequest",
    "ActionAssociateIamInstanceProfileRequestDict",
    "ActionAssociateInstanceEventWindowRequest",
    "ActionAssociateInstanceEventWindowRequestDict",
    "ActionAssociateIpamByoasnRequest",
    "ActionAssociateIpamByoasnRequestDict",
    "ActionAssociateIpamResourceDiscoveryRequest",
    "ActionAssociateIpamResourceDiscoveryRequestDict",
    "ActionAssociateNatGatewayAddressRequest",
    "ActionAssociateNatGatewayAddressRequestDict",
    "ActionAssociateRouteServerRequest",
    "ActionAssociateRouteServerRequestDict",
    "ActionAssociateRouteTableRequest",
    "ActionAssociateRouteTableRequestDict",
    "ActionAssociateSecurityGroupVpcRequest",
    "ActionAssociateSecurityGroupVpcRequestDict",
    "ActionAssociateSubnetCidrBlockRequest",
    "ActionAssociateSubnetCidrBlockRequestDict",
    "ActionAssociateTransitGatewayMulticastDomainRequest",
    "ActionAssociateTransitGatewayMulticastDomainRequestDict",
    "ActionAssociateTransitGatewayPolicyTableRequest",
    "ActionAssociateTransitGatewayPolicyTableRequestDict",
    "ActionAssociateTransitGatewayRouteTableRequest",
    "ActionAssociateTransitGatewayRouteTableRequestDict",
    "ActionAssociateTrunkInterfaceRequest",
    "ActionAssociateTrunkInterfaceRequestDict",
    "ActionAssociateVpcCidrBlockRequest",
    "ActionAssociateVpcCidrBlockRequestDict",
    "ActionAttachClassicLinkVpcRequest",
    "ActionAttachClassicLinkVpcRequestDict",
    "ActionAttachImageWatermarkRequest",
    "ActionAttachImageWatermarkRequestDict",
    "ActionAttachInternetGatewayRequest",
    "ActionAttachInternetGatewayRequestDict",
    "ActionAttachNetworkInterfaceRequest",
    "ActionAttachNetworkInterfaceRequestDict",
    "ActionAttachVerifiedAccessTrustProviderRequest",
    "ActionAttachVerifiedAccessTrustProviderRequestDict",
    "ActionAttachVolumeRequest",
    "ActionAttachVolumeRequestDict",
    "ActionAttachVpnGatewayRequest",
    "ActionAttachVpnGatewayRequestDict",
    "ActionAuthorizeClientVpnIngressRequest",
    "ActionAuthorizeClientVpnIngressRequestDict",
    "ActionAuthorizeSecurityGroupEgressRequest",
    "ActionAuthorizeSecurityGroupEgressRequestDict",
    "ActionAuthorizeSecurityGroupIngressRequest",
    "ActionAuthorizeSecurityGroupIngressRequestDict",
    "ActionBatchModifyIpamRoutingPolicyRegistrationsRequest",
    "ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict",
    "ActionBundleInstanceRequest",
    "ActionBundleInstanceRequestDict",
    "ActionCancelBundleTaskRequest",
    "ActionCancelBundleTaskRequestDict",
    "ActionCancelCapacityReservationFleetsRequest",
    "ActionCancelCapacityReservationFleetsRequestDict",
    "ActionCancelCapacityReservationRequest",
    "ActionCancelCapacityReservationRequestDict",
    "ActionCancelConversionTaskRequest",
    "ActionCancelConversionTaskRequestDict",
    "ActionCancelDeclarativePoliciesReportRequest",
    "ActionCancelDeclarativePoliciesReportRequestDict",
    "ActionCancelExportTaskRequest",
    "ActionCancelExportTaskRequestDict",
    "ActionCancelImageLaunchPermissionRequest",
    "ActionCancelImageLaunchPermissionRequestDict",
    "ActionCancelImportTaskRequest",
    "ActionCancelImportTaskRequestDict",
    "ActionCancelReservedInstancesListingRequest",
    "ActionCancelReservedInstancesListingRequestDict",
    "ActionCancelSpotFleetRequestsRequest",
    "ActionCancelSpotFleetRequestsRequestDict",
    "ActionCancelSpotInstanceRequestsRequest",
    "ActionCancelSpotInstanceRequestsRequestDict",
    "ActionConfirmProductInstanceRequest",
    "ActionConfirmProductInstanceRequestDict",
    "ActionCopyFpgaImageRequest",
    "ActionCopyFpgaImageRequestDict",
    "ActionCopyImageRequest",
    "ActionCopyImageRequestDict",
    "ActionCopySnapshotRequest",
    "ActionCopySnapshotRequestDict",
    "ActionCopyVolumesRequest",
    "ActionCopyVolumesRequestDict",
    "ActionCreateApplicationStatusCheckRequest",
    "ActionCreateApplicationStatusCheckRequestDict",
    "ActionCreateCapacityManagerDataExportRequest",
    "ActionCreateCapacityManagerDataExportRequestDict",
    "ActionCreateCapacityReservationBySplittingRequest",
    "ActionCreateCapacityReservationBySplittingRequestDict",
    "ActionCreateCapacityReservationCancellationQuoteRequest",
    "ActionCreateCapacityReservationCancellationQuoteRequestDict",
    "ActionCreateCapacityReservationDateChangeQuoteRequest",
    "ActionCreateCapacityReservationDateChangeQuoteRequestDict",
    "ActionCreateCapacityReservationFleetRequest",
    "ActionCreateCapacityReservationFleetRequestDict",
    "ActionCreateCapacityReservationRequest",
    "ActionCreateCapacityReservationRequestDict",
    "ActionCreateCarrierGatewayRequest",
    "ActionCreateCarrierGatewayRequestDict",
    "ActionCreateClientVpnEndpointRequest",
    "ActionCreateClientVpnEndpointRequestDict",
    "ActionCreateClientVpnRouteRequest",
    "ActionCreateClientVpnRouteRequestDict",
    "ActionCreateCoipCidrRequest",
    "ActionCreateCoipCidrRequestDict",
    "ActionCreateCoipPoolRequest",
    "ActionCreateCoipPoolRequestDict",
    "ActionCreateCustomerGatewayRequest",
    "ActionCreateCustomerGatewayRequestDict",
    "ActionCreateDefaultSubnetRequest",
    "ActionCreateDefaultSubnetRequestDict",
    "ActionCreateDefaultVpcRequest",
    "ActionCreateDefaultVpcRequestDict",
    "ActionCreateDelegateMacVolumeOwnershipTaskRequest",
    "ActionCreateDelegateMacVolumeOwnershipTaskRequestDict",
    "ActionCreateDhcpOptionsRequest",
    "ActionCreateDhcpOptionsRequestDict",
    "ActionCreateEgressOnlyInternetGatewayRequest",
    "ActionCreateEgressOnlyInternetGatewayRequestDict",
    "ActionCreateFleetRequest",
    "ActionCreateFleetRequestDict",
    "ActionCreateFlowLogsRequest",
    "ActionCreateFlowLogsRequestDict",
    "ActionCreateFpgaImageRequest",
    "ActionCreateFpgaImageRequestDict",
    "ActionCreateImageRequest",
    "ActionCreateImageRequestDict",
    "ActionCreateImageUsageReportRequest",
    "ActionCreateImageUsageReportRequestDict",
    "ActionCreateInstanceConnectEndpointRequest",
    "ActionCreateInstanceConnectEndpointRequestDict",
    "ActionCreateInstanceEventWindowRequest",
    "ActionCreateInstanceEventWindowRequestDict",
    "ActionCreateInstanceExportTaskRequest",
    "ActionCreateInstanceExportTaskRequestDict",
    "ActionCreateInternetGatewayRequest",
    "ActionCreateInternetGatewayRequestDict",
    "ActionCreateInterruptibleCapacityReservationAllocationRequest",
    "ActionCreateInterruptibleCapacityReservationAllocationRequestDict",
    "ActionCreateIpamExternalResourceVerificationTokenRequest",
    "ActionCreateIpamExternalResourceVerificationTokenRequestDict",
    "ActionCreateIpamInternetRegistryAssociationRequest",
    "ActionCreateIpamInternetRegistryAssociationRequestDict",
    "ActionCreateIpamPolicyRequest",
    "ActionCreateIpamPolicyRequestDict",
    "ActionCreateIpamPoolRequest",
    "ActionCreateIpamPoolRequestDict",
    "ActionCreateIpamPrefixListResolverRequest",
    "ActionCreateIpamPrefixListResolverRequestDict",
    "ActionCreateIpamPrefixListResolverTargetRequest",
    "ActionCreateIpamPrefixListResolverTargetRequestDict",
    "ActionCreateIpamRequest",
    "ActionCreateIpamRequestDict",
    "ActionCreateIpamResourceDiscoveryRequest",
    "ActionCreateIpamResourceDiscoveryRequestDict",
    "ActionCreateIpamRoutingPolicyRegistrationRequest",
    "ActionCreateIpamRoutingPolicyRegistrationRequestDict",
    "ActionCreateIpamScopeRequest",
    "ActionCreateIpamScopeRequestDict",
    "ActionCreateKeyPairRequest",
    "ActionCreateKeyPairRequestDict",
    "ActionCreateLaunchTemplateRequest",
    "ActionCreateLaunchTemplateRequestDict",
    "ActionCreateLaunchTemplateVersionRequest",
    "ActionCreateLaunchTemplateVersionRequestDict",
    "ActionCreateLocalGatewayRouteRequest",
    "ActionCreateLocalGatewayRouteRequestDict",
    "ActionCreateLocalGatewayRouteTableRequest",
    "ActionCreateLocalGatewayRouteTableRequestDict",
    "ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest",
    "ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict",
    "ActionCreateLocalGatewayRouteTableVpcAssociationRequest",
    "ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict",
    "ActionCreateLocalGatewayVirtualInterfaceGroupRequest",
    "ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict",
    "ActionCreateLocalGatewayVirtualInterfaceRequest",
    "ActionCreateLocalGatewayVirtualInterfaceRequestDict",
    "ActionCreateMacSystemIntegrityProtectionModificationTaskRequest",
    "ActionCreateMacSystemIntegrityProtectionModificationTaskRequestDict",
    "ActionCreateManagedPrefixListRequest",
    "ActionCreateManagedPrefixListRequestDict",
    "ActionCreateNatGatewayRequest",
    "ActionCreateNatGatewayRequestDict",
    "ActionCreateNetworkAclEntryRequest",
    "ActionCreateNetworkAclEntryRequestDict",
    "ActionCreateNetworkAclRequest",
    "ActionCreateNetworkAclRequestDict",
    "ActionCreateNetworkInsightsAccessScopeRequest",
    "ActionCreateNetworkInsightsAccessScopeRequestDict",
    "ActionCreateNetworkInsightsPathRequest",
    "ActionCreateNetworkInsightsPathRequestDict",
    "ActionCreateNetworkInterfacePermissionRequest",
    "ActionCreateNetworkInterfacePermissionRequestDict",
    "ActionCreateNetworkInterfaceRequest",
    "ActionCreateNetworkInterfaceRequestDict",
    "ActionCreatePlacementGroupRequest",
    "ActionCreatePlacementGroupRequestDict",
    "ActionCreatePublicIpv4PoolRequest",
    "ActionCreatePublicIpv4PoolRequestDict",
    "ActionCreateReplaceRootVolumeTaskRequest",
    "ActionCreateReplaceRootVolumeTaskRequestDict",
    "ActionCreateReservedInstancesListingRequest",
    "ActionCreateReservedInstancesListingRequestDict",
    "ActionCreateRestoreImageTaskRequest",
    "ActionCreateRestoreImageTaskRequestDict",
    "ActionCreateRouteRequest",
    "ActionCreateRouteRequestDict",
    "ActionCreateRouteServerEndpointRequest",
    "ActionCreateRouteServerEndpointRequestDict",
    "ActionCreateRouteServerPeerRequest",
    "ActionCreateRouteServerPeerRequestDict",
    "ActionCreateRouteServerRequest",
    "ActionCreateRouteServerRequestDict",
    "ActionCreateRouteTableRequest",
    "ActionCreateRouteTableRequestDict",
    "ActionCreateSecondaryNetworkRequest",
    "ActionCreateSecondaryNetworkRequestDict",
    "ActionCreateSecondarySubnetRequest",
    "ActionCreateSecondarySubnetRequestDict",
    "ActionCreateSecurityGroupRequest",
    "ActionCreateSecurityGroupRequestDict",
    "ActionCreateSnapshotRequest",
    "ActionCreateSnapshotRequestDict",
    "ActionCreateSnapshotsRequest",
    "ActionCreateSnapshotsRequestDict",
    "ActionCreateSpotDatafeedSubscriptionRequest",
    "ActionCreateSpotDatafeedSubscriptionRequestDict",
    "ActionCreateStoreImageTaskRequest",
    "ActionCreateStoreImageTaskRequestDict",
    "ActionCreateSubnetCidrReservationRequest",
    "ActionCreateSubnetCidrReservationRequestDict",
    "ActionCreateSubnetRequest",
    "ActionCreateSubnetRequestDict",
    "ActionCreateTagsRequest",
    "ActionCreateTagsRequestDict",
    "ActionCreateTrafficMirrorFilterRequest",
    "ActionCreateTrafficMirrorFilterRequestDict",
    "ActionCreateTrafficMirrorFilterRuleRequest",
    "ActionCreateTrafficMirrorFilterRuleRequestDict",
    "ActionCreateTrafficMirrorSessionRequest",
    "ActionCreateTrafficMirrorSessionRequestDict",
    "ActionCreateTrafficMirrorTargetRequest",
    "ActionCreateTrafficMirrorTargetRequestDict",
    "ActionCreateTransitGatewayConnectPeerRequest",
    "ActionCreateTransitGatewayConnectPeerRequestDict",
    "ActionCreateTransitGatewayConnectRequest",
    "ActionCreateTransitGatewayConnectRequestDict",
    "ActionCreateTransitGatewayMeteringPolicyEntryRequest",
    "ActionCreateTransitGatewayMeteringPolicyEntryRequestDict",
    "ActionCreateTransitGatewayMeteringPolicyRequest",
    "ActionCreateTransitGatewayMeteringPolicyRequestDict",
    "ActionCreateTransitGatewayMulticastDomainRequest",
    "ActionCreateTransitGatewayMulticastDomainRequestDict",
    "ActionCreateTransitGatewayPeeringAttachmentRequest",
    "ActionCreateTransitGatewayPeeringAttachmentRequestDict",
    "ActionCreateTransitGatewayPolicyTableEntryRequest",
    "ActionCreateTransitGatewayPolicyTableEntryRequestDict",
    "ActionCreateTransitGatewayPolicyTableRequest",
    "ActionCreateTransitGatewayPolicyTableRequestDict",
    "ActionCreateTransitGatewayPrefixListReferenceRequest",
    "ActionCreateTransitGatewayPrefixListReferenceRequestDict",
    "ActionCreateTransitGatewayRequest",
    "ActionCreateTransitGatewayRequestDict",
    "ActionCreateTransitGatewayRouteRequest",
    "ActionCreateTransitGatewayRouteRequestDict",
    "ActionCreateTransitGatewayRouteTableAnnouncementRequest",
    "ActionCreateTransitGatewayRouteTableAnnouncementRequestDict",
    "ActionCreateTransitGatewayRouteTableRequest",
    "ActionCreateTransitGatewayRouteTableRequestDict",
    "ActionCreateTransitGatewayVpcAttachmentRequest",
    "ActionCreateTransitGatewayVpcAttachmentRequestDict",
    "ActionCreateVerifiedAccessEndpointRequest",
    "ActionCreateVerifiedAccessEndpointRequestDict",
    "ActionCreateVerifiedAccessGroupRequest",
    "ActionCreateVerifiedAccessGroupRequestDict",
    "ActionCreateVerifiedAccessInstanceRequest",
    "ActionCreateVerifiedAccessInstanceRequestDict",
    "ActionCreateVerifiedAccessTrustProviderRequest",
    "ActionCreateVerifiedAccessTrustProviderRequestDict",
    "ActionCreateVolumeRequest",
    "ActionCreateVolumeRequestDict",
    "ActionCreateVpcBlockPublicAccessExclusionRequest",
    "ActionCreateVpcBlockPublicAccessExclusionRequestDict",
    "ActionCreateVpcEncryptionControlRequest",
    "ActionCreateVpcEncryptionControlRequestDict",
    "ActionCreateVpcEndpointConnectionNotificationRequest",
    "ActionCreateVpcEndpointConnectionNotificationRequestDict",
    "ActionCreateVpcEndpointRequest",
    "ActionCreateVpcEndpointRequestDict",
    "ActionCreateVpcEndpointServiceConfigurationRequest",
    "ActionCreateVpcEndpointServiceConfigurationRequestDict",
    "ActionCreateVpcPeeringConnectionRequest",
    "ActionCreateVpcPeeringConnectionRequestDict",
    "ActionCreateVpcRequest",
    "ActionCreateVpcRequestDict",
    "ActionCreateVpnConcentratorRequest",
    "ActionCreateVpnConcentratorRequestDict",
    "ActionCreateVpnConnectionRequest",
    "ActionCreateVpnConnectionRequestDict",
    "ActionCreateVpnConnectionRouteRequest",
    "ActionCreateVpnConnectionRouteRequestDict",
    "ActionCreateVpnGatewayRequest",
    "ActionCreateVpnGatewayRequestDict",
    "ActionDeleteApplicationStatusCheckRequest",
    "ActionDeleteApplicationStatusCheckRequestDict",
    "ActionDeleteCapacityManagerDataExportRequest",
    "ActionDeleteCapacityManagerDataExportRequestDict",
    "ActionDeleteCarrierGatewayRequest",
    "ActionDeleteCarrierGatewayRequestDict",
    "ActionDeleteClientVpnEndpointAuthorizationPolicyRequest",
    "ActionDeleteClientVpnEndpointAuthorizationPolicyRequestDict",
    "ActionDeleteClientVpnEndpointRequest",
    "ActionDeleteClientVpnEndpointRequestDict",
    "ActionDeleteClientVpnRouteRequest",
    "ActionDeleteClientVpnRouteRequestDict",
    "ActionDeleteCoipCidrRequest",
    "ActionDeleteCoipCidrRequestDict",
    "ActionDeleteCoipPoolRequest",
    "ActionDeleteCoipPoolRequestDict",
    "ActionDeleteCustomerGatewayRequest",
    "ActionDeleteCustomerGatewayRequestDict",
    "ActionDeleteDhcpOptionsRequest",
    "ActionDeleteDhcpOptionsRequestDict",
    "ActionDeleteEgressOnlyInternetGatewayRequest",
    "ActionDeleteEgressOnlyInternetGatewayRequestDict",
    "ActionDeleteFleetsRequest",
    "ActionDeleteFleetsRequestDict",
    "ActionDeleteFlowLogsRequest",
    "ActionDeleteFlowLogsRequestDict",
    "ActionDeleteFpgaImageRequest",
    "ActionDeleteFpgaImageRequestDict",
    "ActionDeleteImageUsageReportRequest",
    "ActionDeleteImageUsageReportRequestDict",
    "ActionDeleteInstanceConnectEndpointRequest",
    "ActionDeleteInstanceConnectEndpointRequestDict",
    "ActionDeleteInstanceEventWindowRequest",
    "ActionDeleteInstanceEventWindowRequestDict",
    "ActionDeleteInternetGatewayRequest",
    "ActionDeleteInternetGatewayRequestDict",
    "ActionDeleteIpamExternalResourceVerificationTokenRequest",
    "ActionDeleteIpamExternalResourceVerificationTokenRequestDict",
    "ActionDeleteIpamInternetRegistryAssociationRequest",
    "ActionDeleteIpamInternetRegistryAssociationRequestDict",
    "ActionDeleteIpamPolicyRequest",
    "ActionDeleteIpamPolicyRequestDict",
    "ActionDeleteIpamPoolRequest",
    "ActionDeleteIpamPoolRequestDict",
    "ActionDeleteIpamPrefixListResolverRequest",
    "ActionDeleteIpamPrefixListResolverRequestDict",
    "ActionDeleteIpamPrefixListResolverTargetRequest",
    "ActionDeleteIpamPrefixListResolverTargetRequestDict",
    "ActionDeleteIpamRequest",
    "ActionDeleteIpamRequestDict",
    "ActionDeleteIpamResourceDiscoveryRequest",
    "ActionDeleteIpamResourceDiscoveryRequestDict",
    "ActionDeleteIpamRoutingPolicyRegistrationRequest",
    "ActionDeleteIpamRoutingPolicyRegistrationRequestDict",
    "ActionDeleteIpamScopeRequest",
    "ActionDeleteIpamScopeRequestDict",
    "ActionDeleteKeyPairRequest",
    "ActionDeleteKeyPairRequestDict",
    "ActionDeleteLaunchTemplateRequest",
    "ActionDeleteLaunchTemplateRequestDict",
    "ActionDeleteLaunchTemplateVersionsRequest",
    "ActionDeleteLaunchTemplateVersionsRequestDict",
    "ActionDeleteLocalGatewayRouteRequest",
    "ActionDeleteLocalGatewayRouteRequestDict",
    "ActionDeleteLocalGatewayRouteTableRequest",
    "ActionDeleteLocalGatewayRouteTableRequestDict",
    "ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest",
    "ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict",
    "ActionDeleteLocalGatewayRouteTableVpcAssociationRequest",
    "ActionDeleteLocalGatewayRouteTableVpcAssociationRequestDict",
    "ActionDeleteLocalGatewayVirtualInterfaceGroupRequest",
    "ActionDeleteLocalGatewayVirtualInterfaceGroupRequestDict",
    "ActionDeleteLocalGatewayVirtualInterfaceRequest",
    "ActionDeleteLocalGatewayVirtualInterfaceRequestDict",
    "ActionDeleteManagedPrefixListRequest",
    "ActionDeleteManagedPrefixListRequestDict",
    "ActionDeleteNatGatewayRequest",
    "ActionDeleteNatGatewayRequestDict",
    "ActionDeleteNetworkAclEntryRequest",
    "ActionDeleteNetworkAclEntryRequestDict",
    "ActionDeleteNetworkAclRequest",
    "ActionDeleteNetworkAclRequestDict",
    "ActionDeleteNetworkInsightsAccessScopeAnalysisRequest",
    "ActionDeleteNetworkInsightsAccessScopeAnalysisRequestDict",
    "ActionDeleteNetworkInsightsAccessScopeRequest",
    "ActionDeleteNetworkInsightsAccessScopeRequestDict",
    "ActionDeleteNetworkInsightsAnalysisRequest",
    "ActionDeleteNetworkInsightsAnalysisRequestDict",
    "ActionDeleteNetworkInsightsPathRequest",
    "ActionDeleteNetworkInsightsPathRequestDict",
    "ActionDeleteNetworkInterfacePermissionRequest",
    "ActionDeleteNetworkInterfacePermissionRequestDict",
    "ActionDeleteNetworkInterfaceRequest",
    "ActionDeleteNetworkInterfaceRequestDict",
    "ActionDeletePlacementGroupRequest",
    "ActionDeletePlacementGroupRequestDict",
    "ActionDeletePublicIpv4PoolRequest",
    "ActionDeletePublicIpv4PoolRequestDict",
    "ActionDeleteQueuedReservedInstancesRequest",
    "ActionDeleteQueuedReservedInstancesRequestDict",
    "ActionDeleteRouteRequest",
    "ActionDeleteRouteRequestDict",
    "ActionDeleteRouteServerEndpointRequest",
    "ActionDeleteRouteServerEndpointRequestDict",
    "ActionDeleteRouteServerPeerRequest",
    "ActionDeleteRouteServerPeerRequestDict",
    "ActionDeleteRouteServerRequest",
    "ActionDeleteRouteServerRequestDict",
    "ActionDeleteRouteTableRequest",
    "ActionDeleteRouteTableRequestDict",
    "ActionDeleteSecondaryNetworkRequest",
    "ActionDeleteSecondaryNetworkRequestDict",
    "ActionDeleteSecondarySubnetRequest",
    "ActionDeleteSecondarySubnetRequestDict",
    "ActionDeleteSecurityGroupRequest",
    "ActionDeleteSecurityGroupRequestDict",
    "ActionDeleteSnapshotRequest",
    "ActionDeleteSnapshotRequestDict",
    "ActionDeleteSpotDatafeedSubscriptionRequest",
    "ActionDeleteSpotDatafeedSubscriptionRequestDict",
    "ActionDeleteSubnetCidrReservationRequest",
    "ActionDeleteSubnetCidrReservationRequestDict",
    "ActionDeleteSubnetRequest",
    "ActionDeleteSubnetRequestDict",
    "ActionDeleteTagsRequest",
    "ActionDeleteTagsRequestDict",
    "ActionDeleteTrafficMirrorFilterRequest",
    "ActionDeleteTrafficMirrorFilterRequestDict",
    "ActionDeleteTrafficMirrorFilterRuleRequest",
    "ActionDeleteTrafficMirrorFilterRuleRequestDict",
    "ActionDeleteTrafficMirrorSessionRequest",
    "ActionDeleteTrafficMirrorSessionRequestDict",
    "ActionDeleteTrafficMirrorTargetRequest",
    "ActionDeleteTrafficMirrorTargetRequestDict",
    "ActionDeleteTransitGatewayClientVpnAttachmentRequest",
    "ActionDeleteTransitGatewayClientVpnAttachmentRequestDict",
    "ActionDeleteTransitGatewayConnectPeerRequest",
    "ActionDeleteTransitGatewayConnectPeerRequestDict",
    "ActionDeleteTransitGatewayConnectRequest",
    "ActionDeleteTransitGatewayConnectRequestDict",
    "ActionDeleteTransitGatewayMeteringPolicyEntryRequest",
    "ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict",
    "ActionDeleteTransitGatewayMeteringPolicyRequest",
    "ActionDeleteTransitGatewayMeteringPolicyRequestDict",
    "ActionDeleteTransitGatewayMulticastDomainRequest",
    "ActionDeleteTransitGatewayMulticastDomainRequestDict",
    "ActionDeleteTransitGatewayPeeringAttachmentRequest",
    "ActionDeleteTransitGatewayPeeringAttachmentRequestDict",
    "ActionDeleteTransitGatewayPolicyTableEntryRequest",
    "ActionDeleteTransitGatewayPolicyTableEntryRequestDict",
    "ActionDeleteTransitGatewayPolicyTableRequest",
    "ActionDeleteTransitGatewayPolicyTableRequestDict",
    "ActionDeleteTransitGatewayPrefixListReferenceRequest",
    "ActionDeleteTransitGatewayPrefixListReferenceRequestDict",
    "ActionDeleteTransitGatewayRequest",
    "ActionDeleteTransitGatewayRequestDict",
    "ActionDeleteTransitGatewayRouteRequest",
    "ActionDeleteTransitGatewayRouteRequestDict",
    "ActionDeleteTransitGatewayRouteTableAnnouncementRequest",
    "ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict",
    "ActionDeleteTransitGatewayRouteTableRequest",
    "ActionDeleteTransitGatewayRouteTableRequestDict",
    "ActionDeleteTransitGatewayVpcAttachmentRequest",
    "ActionDeleteTransitGatewayVpcAttachmentRequestDict",
    "ActionDeleteVerifiedAccessEndpointRequest",
    "ActionDeleteVerifiedAccessEndpointRequestDict",
    "ActionDeleteVerifiedAccessGroupRequest",
    "ActionDeleteVerifiedAccessGroupRequestDict",
    "ActionDeleteVerifiedAccessInstanceRequest",
    "ActionDeleteVerifiedAccessInstanceRequestDict",
    "ActionDeleteVerifiedAccessTrustProviderRequest",
    "ActionDeleteVerifiedAccessTrustProviderRequestDict",
    "ActionDeleteVolumeRequest",
    "ActionDeleteVolumeRequestDict",
    "ActionDeleteVpcBlockPublicAccessExclusionRequest",
    "ActionDeleteVpcBlockPublicAccessExclusionRequestDict",
    "ActionDeleteVpcEncryptionControlRequest",
    "ActionDeleteVpcEncryptionControlRequestDict",
    "ActionDeleteVpcEndpointConnectionNotificationsRequest",
    "ActionDeleteVpcEndpointConnectionNotificationsRequestDict",
    "ActionDeleteVpcEndpointServiceConfigurationsRequest",
    "ActionDeleteVpcEndpointServiceConfigurationsRequestDict",
    "ActionDeleteVpcEndpointsRequest",
    "ActionDeleteVpcEndpointsRequestDict",
    "ActionDeleteVpcPeeringConnectionRequest",
    "ActionDeleteVpcPeeringConnectionRequestDict",
    "ActionDeleteVpcRequest",
    "ActionDeleteVpcRequestDict",
    "ActionDeleteVpnConcentratorRequest",
    "ActionDeleteVpnConcentratorRequestDict",
    "ActionDeleteVpnConnectionRequest",
    "ActionDeleteVpnConnectionRequestDict",
    "ActionDeleteVpnConnectionRouteRequest",
    "ActionDeleteVpnConnectionRouteRequestDict",
    "ActionDeleteVpnGatewayRequest",
    "ActionDeleteVpnGatewayRequestDict",
    "ActionDeprovisionByoipCidrRequest",
    "ActionDeprovisionByoipCidrRequestDict",
    "ActionDeprovisionIpamByoasnRequest",
    "ActionDeprovisionIpamByoasnRequestDict",
    "ActionDeprovisionIpamPoolCidrRequest",
    "ActionDeprovisionIpamPoolCidrRequestDict",
    "ActionDeprovisionPublicIpv4PoolCidrRequest",
    "ActionDeprovisionPublicIpv4PoolCidrRequestDict",
    "ActionDeregisterImageRequest",
    "ActionDeregisterImageRequestDict",
    "ActionDeregisterInstanceEventNotificationAttributesRequest",
    "ActionDeregisterInstanceEventNotificationAttributesRequestDict",
    "ActionDeregisterTransitGatewayMulticastGroupMembersRequest",
    "ActionDeregisterTransitGatewayMulticastGroupMembersRequestDict",
    "ActionDeregisterTransitGatewayMulticastGroupSourcesRequest",
    "ActionDeregisterTransitGatewayMulticastGroupSourcesRequestDict",
    "ActionDescribeAccountAttributesRequest",
    "ActionDescribeAccountAttributesRequestDict",
    "ActionDescribeAccountVpcEncryptionControlRequest",
    "ActionDescribeAccountVpcEncryptionControlRequestDict",
    "ActionDescribeAddressTransfersRequest",
    "ActionDescribeAddressTransfersRequestDict",
    "ActionDescribeAddressesAttributeRequest",
    "ActionDescribeAddressesAttributeRequestDict",
    "ActionDescribeAddressesRequest",
    "ActionDescribeAddressesRequestDict",
    "ActionDescribeAggregateIdFormatRequest",
    "ActionDescribeAggregateIdFormatRequestDict",
    "ActionDescribeApplicationStatusCheckAssociationsRequest",
    "ActionDescribeApplicationStatusCheckAssociationsRequestDict",
    "ActionDescribeApplicationStatusChecksRequest",
    "ActionDescribeApplicationStatusChecksRequestDict",
    "ActionDescribeApplicationStatusRequest",
    "ActionDescribeApplicationStatusRequestDict",
    "ActionDescribeAvailabilityZonesRequest",
    "ActionDescribeAvailabilityZonesRequestDict",
    "ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequest",
    "ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict",
    "ActionDescribeBundleTasksRequest",
    "ActionDescribeBundleTasksRequestDict",
    "ActionDescribeByoipCidrsRequest",
    "ActionDescribeByoipCidrsRequestDict",
    "ActionDescribeCapacityBlockExtensionHistoryRequest",
    "ActionDescribeCapacityBlockExtensionHistoryRequestDict",
    "ActionDescribeCapacityBlockExtensionOfferingsRequest",
    "ActionDescribeCapacityBlockExtensionOfferingsRequestDict",
    "ActionDescribeCapacityBlockOfferingsRequest",
    "ActionDescribeCapacityBlockOfferingsRequestDict",
    "ActionDescribeCapacityBlockStatusRequest",
    "ActionDescribeCapacityBlockStatusRequestDict",
    "ActionDescribeCapacityBlocksRequest",
    "ActionDescribeCapacityBlocksRequestDict",
    "ActionDescribeCapacityManagerDataExportsRequest",
    "ActionDescribeCapacityManagerDataExportsRequestDict",
    "ActionDescribeCapacityReservationBillingRequestsRequest",
    "ActionDescribeCapacityReservationBillingRequestsRequestDict",
    "ActionDescribeCapacityReservationCancellationQuotesRequest",
    "ActionDescribeCapacityReservationCancellationQuotesRequestDict",
    "ActionDescribeCapacityReservationDateChangeQuotesRequest",
    "ActionDescribeCapacityReservationDateChangeQuotesRequestDict",
    "ActionDescribeCapacityReservationFleetsRequest",
    "ActionDescribeCapacityReservationFleetsRequestDict",
    "ActionDescribeCapacityReservationTopologyRequest",
    "ActionDescribeCapacityReservationTopologyRequestDict",
    "ActionDescribeCapacityReservationsRequest",
    "ActionDescribeCapacityReservationsRequestDict",
    "ActionDescribeCarrierGatewaysRequest",
    "ActionDescribeCarrierGatewaysRequestDict",
    "ActionDescribeClassicLinkInstancesRequest",
    "ActionDescribeClassicLinkInstancesRequestDict",
    "ActionDescribeClientVpnAuthorizationRulesRequest",
    "ActionDescribeClientVpnAuthorizationRulesRequestDict",
    "ActionDescribeClientVpnConnectionsRequest",
    "ActionDescribeClientVpnConnectionsRequestDict",
    "ActionDescribeClientVpnEndpointsRequest",
    "ActionDescribeClientVpnEndpointsRequestDict",
    "ActionDescribeClientVpnRoutesRequest",
    "ActionDescribeClientVpnRoutesRequestDict",
    "ActionDescribeClientVpnTargetNetworksRequest",
    "ActionDescribeClientVpnTargetNetworksRequestDict",
    "ActionDescribeCoipPoolsRequest",
    "ActionDescribeCoipPoolsRequestDict",
    "ActionDescribeConversionTasksRequest",
    "ActionDescribeConversionTasksRequestDict",
    "ActionDescribeCustomerGatewaysRequest",
    "ActionDescribeCustomerGatewaysRequestDict",
    "ActionDescribeDeclarativePoliciesReportsRequest",
    "ActionDescribeDeclarativePoliciesReportsRequestDict",
    "ActionDescribeDhcpOptionsRequest",
    "ActionDescribeDhcpOptionsRequestDict",
    "ActionDescribeEgressOnlyInternetGatewaysRequest",
    "ActionDescribeEgressOnlyInternetGatewaysRequestDict",
    "ActionDescribeElasticGpusRequest",
    "ActionDescribeElasticGpusRequestDict",
    "ActionDescribeExportImageTasksRequest",
    "ActionDescribeExportImageTasksRequestDict",
    "ActionDescribeExportTasksRequest",
    "ActionDescribeExportTasksRequestDict",
    "ActionDescribeFastLaunchImagesRequest",
    "ActionDescribeFastLaunchImagesRequestDict",
    "ActionDescribeFastSnapshotRestoresRequest",
    "ActionDescribeFastSnapshotRestoresRequestDict",
    "ActionDescribeFleetHistoryRequest",
    "ActionDescribeFleetHistoryRequestDict",
    "ActionDescribeFleetInstancesRequest",
    "ActionDescribeFleetInstancesRequestDict",
    "ActionDescribeFleetsRequest",
    "ActionDescribeFleetsRequestDict",
    "ActionDescribeFlowLogsRequest",
    "ActionDescribeFlowLogsRequestDict",
    "ActionDescribeFpgaImageAttributeRequest",
    "ActionDescribeFpgaImageAttributeRequestDict",
    "ActionDescribeFpgaImagesRequest",
    "ActionDescribeFpgaImagesRequestDict",
    "ActionDescribeHostReservationOfferingsRequest",
    "ActionDescribeHostReservationOfferingsRequestDict",
    "ActionDescribeHostReservationsRequest",
    "ActionDescribeHostReservationsRequestDict",
    "ActionDescribeHostsRequest",
    "ActionDescribeHostsRequestDict",
    "ActionDescribeIamInstanceProfileAssociationsRequest",
    "ActionDescribeIamInstanceProfileAssociationsRequestDict",
    "ActionDescribeIdFormatRequest",
    "ActionDescribeIdFormatRequestDict",
    "ActionDescribeIdentityIdFormatRequest",
    "ActionDescribeIdentityIdFormatRequestDict",
    "ActionDescribeImageAttributeRequest",
    "ActionDescribeImageAttributeRequestDict",
    "ActionDescribeImageReferencesRequest",
    "ActionDescribeImageReferencesRequestDict",
    "ActionDescribeImageUsageReportEntriesRequest",
    "ActionDescribeImageUsageReportEntriesRequestDict",
    "ActionDescribeImageUsageReportsRequest",
    "ActionDescribeImageUsageReportsRequestDict",
    "ActionDescribeImagesRequest",
    "ActionDescribeImagesRequestDict",
    "ActionDescribeImportImageTasksRequest",
    "ActionDescribeImportImageTasksRequestDict",
    "ActionDescribeImportSnapshotTasksRequest",
    "ActionDescribeImportSnapshotTasksRequestDict",
    "ActionDescribeInstanceAttributeRequest",
    "ActionDescribeInstanceAttributeRequestDict",
    "ActionDescribeInstanceConnectEndpointsRequest",
    "ActionDescribeInstanceConnectEndpointsRequestDict",
    "ActionDescribeInstanceCreditSpecificationsRequest",
    "ActionDescribeInstanceCreditSpecificationsRequestDict",
    "ActionDescribeInstanceEventNotificationAttributesRequest",
    "ActionDescribeInstanceEventNotificationAttributesRequestDict",
    "ActionDescribeInstanceEventWindowsRequest",
    "ActionDescribeInstanceEventWindowsRequestDict",
    "ActionDescribeInstanceImageMetadataRequest",
    "ActionDescribeInstanceImageMetadataRequestDict",
    "ActionDescribeInstanceSqlHaHistoryStatesRequest",
    "ActionDescribeInstanceSqlHaHistoryStatesRequestDict",
    "ActionDescribeInstanceSqlHaStatesRequest",
    "ActionDescribeInstanceSqlHaStatesRequestDict",
    "ActionDescribeInstanceStatusRequest",
    "ActionDescribeInstanceStatusRequestDict",
    "ActionDescribeInstanceTopologyRequest",
    "ActionDescribeInstanceTopologyRequestDict",
    "ActionDescribeInstanceTypeOfferingsRequest",
    "ActionDescribeInstanceTypeOfferingsRequestDict",
    "ActionDescribeInstanceTypesRequest",
    "ActionDescribeInstanceTypesRequestDict",
    "ActionDescribeInstancesRequest",
    "ActionDescribeInstancesRequestDict",
    "ActionDescribeInternetGatewaysRequest",
    "ActionDescribeInternetGatewaysRequestDict",
    "ActionDescribeIpamByoasnRequest",
    "ActionDescribeIpamByoasnRequestDict",
    "ActionDescribeIpamExternalResourceVerificationTokensRequest",
    "ActionDescribeIpamExternalResourceVerificationTokensRequestDict",
    "ActionDescribeIpamInternetRegistryAssociationsRequest",
    "ActionDescribeIpamInternetRegistryAssociationsRequestDict",
    "ActionDescribeIpamPoliciesRequest",
    "ActionDescribeIpamPoliciesRequestDict",
    "ActionDescribeIpamPoolAllocationsRequest",
    "ActionDescribeIpamPoolAllocationsRequestDict",
    "ActionDescribeIpamPoolsRequest",
    "ActionDescribeIpamPoolsRequestDict",
    "ActionDescribeIpamPrefixListResolverTargetsRequest",
    "ActionDescribeIpamPrefixListResolverTargetsRequestDict",
    "ActionDescribeIpamPrefixListResolversRequest",
    "ActionDescribeIpamPrefixListResolversRequestDict",
    "ActionDescribeIpamResourceDiscoveriesRequest",
    "ActionDescribeIpamResourceDiscoveriesRequestDict",
    "ActionDescribeIpamResourceDiscoveryAssociationsRequest",
    "ActionDescribeIpamResourceDiscoveryAssociationsRequestDict",
    "ActionDescribeIpamScopesRequest",
    "ActionDescribeIpamScopesRequestDict",
    "ActionDescribeIpamsRequest",
    "ActionDescribeIpamsRequestDict",
    "ActionDescribeIpv6PoolsRequest",
    "ActionDescribeIpv6PoolsRequestDict",
    "ActionDescribeKeyPairsRequest",
    "ActionDescribeKeyPairsRequestDict",
    "ActionDescribeLaunchTemplateVersionsRequest",
    "ActionDescribeLaunchTemplateVersionsRequestDict",
    "ActionDescribeLaunchTemplatesRequest",
    "ActionDescribeLaunchTemplatesRequestDict",
    "ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest",
    "ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict",
    "ActionDescribeLocalGatewayRouteTableVpcAssociationsRequest",
    "ActionDescribeLocalGatewayRouteTableVpcAssociationsRequestDict",
    "ActionDescribeLocalGatewayRouteTablesRequest",
    "ActionDescribeLocalGatewayRouteTablesRequestDict",
    "ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest",
    "ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict",
    "ActionDescribeLocalGatewayVirtualInterfacesRequest",
    "ActionDescribeLocalGatewayVirtualInterfacesRequestDict",
    "ActionDescribeLocalGatewaysRequest",
    "ActionDescribeLocalGatewaysRequestDict",
    "ActionDescribeLockedSnapshotsRequest",
    "ActionDescribeLockedSnapshotsRequestDict",
    "ActionDescribeMacHostsRequest",
    "ActionDescribeMacHostsRequestDict",
    "ActionDescribeMacModificationTasksRequest",
    "ActionDescribeMacModificationTasksRequestDict",
    "ActionDescribeManagedPrefixListsRequest",
    "ActionDescribeManagedPrefixListsRequestDict",
    "ActionDescribeMovingAddressesRequest",
    "ActionDescribeMovingAddressesRequestDict",
    "ActionDescribeNatGatewaysRequest",
    "ActionDescribeNatGatewaysRequestDict",
    "ActionDescribeNetworkAclsRequest",
    "ActionDescribeNetworkAclsRequestDict",
    "ActionDescribeNetworkInsightsAccessScopeAnalysesRequest",
    "ActionDescribeNetworkInsightsAccessScopeAnalysesRequestDict",
    "ActionDescribeNetworkInsightsAccessScopesRequest",
    "ActionDescribeNetworkInsightsAccessScopesRequestDict",
    "ActionDescribeNetworkInsightsAnalysesRequest",
    "ActionDescribeNetworkInsightsAnalysesRequestDict",
    "ActionDescribeNetworkInsightsPathsRequest",
    "ActionDescribeNetworkInsightsPathsRequestDict",
    "ActionDescribeNetworkInterfaceAttributeRequest",
    "ActionDescribeNetworkInterfaceAttributeRequestDict",
    "ActionDescribeNetworkInterfacePermissionsRequest",
    "ActionDescribeNetworkInterfacePermissionsRequestDict",
    "ActionDescribeNetworkInterfacesRequest",
    "ActionDescribeNetworkInterfacesRequestDict",
    "ActionDescribeOutpostLagsRequest",
    "ActionDescribeOutpostLagsRequestDict",
    "ActionDescribePlacementGroupsRequest",
    "ActionDescribePlacementGroupsRequestDict",
    "ActionDescribePrefixListsRequest",
    "ActionDescribePrefixListsRequestDict",
    "ActionDescribePrincipalIdFormatRequest",
    "ActionDescribePrincipalIdFormatRequestDict",
    "ActionDescribePublicIpv4PoolsRequest",
    "ActionDescribePublicIpv4PoolsRequestDict",
    "ActionDescribeRegionsRequest",
    "ActionDescribeRegionsRequestDict",
    "ActionDescribeReplaceRootVolumeTasksRequest",
    "ActionDescribeReplaceRootVolumeTasksRequestDict",
    "ActionDescribeReservedInstancesListingsRequest",
    "ActionDescribeReservedInstancesListingsRequestDict",
    "ActionDescribeReservedInstancesModificationsRequest",
    "ActionDescribeReservedInstancesModificationsRequestDict",
    "ActionDescribeReservedInstancesOfferingsRequest",
    "ActionDescribeReservedInstancesOfferingsRequestDict",
    "ActionDescribeReservedInstancesRequest",
    "ActionDescribeReservedInstancesRequestDict",
    "ActionDescribeRouteServerEndpointsRequest",
    "ActionDescribeRouteServerEndpointsRequestDict",
    "ActionDescribeRouteServerPeersRequest",
    "ActionDescribeRouteServerPeersRequestDict",
    "ActionDescribeRouteServersRequest",
    "ActionDescribeRouteServersRequestDict",
    "ActionDescribeRouteTablesRequest",
    "ActionDescribeRouteTablesRequestDict",
    "ActionDescribeScheduledInstanceAvailabilityRequest",
    "ActionDescribeScheduledInstanceAvailabilityRequestDict",
    "ActionDescribeScheduledInstancesRequest",
    "ActionDescribeScheduledInstancesRequestDict",
    "ActionDescribeSecondaryInterfacesRequest",
    "ActionDescribeSecondaryInterfacesRequestDict",
    "ActionDescribeSecondaryNetworksRequest",
    "ActionDescribeSecondaryNetworksRequestDict",
    "ActionDescribeSecondarySubnetsRequest",
    "ActionDescribeSecondarySubnetsRequestDict",
    "ActionDescribeSecurityGroupReferencesRequest",
    "ActionDescribeSecurityGroupReferencesRequestDict",
    "ActionDescribeSecurityGroupRulesRequest",
    "ActionDescribeSecurityGroupRulesRequestDict",
    "ActionDescribeSecurityGroupVpcAssociationsRequest",
    "ActionDescribeSecurityGroupVpcAssociationsRequestDict",
    "ActionDescribeSecurityGroupsRequest",
    "ActionDescribeSecurityGroupsRequestDict",
    "ActionDescribeServiceLinkVirtualInterfacesRequest",
    "ActionDescribeServiceLinkVirtualInterfacesRequestDict",
    "ActionDescribeSnapshotAttributeRequest",
    "ActionDescribeSnapshotAttributeRequestDict",
    "ActionDescribeSnapshotTierStatusRequest",
    "ActionDescribeSnapshotTierStatusRequestDict",
    "ActionDescribeSnapshotsRequest",
    "ActionDescribeSnapshotsRequestDict",
    "ActionDescribeSpotDatafeedSubscriptionRequest",
    "ActionDescribeSpotDatafeedSubscriptionRequestDict",
    "ActionDescribeSpotFleetInstancesRequest",
    "ActionDescribeSpotFleetInstancesRequestDict",
    "ActionDescribeSpotFleetRequestHistoryRequest",
    "ActionDescribeSpotFleetRequestHistoryRequestDict",
    "ActionDescribeSpotFleetRequestsRequest",
    "ActionDescribeSpotFleetRequestsRequestDict",
    "ActionDescribeSpotInstanceRequestsRequest",
    "ActionDescribeSpotInstanceRequestsRequestDict",
    "ActionDescribeSpotPriceHistoryRequest",
    "ActionDescribeSpotPriceHistoryRequestDict",
    "ActionDescribeStaleSecurityGroupsRequest",
    "ActionDescribeStaleSecurityGroupsRequestDict",
    "ActionDescribeStoreImageTasksRequest",
    "ActionDescribeStoreImageTasksRequestDict",
    "ActionDescribeSubnetsRequest",
    "ActionDescribeSubnetsRequestDict",
    "ActionDescribeTagsRequest",
    "ActionDescribeTagsRequestDict",
    "ActionDescribeTrafficMirrorFilterRulesRequest",
    "ActionDescribeTrafficMirrorFilterRulesRequestDict",
    "ActionDescribeTrafficMirrorFiltersRequest",
    "ActionDescribeTrafficMirrorFiltersRequestDict",
    "ActionDescribeTrafficMirrorSessionsRequest",
    "ActionDescribeTrafficMirrorSessionsRequestDict",
    "ActionDescribeTrafficMirrorTargetsRequest",
    "ActionDescribeTrafficMirrorTargetsRequestDict",
    "ActionDescribeTransitGatewayAttachmentsRequest",
    "ActionDescribeTransitGatewayAttachmentsRequestDict",
    "ActionDescribeTransitGatewayConnectPeersRequest",
    "ActionDescribeTransitGatewayConnectPeersRequestDict",
    "ActionDescribeTransitGatewayConnectsRequest",
    "ActionDescribeTransitGatewayConnectsRequestDict",
    "ActionDescribeTransitGatewayMeteringPoliciesRequest",
    "ActionDescribeTransitGatewayMeteringPoliciesRequestDict",
    "ActionDescribeTransitGatewayMulticastDomainsRequest",
    "ActionDescribeTransitGatewayMulticastDomainsRequestDict",
    "ActionDescribeTransitGatewayPeeringAttachmentsRequest",
    "ActionDescribeTransitGatewayPeeringAttachmentsRequestDict",
    "ActionDescribeTransitGatewayPolicyTablesRequest",
    "ActionDescribeTransitGatewayPolicyTablesRequestDict",
    "ActionDescribeTransitGatewayRouteTableAnnouncementsRequest",
    "ActionDescribeTransitGatewayRouteTableAnnouncementsRequestDict",
    "ActionDescribeTransitGatewayRouteTablesRequest",
    "ActionDescribeTransitGatewayRouteTablesRequestDict",
    "ActionDescribeTransitGatewayVpcAttachmentsRequest",
    "ActionDescribeTransitGatewayVpcAttachmentsRequestDict",
    "ActionDescribeTransitGatewaysRequest",
    "ActionDescribeTransitGatewaysRequestDict",
    "ActionDescribeTrunkInterfaceAssociationsRequest",
    "ActionDescribeTrunkInterfaceAssociationsRequestDict",
    "ActionDescribeVerifiedAccessEndpointsRequest",
    "ActionDescribeVerifiedAccessEndpointsRequestDict",
    "ActionDescribeVerifiedAccessGroupsRequest",
    "ActionDescribeVerifiedAccessGroupsRequestDict",
    "ActionDescribeVerifiedAccessInstanceLoggingConfigurationsRequest",
    "ActionDescribeVerifiedAccessInstanceLoggingConfigurationsRequestDict",
    "ActionDescribeVerifiedAccessInstancesRequest",
    "ActionDescribeVerifiedAccessInstancesRequestDict",
    "ActionDescribeVerifiedAccessTrustProvidersRequest",
    "ActionDescribeVerifiedAccessTrustProvidersRequestDict",
    "ActionDescribeVolumeAttributeRequest",
    "ActionDescribeVolumeAttributeRequestDict",
    "ActionDescribeVolumeStatusRequest",
    "ActionDescribeVolumeStatusRequestDict",
    "ActionDescribeVolumesModificationsRequest",
    "ActionDescribeVolumesModificationsRequestDict",
    "ActionDescribeVolumesRequest",
    "ActionDescribeVolumesRequestDict",
    "ActionDescribeVpcAttributeRequest",
    "ActionDescribeVpcAttributeRequestDict",
    "ActionDescribeVpcBlockPublicAccessExclusionsRequest",
    "ActionDescribeVpcBlockPublicAccessExclusionsRequestDict",
    "ActionDescribeVpcBlockPublicAccessOptionsRequest",
    "ActionDescribeVpcBlockPublicAccessOptionsRequestDict",
    "ActionDescribeVpcClassicLinkDnsSupportRequest",
    "ActionDescribeVpcClassicLinkDnsSupportRequestDict",
    "ActionDescribeVpcClassicLinkRequest",
    "ActionDescribeVpcClassicLinkRequestDict",
    "ActionDescribeVpcEncryptionControlsRequest",
    "ActionDescribeVpcEncryptionControlsRequestDict",
    "ActionDescribeVpcEndpointAssociationsRequest",
    "ActionDescribeVpcEndpointAssociationsRequestDict",
    "ActionDescribeVpcEndpointConnectionNotificationsRequest",
    "ActionDescribeVpcEndpointConnectionNotificationsRequestDict",
    "ActionDescribeVpcEndpointConnectionsRequest",
    "ActionDescribeVpcEndpointConnectionsRequestDict",
    "ActionDescribeVpcEndpointServiceConfigurationsRequest",
    "ActionDescribeVpcEndpointServiceConfigurationsRequestDict",
    "ActionDescribeVpcEndpointServicePermissionsRequest",
    "ActionDescribeVpcEndpointServicePermissionsRequestDict",
    "ActionDescribeVpcEndpointServicesRequest",
    "ActionDescribeVpcEndpointServicesRequestDict",
    "ActionDescribeVpcEndpointsRequest",
    "ActionDescribeVpcEndpointsRequestDict",
    "ActionDescribeVpcPeeringConnectionsRequest",
    "ActionDescribeVpcPeeringConnectionsRequestDict",
    "ActionDescribeVpcsRequest",
    "ActionDescribeVpcsRequestDict",
    "ActionDescribeVpnConcentratorsRequest",
    "ActionDescribeVpnConcentratorsRequestDict",
    "ActionDescribeVpnConnectionsRequest",
    "ActionDescribeVpnConnectionsRequestDict",
    "ActionDescribeVpnGatewaysRequest",
    "ActionDescribeVpnGatewaysRequestDict",
    "ActionDetachClassicLinkVpcRequest",
    "ActionDetachClassicLinkVpcRequestDict",
    "ActionDetachImageWatermarkRequest",
    "ActionDetachImageWatermarkRequestDict",
    "ActionDetachInternetGatewayRequest",
    "ActionDetachInternetGatewayRequestDict",
    "ActionDetachNetworkInterfaceRequest",
    "ActionDetachNetworkInterfaceRequestDict",
    "ActionDetachVerifiedAccessTrustProviderRequest",
    "ActionDetachVerifiedAccessTrustProviderRequestDict",
    "ActionDetachVolumeRequest",
    "ActionDetachVolumeRequestDict",
    "ActionDetachVpnGatewayRequest",
    "ActionDetachVpnGatewayRequestDict",
    "ActionDisableAddressTransferRequest",
    "ActionDisableAddressTransferRequestDict",
    "ActionDisableAllowedImagesSettingsRequest",
    "ActionDisableAllowedImagesSettingsRequestDict",
    "ActionDisableApplicationStatusCheckSuppressionRequest",
    "ActionDisableApplicationStatusCheckSuppressionRequestDict",
    "ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest",
    "ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict",
    "ActionDisableCapacityManagerRequest",
    "ActionDisableCapacityManagerRequestDict",
    "ActionDisableEbsEncryptionByDefaultRequest",
    "ActionDisableEbsEncryptionByDefaultRequestDict",
    "ActionDisableFastLaunchRequest",
    "ActionDisableFastLaunchRequestDict",
    "ActionDisableFastSnapshotRestoresRequest",
    "ActionDisableFastSnapshotRestoresRequestDict",
    "ActionDisableImageBlockPublicAccessRequest",
    "ActionDisableImageBlockPublicAccessRequestDict",
    "ActionDisableImageDeprecationRequest",
    "ActionDisableImageDeprecationRequestDict",
    "ActionDisableImageDeregistrationProtectionRequest",
    "ActionDisableImageDeregistrationProtectionRequestDict",
    "ActionDisableImageRequest",
    "ActionDisableImageRequestDict",
    "ActionDisableInstanceSqlHaStandbyDetectionsRequest",
    "ActionDisableInstanceSqlHaStandbyDetectionsRequestDict",
    "ActionDisableIpamOrganizationAdminAccountRequest",
    "ActionDisableIpamOrganizationAdminAccountRequestDict",
    "ActionDisableIpamPolicyRequest",
    "ActionDisableIpamPolicyRequestDict",
    "ActionDisableRouteServerPropagationRequest",
    "ActionDisableRouteServerPropagationRequestDict",
    "ActionDisableSerialConsoleAccessRequest",
    "ActionDisableSerialConsoleAccessRequestDict",
    "ActionDisableSnapshotBlockPublicAccessRequest",
    "ActionDisableSnapshotBlockPublicAccessRequestDict",
    "ActionDisableTransitGatewayRouteTablePropagationRequest",
    "ActionDisableTransitGatewayRouteTablePropagationRequestDict",
    "ActionDisableVgwRoutePropagationRequest",
    "ActionDisableVgwRoutePropagationRequestDict",
    "ActionDisableVpcClassicLinkDnsSupportRequest",
    "ActionDisableVpcClassicLinkDnsSupportRequestDict",
    "ActionDisableVpcClassicLinkRequest",
    "ActionDisableVpcClassicLinkRequestDict",
    "ActionDisassociateAddressRequest",
    "ActionDisassociateAddressRequestDict",
    "ActionDisassociateApplicationStatusCheckRequest",
    "ActionDisassociateApplicationStatusCheckRequestDict",
    "ActionDisassociateCapacityReservationBillingOwnerRequest",
    "ActionDisassociateCapacityReservationBillingOwnerRequestDict",
    "ActionDisassociateClientVpnTargetNetworkRequest",
    "ActionDisassociateClientVpnTargetNetworkRequestDict",
    "ActionDisassociateEnclaveCertificateIamRoleRequest",
    "ActionDisassociateEnclaveCertificateIamRoleRequestDict",
    "ActionDisassociateIamInstanceProfileRequest",
    "ActionDisassociateIamInstanceProfileRequestDict",
    "ActionDisassociateInstanceEventWindowRequest",
    "ActionDisassociateInstanceEventWindowRequestDict",
    "ActionDisassociateIpamByoasnRequest",
    "ActionDisassociateIpamByoasnRequestDict",
    "ActionDisassociateIpamResourceDiscoveryRequest",
    "ActionDisassociateIpamResourceDiscoveryRequestDict",
    "ActionDisassociateNatGatewayAddressRequest",
    "ActionDisassociateNatGatewayAddressRequestDict",
    "ActionDisassociateRouteServerRequest",
    "ActionDisassociateRouteServerRequestDict",
    "ActionDisassociateRouteTableRequest",
    "ActionDisassociateRouteTableRequestDict",
    "ActionDisassociateSecurityGroupVpcRequest",
    "ActionDisassociateSecurityGroupVpcRequestDict",
    "ActionDisassociateSubnetCidrBlockRequest",
    "ActionDisassociateSubnetCidrBlockRequestDict",
    "ActionDisassociateTransitGatewayMulticastDomainRequest",
    "ActionDisassociateTransitGatewayMulticastDomainRequestDict",
    "ActionDisassociateTransitGatewayPolicyTableRequest",
    "ActionDisassociateTransitGatewayPolicyTableRequestDict",
    "ActionDisassociateTransitGatewayRouteTableRequest",
    "ActionDisassociateTransitGatewayRouteTableRequestDict",
    "ActionDisassociateTrunkInterfaceRequest",
    "ActionDisassociateTrunkInterfaceRequestDict",
    "ActionDisassociateVpcCidrBlockRequest",
    "ActionDisassociateVpcCidrBlockRequestDict",
    "ActionEnableAddressTransferRequest",
    "ActionEnableAddressTransferRequestDict",
    "ActionEnableAllowedImagesSettingsRequest",
    "ActionEnableAllowedImagesSettingsRequestDict",
    "ActionEnableApplicationStatusCheckSuppressionRequest",
    "ActionEnableApplicationStatusCheckSuppressionRequestDict",
    "ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest",
    "ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict",
    "ActionEnableCapacityManagerRequest",
    "ActionEnableCapacityManagerRequestDict",
    "ActionEnableEbsEncryptionByDefaultRequest",
    "ActionEnableEbsEncryptionByDefaultRequestDict",
    "ActionEnableFastLaunchRequest",
    "ActionEnableFastLaunchRequestDict",
    "ActionEnableFastSnapshotRestoresRequest",
    "ActionEnableFastSnapshotRestoresRequestDict",
    "ActionEnableImageBlockPublicAccessRequest",
    "ActionEnableImageBlockPublicAccessRequestDict",
    "ActionEnableImageDeprecationRequest",
    "ActionEnableImageDeprecationRequestDict",
    "ActionEnableImageDeregistrationProtectionRequest",
    "ActionEnableImageDeregistrationProtectionRequestDict",
    "ActionEnableImageRequest",
    "ActionEnableImageRequestDict",
    "ActionEnableInstanceSqlHaStandbyDetectionsRequest",
    "ActionEnableInstanceSqlHaStandbyDetectionsRequestDict",
    "ActionEnableIpamInternetRegistryAssociationRequest",
    "ActionEnableIpamInternetRegistryAssociationRequestDict",
    "ActionEnableIpamOrganizationAdminAccountRequest",
    "ActionEnableIpamOrganizationAdminAccountRequestDict",
    "ActionEnableIpamPolicyRequest",
    "ActionEnableIpamPolicyRequestDict",
    "ActionEnableReachabilityAnalyzerOrganizationSharingRequest",
    "ActionEnableReachabilityAnalyzerOrganizationSharingRequestDict",
    "ActionEnableRouteServerPropagationRequest",
    "ActionEnableRouteServerPropagationRequestDict",
    "ActionEnableSerialConsoleAccessRequest",
    "ActionEnableSerialConsoleAccessRequestDict",
    "ActionEnableSnapshotBlockPublicAccessRequest",
    "ActionEnableSnapshotBlockPublicAccessRequestDict",
    "ActionEnableTransitGatewayRouteTablePropagationRequest",
    "ActionEnableTransitGatewayRouteTablePropagationRequestDict",
    "ActionEnableVgwRoutePropagationRequest",
    "ActionEnableVgwRoutePropagationRequestDict",
    "ActionEnableVolumeIoRequest",
    "ActionEnableVolumeIoRequestDict",
    "ActionEnableVpcClassicLinkDnsSupportRequest",
    "ActionEnableVpcClassicLinkDnsSupportRequestDict",
    "ActionEnableVpcClassicLinkRequest",
    "ActionEnableVpcClassicLinkRequestDict",
    "ActionExportClientVpnClientCertificateRevocationListRequest",
    "ActionExportClientVpnClientCertificateRevocationListRequestDict",
    "ActionExportClientVpnClientConfigurationRequest",
    "ActionExportClientVpnClientConfigurationRequestDict",
    "ActionExportImageRequest",
    "ActionExportImageRequestDict",
    "ActionExportTransitGatewayRoutesRequest",
    "ActionExportTransitGatewayRoutesRequestDict",
    "ActionExportVerifiedAccessInstanceClientConfigurationRequest",
    "ActionExportVerifiedAccessInstanceClientConfigurationRequestDict",
    "ActionGetActiveVpnTunnelStatusRequest",
    "ActionGetActiveVpnTunnelStatusRequestDict",
    "ActionGetAllowedImagesSettingsRequest",
    "ActionGetAllowedImagesSettingsRequestDict",
    "ActionGetAssociatedEnclaveCertificateIamRolesRequest",
    "ActionGetAssociatedEnclaveCertificateIamRolesRequestDict",
    "ActionGetAssociatedIpv6PoolCidrsRequest",
    "ActionGetAssociatedIpv6PoolCidrsRequestDict",
    "ActionGetAwsNetworkPerformanceDataRequest",
    "ActionGetAwsNetworkPerformanceDataRequestDict",
    "ActionGetCapacityManagerAttributesRequest",
    "ActionGetCapacityManagerAttributesRequestDict",
    "ActionGetCapacityManagerMetricDataRequest",
    "ActionGetCapacityManagerMetricDataRequestDict",
    "ActionGetCapacityManagerMetricDimensionsRequest",
    "ActionGetCapacityManagerMetricDimensionsRequestDict",
    "ActionGetCapacityManagerMonitoredTagKeysRequest",
    "ActionGetCapacityManagerMonitoredTagKeysRequestDict",
    "ActionGetCapacityManagerSupportabilityScoresRequest",
    "ActionGetCapacityManagerSupportabilityScoresRequestDict",
    "ActionGetCapacityReservationUsageRequest",
    "ActionGetCapacityReservationUsageRequestDict",
    "ActionGetClientVpnEndpointAuthorizationPolicyRequest",
    "ActionGetClientVpnEndpointAuthorizationPolicyRequestDict",
    "ActionGetCoipPoolUsageRequest",
    "ActionGetCoipPoolUsageRequestDict",
    "ActionGetConsoleOutputRequest",
    "ActionGetConsoleOutputRequestDict",
    "ActionGetConsoleScreenshotRequest",
    "ActionGetConsoleScreenshotRequestDict",
    "ActionGetDeclarativePoliciesReportSummaryRequest",
    "ActionGetDeclarativePoliciesReportSummaryRequestDict",
    "ActionGetDefaultCreditSpecificationRequest",
    "ActionGetDefaultCreditSpecificationRequestDict",
    "ActionGetEbsDefaultKmsKeyIdRequest",
    "ActionGetEbsDefaultKmsKeyIdRequestDict",
    "ActionGetEbsEncryptionByDefaultRequest",
    "ActionGetEbsEncryptionByDefaultRequestDict",
    "ActionGetEnabledIpamPolicyRequest",
    "ActionGetEnabledIpamPolicyRequestDict",
    "ActionGetFlowLogsIntegrationTemplateRequest",
    "ActionGetFlowLogsIntegrationTemplateRequestDict",
    "ActionGetGroupsForCapacityReservationRequest",
    "ActionGetGroupsForCapacityReservationRequestDict",
    "ActionGetHostReservationPurchasePreviewRequest",
    "ActionGetHostReservationPurchasePreviewRequestDict",
    "ActionGetImageAncestryRequest",
    "ActionGetImageAncestryRequestDict",
    "ActionGetImageBlockPublicAccessStateRequest",
    "ActionGetImageBlockPublicAccessStateRequestDict",
    "ActionGetImageFindingsRequest",
    "ActionGetImageFindingsRequestDict",
    "ActionGetInstanceMetadataDefaultsRequest",
    "ActionGetInstanceMetadataDefaultsRequestDict",
    "ActionGetInstanceTpmEkPubRequest",
    "ActionGetInstanceTpmEkPubRequestDict",
    "ActionGetInstanceTypesFromInstanceRequirementsRequest",
    "ActionGetInstanceTypesFromInstanceRequirementsRequestDict",
    "ActionGetInstanceUefiDataRequest",
    "ActionGetInstanceUefiDataRequestDict",
    "ActionGetIpamAddressHistoryRequest",
    "ActionGetIpamAddressHistoryRequestDict",
    "ActionGetIpamDiscoveredAccountsRequest",
    "ActionGetIpamDiscoveredAccountsRequestDict",
    "ActionGetIpamDiscoveredPublicAddressesRequest",
    "ActionGetIpamDiscoveredPublicAddressesRequestDict",
    "ActionGetIpamDiscoveredResourceCidrsRequest",
    "ActionGetIpamDiscoveredResourceCidrsRequestDict",
    "ActionGetIpamDiscoveredRoutesRequest",
    "ActionGetIpamDiscoveredRoutesRequestDict",
    "ActionGetIpamInternetRegistryAssociationAsnsRequest",
    "ActionGetIpamInternetRegistryAssociationAsnsRequestDict",
    "ActionGetIpamInternetRegistryAssociationCidrsRequest",
    "ActionGetIpamInternetRegistryAssociationCidrsRequestDict",
    "ActionGetIpamPolicyAllocationRulesRequest",
    "ActionGetIpamPolicyAllocationRulesRequestDict",
    "ActionGetIpamPolicyOrganizationTargetsRequest",
    "ActionGetIpamPolicyOrganizationTargetsRequestDict",
    "ActionGetIpamPoolAllocationsRequest",
    "ActionGetIpamPoolAllocationsRequestDict",
    "ActionGetIpamPoolCidrsRequest",
    "ActionGetIpamPoolCidrsRequestDict",
    "ActionGetIpamPrefixListResolverRulesRequest",
    "ActionGetIpamPrefixListResolverRulesRequestDict",
    "ActionGetIpamPrefixListResolverVersionEntriesRequest",
    "ActionGetIpamPrefixListResolverVersionEntriesRequestDict",
    "ActionGetIpamPrefixListResolverVersionsRequest",
    "ActionGetIpamPrefixListResolverVersionsRequestDict",
    "ActionGetIpamResourceCidrsRequest",
    "ActionGetIpamResourceCidrsRequestDict",
    "ActionGetIpamRouteOriginAuthorizationsRequest",
    "ActionGetIpamRouteOriginAuthorizationsRequestDict",
    "ActionGetIpamRouteProtectionFindingsRequest",
    "ActionGetIpamRouteProtectionFindingsRequestDict",
    "ActionGetIpamRoutingPolicyRegistrationDeltasRequest",
    "ActionGetIpamRoutingPolicyRegistrationDeltasRequestDict",
    "ActionGetIpamRoutingPolicyRegistrationsRequest",
    "ActionGetIpamRoutingPolicyRegistrationsRequestDict",
    "ActionGetLaunchTemplateDataRequest",
    "ActionGetLaunchTemplateDataRequestDict",
    "ActionGetManagedPrefixListAssociationsRequest",
    "ActionGetManagedPrefixListAssociationsRequestDict",
    "ActionGetManagedPrefixListEntriesRequest",
    "ActionGetManagedPrefixListEntriesRequestDict",
    "ActionGetManagedResourceVisibilityRequest",
    "ActionGetManagedResourceVisibilityRequestDict",
    "ActionGetNetworkInsightsAccessScopeAnalysisFindingsRequest",
    "ActionGetNetworkInsightsAccessScopeAnalysisFindingsRequestDict",
    "ActionGetNetworkInsightsAccessScopeContentRequest",
    "ActionGetNetworkInsightsAccessScopeContentRequestDict",
    "ActionGetPasswordDataRequest",
    "ActionGetPasswordDataRequestDict",
    "ActionGetReservedInstancesExchangeQuoteRequest",
    "ActionGetReservedInstancesExchangeQuoteRequestDict",
    "ActionGetRouteServerAssociationsRequest",
    "ActionGetRouteServerAssociationsRequestDict",
    "ActionGetRouteServerPropagationsRequest",
    "ActionGetRouteServerPropagationsRequestDict",
    "ActionGetRouteServerRoutingDatabaseRequest",
    "ActionGetRouteServerRoutingDatabaseRequestDict",
    "ActionGetSecurityGroupsForVpcRequest",
    "ActionGetSecurityGroupsForVpcRequestDict",
    "ActionGetSerialConsoleAccessStatusRequest",
    "ActionGetSerialConsoleAccessStatusRequestDict",
    "ActionGetSnapshotBlockPublicAccessStateRequest",
    "ActionGetSnapshotBlockPublicAccessStateRequestDict",
    "ActionGetSpotPlacementScoresRequest",
    "ActionGetSpotPlacementScoresRequestDict",
    "ActionGetSubnetCidrReservationsRequest",
    "ActionGetSubnetCidrReservationsRequestDict",
    "ActionGetTransitGatewayAttachmentNatConfigurationRequest",
    "ActionGetTransitGatewayAttachmentNatConfigurationRequestDict",
    "ActionGetTransitGatewayAttachmentPropagationsRequest",
    "ActionGetTransitGatewayAttachmentPropagationsRequestDict",
    "ActionGetTransitGatewayMeteringPolicyEntriesRequest",
    "ActionGetTransitGatewayMeteringPolicyEntriesRequestDict",
    "ActionGetTransitGatewayMulticastDomainAssociationsRequest",
    "ActionGetTransitGatewayMulticastDomainAssociationsRequestDict",
    "ActionGetTransitGatewayPolicyTableAssociationsRequest",
    "ActionGetTransitGatewayPolicyTableAssociationsRequestDict",
    "ActionGetTransitGatewayPolicyTableEntriesRequest",
    "ActionGetTransitGatewayPolicyTableEntriesRequestDict",
    "ActionGetTransitGatewayPrefixListReferencesRequest",
    "ActionGetTransitGatewayPrefixListReferencesRequestDict",
    "ActionGetTransitGatewayRouteTableAssociationsRequest",
    "ActionGetTransitGatewayRouteTableAssociationsRequestDict",
    "ActionGetTransitGatewayRouteTablePropagationsRequest",
    "ActionGetTransitGatewayRouteTablePropagationsRequestDict",
    "ActionGetVerifiedAccessEndpointPolicyRequest",
    "ActionGetVerifiedAccessEndpointPolicyRequestDict",
    "ActionGetVerifiedAccessEndpointTargetsRequest",
    "ActionGetVerifiedAccessEndpointTargetsRequestDict",
    "ActionGetVerifiedAccessGroupPolicyRequest",
    "ActionGetVerifiedAccessGroupPolicyRequestDict",
    "ActionGetVpcResourcesBlockingEncryptionEnforcementRequest",
    "ActionGetVpcResourcesBlockingEncryptionEnforcementRequestDict",
    "ActionGetVpnConnectionDeviceSampleConfigurationRequest",
    "ActionGetVpnConnectionDeviceSampleConfigurationRequestDict",
    "ActionGetVpnConnectionDeviceTypesRequest",
    "ActionGetVpnConnectionDeviceTypesRequestDict",
    "ActionGetVpnTunnelReplacementStatusRequest",
    "ActionGetVpnTunnelReplacementStatusRequestDict",
    "ActionImportClientVpnClientCertificateRevocationListRequest",
    "ActionImportClientVpnClientCertificateRevocationListRequestDict",
    "ActionImportImageRequest",
    "ActionImportImageRequestDict",
    "ActionImportInstanceRequest",
    "ActionImportInstanceRequestDict",
    "ActionImportKeyPairRequest",
    "ActionImportKeyPairRequestDict",
    "ActionImportSnapshotRequest",
    "ActionImportSnapshotRequestDict",
    "ActionImportVolumeRequest",
    "ActionImportVolumeRequestDict",
    "ActionListImagesInRecycleBinRequest",
    "ActionListImagesInRecycleBinRequestDict",
    "ActionListSnapshotsInRecycleBinRequest",
    "ActionListSnapshotsInRecycleBinRequestDict",
    "ActionListVolumesInRecycleBinRequest",
    "ActionListVolumesInRecycleBinRequestDict",
    "ActionLockSnapshotRequest",
    "ActionLockSnapshotRequestDict",
    "ActionModifyAccountVpcEncryptionControlRequest",
    "ActionModifyAccountVpcEncryptionControlRequestDict",
    "ActionModifyAddressAttributeRequest",
    "ActionModifyAddressAttributeRequestDict",
    "ActionModifyApplicationStatusCheckRequest",
    "ActionModifyApplicationStatusCheckRequestDict",
    "ActionModifyAvailabilityZoneGroupRequest",
    "ActionModifyAvailabilityZoneGroupRequestDict",
    "ActionModifyCapacityReservationFleetRequest",
    "ActionModifyCapacityReservationFleetRequestDict",
    "ActionModifyCapacityReservationRequest",
    "ActionModifyCapacityReservationRequestDict",
    "ActionModifyClientVpnEndpointAuthorizationPolicyRequest",
    "ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict",
    "ActionModifyClientVpnEndpointRequest",
    "ActionModifyClientVpnEndpointRequestDict",
    "ActionModifyDefaultCreditSpecificationRequest",
    "ActionModifyDefaultCreditSpecificationRequestDict",
    "ActionModifyEbsDefaultKmsKeyIdRequest",
    "ActionModifyEbsDefaultKmsKeyIdRequestDict",
    "ActionModifyFleetRequest",
    "ActionModifyFleetRequestDict",
    "ActionModifyFpgaImageAttributeRequest",
    "ActionModifyFpgaImageAttributeRequestDict",
    "ActionModifyHostsRequest",
    "ActionModifyHostsRequestDict",
    "ActionModifyIdFormatRequest",
    "ActionModifyIdFormatRequestDict",
    "ActionModifyIdentityIdFormatRequest",
    "ActionModifyIdentityIdFormatRequestDict",
    "ActionModifyImageAttributeRequest",
    "ActionModifyImageAttributeRequestDict",
    "ActionModifyInstanceAttributeRequest",
    "ActionModifyInstanceAttributeRequestDict",
    "ActionModifyInstanceCapacityReservationAttributesRequest",
    "ActionModifyInstanceCapacityReservationAttributesRequestDict",
    "ActionModifyInstanceConnectEndpointRequest",
    "ActionModifyInstanceConnectEndpointRequestDict",
    "ActionModifyInstanceCpuOptionsRequest",
    "ActionModifyInstanceCpuOptionsRequestDict",
    "ActionModifyInstanceCreditSpecificationRequest",
    "ActionModifyInstanceCreditSpecificationRequestDict",
    "ActionModifyInstanceEventStartTimeRequest",
    "ActionModifyInstanceEventStartTimeRequestDict",
    "ActionModifyInstanceEventWindowRequest",
    "ActionModifyInstanceEventWindowRequestDict",
    "ActionModifyInstanceMaintenanceOptionsRequest",
    "ActionModifyInstanceMaintenanceOptionsRequestDict",
    "ActionModifyInstanceMetadataDefaultsRequest",
    "ActionModifyInstanceMetadataDefaultsRequestDict",
    "ActionModifyInstanceMetadataOptionsRequest",
    "ActionModifyInstanceMetadataOptionsRequestDict",
    "ActionModifyInstanceNetworkPerformanceOptionsRequest",
    "ActionModifyInstanceNetworkPerformanceOptionsRequestDict",
    "ActionModifyInstancePlacementRequest",
    "ActionModifyInstancePlacementRequestDict",
    "ActionModifyIpamPolicyAllocationRulesRequest",
    "ActionModifyIpamPolicyAllocationRulesRequestDict",
    "ActionModifyIpamPoolAllocationRequest",
    "ActionModifyIpamPoolAllocationRequestDict",
    "ActionModifyIpamPoolRequest",
    "ActionModifyIpamPoolRequestDict",
    "ActionModifyIpamPrefixListResolverRequest",
    "ActionModifyIpamPrefixListResolverRequestDict",
    "ActionModifyIpamPrefixListResolverTargetRequest",
    "ActionModifyIpamPrefixListResolverTargetRequestDict",
    "ActionModifyIpamRequest",
    "ActionModifyIpamRequestDict",
    "ActionModifyIpamResourceCidrRequest",
    "ActionModifyIpamResourceCidrRequestDict",
    "ActionModifyIpamResourceDiscoveryRequest",
    "ActionModifyIpamResourceDiscoveryRequestDict",
    "ActionModifyIpamRoutingPolicyRegistrationRequest",
    "ActionModifyIpamRoutingPolicyRegistrationRequestDict",
    "ActionModifyIpamScopeRequest",
    "ActionModifyIpamScopeRequestDict",
    "ActionModifyLaunchTemplateRequest",
    "ActionModifyLaunchTemplateRequestDict",
    "ActionModifyLocalGatewayRouteRequest",
    "ActionModifyLocalGatewayRouteRequestDict",
    "ActionModifyManagedPrefixListRequest",
    "ActionModifyManagedPrefixListRequestDict",
    "ActionModifyManagedResourceVisibilityRequest",
    "ActionModifyManagedResourceVisibilityRequestDict",
    "ActionModifyNetworkInterfaceAttributeRequest",
    "ActionModifyNetworkInterfaceAttributeRequestDict",
    "ActionModifyPrivateDnsNameOptionsRequest",
    "ActionModifyPrivateDnsNameOptionsRequestDict",
    "ActionModifyPublicIpDnsNameOptionsRequest",
    "ActionModifyPublicIpDnsNameOptionsRequestDict",
    "ActionModifyReservedInstancesRequest",
    "ActionModifyReservedInstancesRequestDict",
    "ActionModifyRouteServerRequest",
    "ActionModifyRouteServerRequestDict",
    "ActionModifySecurityGroupRulesRequest",
    "ActionModifySecurityGroupRulesRequestDict",
    "ActionModifySnapshotAttributeRequest",
    "ActionModifySnapshotAttributeRequestDict",
    "ActionModifySnapshotTierRequest",
    "ActionModifySnapshotTierRequestDict",
    "ActionModifySpotFleetRequestRequest",
    "ActionModifySpotFleetRequestRequestDict",
    "ActionModifySubnetAttributeRequest",
    "ActionModifySubnetAttributeRequestDict",
    "ActionModifyTrafficMirrorFilterNetworkServicesRequest",
    "ActionModifyTrafficMirrorFilterNetworkServicesRequestDict",
    "ActionModifyTrafficMirrorFilterRuleRequest",
    "ActionModifyTrafficMirrorFilterRuleRequestDict",
    "ActionModifyTrafficMirrorSessionRequest",
    "ActionModifyTrafficMirrorSessionRequestDict",
    "ActionModifyTransitGatewayAttachmentNatConfigurationRequest",
    "ActionModifyTransitGatewayAttachmentNatConfigurationRequestDict",
    "ActionModifyTransitGatewayMeteringPolicyRequest",
    "ActionModifyTransitGatewayMeteringPolicyRequestDict",
    "ActionModifyTransitGatewayPolicyTableEntryRequest",
    "ActionModifyTransitGatewayPolicyTableEntryRequestDict",
    "ActionModifyTransitGatewayPrefixListReferenceRequest",
    "ActionModifyTransitGatewayPrefixListReferenceRequestDict",
    "ActionModifyTransitGatewayRequest",
    "ActionModifyTransitGatewayRequestDict",
    "ActionModifyTransitGatewayVpcAttachmentRequest",
    "ActionModifyTransitGatewayVpcAttachmentRequestDict",
    "ActionModifyVerifiedAccessEndpointPolicyRequest",
    "ActionModifyVerifiedAccessEndpointPolicyRequestDict",
    "ActionModifyVerifiedAccessEndpointRequest",
    "ActionModifyVerifiedAccessEndpointRequestDict",
    "ActionModifyVerifiedAccessGroupPolicyRequest",
    "ActionModifyVerifiedAccessGroupPolicyRequestDict",
    "ActionModifyVerifiedAccessGroupRequest",
    "ActionModifyVerifiedAccessGroupRequestDict",
    "ActionModifyVerifiedAccessInstanceLoggingConfigurationRequest",
    "ActionModifyVerifiedAccessInstanceLoggingConfigurationRequestDict",
    "ActionModifyVerifiedAccessInstanceRequest",
    "ActionModifyVerifiedAccessInstanceRequestDict",
    "ActionModifyVerifiedAccessTrustProviderRequest",
    "ActionModifyVerifiedAccessTrustProviderRequestDict",
    "ActionModifyVolumeAttributeRequest",
    "ActionModifyVolumeAttributeRequestDict",
    "ActionModifyVolumeRequest",
    "ActionModifyVolumeRequestDict",
    "ActionModifyVpcAttributeRequest",
    "ActionModifyVpcAttributeRequestDict",
    "ActionModifyVpcBlockPublicAccessExclusionRequest",
    "ActionModifyVpcBlockPublicAccessExclusionRequestDict",
    "ActionModifyVpcBlockPublicAccessOptionsRequest",
    "ActionModifyVpcBlockPublicAccessOptionsRequestDict",
    "ActionModifyVpcEncryptionControlRequest",
    "ActionModifyVpcEncryptionControlRequestDict",
    "ActionModifyVpcEndpointConnectionNotificationRequest",
    "ActionModifyVpcEndpointConnectionNotificationRequestDict",
    "ActionModifyVpcEndpointPayerResponsibilityRequest",
    "ActionModifyVpcEndpointPayerResponsibilityRequestDict",
    "ActionModifyVpcEndpointRequest",
    "ActionModifyVpcEndpointRequestDict",
    "ActionModifyVpcEndpointServiceConfigurationRequest",
    "ActionModifyVpcEndpointServiceConfigurationRequestDict",
    "ActionModifyVpcEndpointServicePayerResponsibilityRequest",
    "ActionModifyVpcEndpointServicePayerResponsibilityRequestDict",
    "ActionModifyVpcEndpointServicePermissionsRequest",
    "ActionModifyVpcEndpointServicePermissionsRequestDict",
    "ActionModifyVpcPeeringConnectionOptionsRequest",
    "ActionModifyVpcPeeringConnectionOptionsRequestDict",
    "ActionModifyVpcTenancyRequest",
    "ActionModifyVpcTenancyRequestDict",
    "ActionModifyVpnConnectionOptionsRequest",
    "ActionModifyVpnConnectionOptionsRequestDict",
    "ActionModifyVpnConnectionRequest",
    "ActionModifyVpnConnectionRequestDict",
    "ActionModifyVpnTunnelCertificateRequest",
    "ActionModifyVpnTunnelCertificateRequestDict",
    "ActionModifyVpnTunnelOptionsRequest",
    "ActionModifyVpnTunnelOptionsRequestDict",
    "ActionMonitorInstancesRequest",
    "ActionMonitorInstancesRequestDict",
    "ActionMoveAddressToVpcRequest",
    "ActionMoveAddressToVpcRequestDict",
    "ActionMoveByoipCidrToIpamRequest",
    "ActionMoveByoipCidrToIpamRequestDict",
    "ActionMoveCapacityReservationInstancesRequest",
    "ActionMoveCapacityReservationInstancesRequestDict",
    "ActionProvisionByoipCidrRequest",
    "ActionProvisionByoipCidrRequestDict",
    "ActionProvisionIpamByoasnRequest",
    "ActionProvisionIpamByoasnRequestDict",
    "ActionProvisionIpamPoolCidrRequest",
    "ActionProvisionIpamPoolCidrRequestDict",
    "ActionProvisionPublicIpv4PoolCidrRequest",
    "ActionProvisionPublicIpv4PoolCidrRequestDict",
    "ActionPurchaseCapacityBlockExtensionRequest",
    "ActionPurchaseCapacityBlockExtensionRequestDict",
    "ActionPurchaseCapacityBlockRequest",
    "ActionPurchaseCapacityBlockRequestDict",
    "ActionPurchaseHostReservationRequest",
    "ActionPurchaseHostReservationRequestDict",
    "ActionPurchaseReservedInstancesOfferingRequest",
    "ActionPurchaseReservedInstancesOfferingRequestDict",
    "ActionPurchaseScheduledInstancesRequest",
    "ActionPurchaseScheduledInstancesRequestDict",
    "ActionRebootInstancesRequest",
    "ActionRebootInstancesRequestDict",
    "ActionRegisterImageRequest",
    "ActionRegisterImageRequestDict",
    "ActionRegisterInstanceEventNotificationAttributesRequest",
    "ActionRegisterInstanceEventNotificationAttributesRequestDict",
    "ActionRegisterTransitGatewayMulticastGroupMembersRequest",
    "ActionRegisterTransitGatewayMulticastGroupMembersRequestDict",
    "ActionRegisterTransitGatewayMulticastGroupSourcesRequest",
    "ActionRegisterTransitGatewayMulticastGroupSourcesRequestDict",
    "ActionRejectCapacityReservationBillingOwnershipRequest",
    "ActionRejectCapacityReservationBillingOwnershipRequestDict",
    "ActionRejectTransitGatewayClientVpnAttachmentRequest",
    "ActionRejectTransitGatewayClientVpnAttachmentRequestDict",
    "ActionRejectTransitGatewayMulticastDomainAssociationsRequest",
    "ActionRejectTransitGatewayMulticastDomainAssociationsRequestDict",
    "ActionRejectTransitGatewayPeeringAttachmentRequest",
    "ActionRejectTransitGatewayPeeringAttachmentRequestDict",
    "ActionRejectTransitGatewayVpcAttachmentRequest",
    "ActionRejectTransitGatewayVpcAttachmentRequestDict",
    "ActionRejectVpcEndpointConnectionsRequest",
    "ActionRejectVpcEndpointConnectionsRequestDict",
    "ActionRejectVpcPeeringConnectionRequest",
    "ActionRejectVpcPeeringConnectionRequestDict",
    "ActionReleaseAddressRequest",
    "ActionReleaseAddressRequestDict",
    "ActionReleaseHostsRequest",
    "ActionReleaseHostsRequestDict",
    "ActionReleaseIpamPoolAllocationRequest",
    "ActionReleaseIpamPoolAllocationRequestDict",
    "ActionReplaceIamInstanceProfileAssociationRequest",
    "ActionReplaceIamInstanceProfileAssociationRequestDict",
    "ActionReplaceImageCriteriaInAllowedImagesSettingsRequest",
    "ActionReplaceImageCriteriaInAllowedImagesSettingsRequestDict",
    "ActionReplaceImageInstanceTypeSpecificationRequest",
    "ActionReplaceImageInstanceTypeSpecificationRequestDict",
    "ActionReplaceNetworkAclAssociationRequest",
    "ActionReplaceNetworkAclAssociationRequestDict",
    "ActionReplaceNetworkAclEntryRequest",
    "ActionReplaceNetworkAclEntryRequestDict",
    "ActionReplaceRouteRequest",
    "ActionReplaceRouteRequestDict",
    "ActionReplaceRouteTableAssociationRequest",
    "ActionReplaceRouteTableAssociationRequestDict",
    "ActionReplaceTransitGatewayRouteRequest",
    "ActionReplaceTransitGatewayRouteRequestDict",
    "ActionReplaceVpnTunnelRequest",
    "ActionReplaceVpnTunnelRequestDict",
    "ActionReportInstanceStatusRequest",
    "ActionReportInstanceStatusRequestDict",
    "ActionRequestSpotFleetRequest",
    "ActionRequestSpotFleetRequestDict",
    "ActionRequestSpotInstancesRequest",
    "ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi",
    "ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict",
    "ActionRequestSpotInstancesRequestDict",
    "ActionResetAddressAttributeRequest",
    "ActionResetAddressAttributeRequestDict",
    "ActionResetEbsDefaultKmsKeyIdRequest",
    "ActionResetEbsDefaultKmsKeyIdRequestDict",
    "ActionResetFpgaImageAttributeRequest",
    "ActionResetFpgaImageAttributeRequestDict",
    "ActionResetImageAttributeRequest",
    "ActionResetImageAttributeRequestDict",
    "ActionResetInstanceAttributeRequest",
    "ActionResetInstanceAttributeRequestDict",
    "ActionResetNetworkInterfaceAttributeRequest",
    "ActionResetNetworkInterfaceAttributeRequestDict",
    "ActionResetSnapshotAttributeRequest",
    "ActionResetSnapshotAttributeRequestDict",
    "ActionRestoreAddressToClassicRequest",
    "ActionRestoreAddressToClassicRequestDict",
    "ActionRestoreImageFromRecycleBinRequest",
    "ActionRestoreImageFromRecycleBinRequestDict",
    "ActionRestoreManagedPrefixListVersionRequest",
    "ActionRestoreManagedPrefixListVersionRequestDict",
    "ActionRestoreSnapshotFromRecycleBinRequest",
    "ActionRestoreSnapshotFromRecycleBinRequestDict",
    "ActionRestoreSnapshotTierRequest",
    "ActionRestoreSnapshotTierRequestDict",
    "ActionRestoreVolumeFromRecycleBinRequest",
    "ActionRestoreVolumeFromRecycleBinRequestDict",
    "ActionRevokeClientVpnIngressRequest",
    "ActionRevokeClientVpnIngressRequestDict",
    "ActionRevokeSecurityGroupEgressRequest",
    "ActionRevokeSecurityGroupEgressRequestDict",
    "ActionRevokeSecurityGroupIngressRequest",
    "ActionRevokeSecurityGroupIngressRequestDict",
    "ActionRunInstancesRequest",
    "ActionRunInstancesRequestDict",
    "ActionRunScheduledInstancesRequest",
    "ActionRunScheduledInstancesRequestDict",
    "ActionSearchLocalGatewayRoutesRequest",
    "ActionSearchLocalGatewayRoutesRequestDict",
    "ActionSearchTransitGatewayMulticastGroupsRequest",
    "ActionSearchTransitGatewayMulticastGroupsRequestDict",
    "ActionSearchTransitGatewayRoutesRequest",
    "ActionSearchTransitGatewayRoutesRequestDict",
    "ActionSendDiagnosticInterruptRequest",
    "ActionSendDiagnosticInterruptRequestDict",
    "ActionStartDeclarativePoliciesReportRequest",
    "ActionStartDeclarativePoliciesReportRequestDict",
    "ActionStartInstancesRequest",
    "ActionStartInstancesRequestDict",
    "ActionStartNetworkInsightsAccessScopeAnalysisRequest",
    "ActionStartNetworkInsightsAccessScopeAnalysisRequestDict",
    "ActionStartNetworkInsightsAnalysisRequest",
    "ActionStartNetworkInsightsAnalysisRequestDict",
    "ActionStartVpcEndpointServicePrivateDnsVerificationRequest",
    "ActionStartVpcEndpointServicePrivateDnsVerificationRequestDict",
    "ActionStopInstancesRequest",
    "ActionStopInstancesRequestDict",
    "ActionTerminateClientVpnConnectionsRequest",
    "ActionTerminateClientVpnConnectionsRequestDict",
    "ActionTerminateInstancesRequest",
    "ActionTerminateInstancesRequestDict",
    "ActionUnassignIpv6AddressesRequest",
    "ActionUnassignIpv6AddressesRequestDict",
    "ActionUnassignPrivateIpAddressesRequest",
    "ActionUnassignPrivateIpAddressesRequestDict",
    "ActionUnassignPrivateNatGatewayAddressRequest",
    "ActionUnassignPrivateNatGatewayAddressRequestDict",
    "ActionUnlockSnapshotRequest",
    "ActionUnlockSnapshotRequestDict",
    "ActionUnmonitorInstancesRequest",
    "ActionUnmonitorInstancesRequestDict",
    "ActionUpdateCapacityManagerMonitoredTagKeysRequest",
    "ActionUpdateCapacityManagerMonitoredTagKeysRequestDict",
    "ActionUpdateCapacityManagerOrganizationsAccessRequest",
    "ActionUpdateCapacityManagerOrganizationsAccessRequestDict",
    "ActionUpdateInterruptibleCapacityReservationAllocationRequest",
    "ActionUpdateInterruptibleCapacityReservationAllocationRequestDict",
    "ActionUpdateSecurityGroupRuleDescriptionsEgressRequest",
    "ActionUpdateSecurityGroupRuleDescriptionsEgressRequestDict",
    "ActionUpdateSecurityGroupRuleDescriptionsIngressRequest",
    "ActionUpdateSecurityGroupRuleDescriptionsIngressRequestDict",
    "ActionValidateSecurityGroupQuotasForInterfaceRequest",
    "ActionValidateSecurityGroupQuotasForInterfaceRequestDict",
    "ActionWithdrawByoipCidrRequest",
    "ActionWithdrawByoipCidrRequestDict",
    "ActiveInstance",
    "ActiveInstanceDict",
    "ActiveVpnTunnelStatus",
    "ActiveVpnTunnelStatusDict",
    "AddIpamOperatingRegion",
    "AddIpamOperatingRegionDict",
    "AddIpamOrganizationalUnitExclusion",
    "AddIpamOrganizationalUnitExclusionDict",
    "AddPrefixListEntry",
    "AddPrefixListEntryDict",
    "AddedPrincipal",
    "AddedPrincipalDict",
    "AdditionalDetail",
    "AdditionalDetailDict",
    "Address",
    "AddressAttribute",
    "AddressAttributeDict",
    "AddressDict",
    "AddressTransfer",
    "AddressTransferDict",
    "AdvertiseByoipCidrRequest",
    "AdvertiseByoipCidrRequestDict",
    "AdvertiseByoipCidrResult",
    "AdvertiseByoipCidrResultDict",
    "AllocateAddressRequest",
    "AllocateAddressRequestDict",
    "AllocateAddressResult",
    "AllocateAddressResultDict",
    "AllocateHostsRequest",
    "AllocateHostsRequestDict",
    "AllocateHostsResult",
    "AllocateHostsResultDict",
    "AllocateIpamPoolCidrRequest",
    "AllocateIpamPoolCidrRequestDict",
    "AllocateIpamPoolCidrResult",
    "AllocateIpamPoolCidrResultDict",
    "AllowedPrincipal",
    "AllowedPrincipalDict",
    "AlternatePathHint",
    "AlternatePathHintDict",
    "AnalysisAclRule",
    "AnalysisAclRuleDict",
    "AnalysisComponent",
    "AnalysisComponentDict",
    "AnalysisLoadBalancerListener",
    "AnalysisLoadBalancerListenerDict",
    "AnalysisLoadBalancerTarget",
    "AnalysisLoadBalancerTargetDict",
    "AnalysisPacketHeader",
    "AnalysisPacketHeaderDict",
    "AnalysisRouteTableRoute",
    "AnalysisRouteTableRouteDict",
    "AnalysisSecurityGroupRule",
    "AnalysisSecurityGroupRuleDict",
    "AnalysisTransitGatewayPolicyTableEntry",
    "AnalysisTransitGatewayPolicyTableEntryDict",
    "ApplicationStatus",
    "ApplicationStatusCheckAssociationObject",
    "ApplicationStatusCheckAssociationObjectDict",
    "ApplicationStatusCheckResponseObject",
    "ApplicationStatusCheckResponseObjectDict",
    "ApplicationStatusDetail",
    "ApplicationStatusDetailDict",
    "ApplicationStatusDict",
    "ApplicationStatusReason",
    "ApplicationStatusReasonDict",
    "ApplicationStatusSummary",
    "ApplicationStatusSummaryAmazonElasticComputeCloudOperationsApi",
    "ApplicationStatusSummaryAmazonElasticComputeCloudOperationsApiDict",
    "ApplicationStatusSummaryDict",
    "ApplicationStatusesResponseType",
    "ApplicationStatusesResponseTypeDict",
    "ApplySecurityGroupsToClientVpnTargetNetworkRequest",
    "ApplySecurityGroupsToClientVpnTargetNetworkRequestDict",
    "ApplySecurityGroupsToClientVpnTargetNetworkResult",
    "ApplySecurityGroupsToClientVpnTargetNetworkResultDict",
    "AsnAssociation",
    "AsnAssociationAmazonElasticComputeCloudOperationsApi",
    "AsnAssociationAmazonElasticComputeCloudOperationsApiDict",
    "AsnAssociationDict",
    "AsnAuthorizationContext",
    "AsnAuthorizationContextDict",
    "AssignIpv6AddressesRequest",
    "AssignIpv6AddressesRequestDict",
    "AssignIpv6AddressesResult",
    "AssignIpv6AddressesResultDict",
    "AssignPrivateIpAddressesRequest",
    "AssignPrivateIpAddressesRequestDict",
    "AssignPrivateIpAddressesResult",
    "AssignPrivateIpAddressesResultDict",
    "AssignPrivateNatGatewayAddressRequest",
    "AssignPrivateNatGatewayAddressRequestDict",
    "AssignPrivateNatGatewayAddressResult",
    "AssignPrivateNatGatewayAddressResultDict",
    "AssignedPrivateIpAddress",
    "AssignedPrivateIpAddressDict",
    "AssociateAddressRequest",
    "AssociateAddressRequestDict",
    "AssociateAddressResult",
    "AssociateAddressResultDict",
    "AssociateApplicationStatusCheckRequest",
    "AssociateApplicationStatusCheckRequestDict",
    "AssociateApplicationStatusCheckResult",
    "AssociateApplicationStatusCheckResultDict",
    "AssociateCapacityReservationBillingOwnerRequest",
    "AssociateCapacityReservationBillingOwnerRequestDict",
    "AssociateCapacityReservationBillingOwnerResult",
    "AssociateCapacityReservationBillingOwnerResultDict",
    "AssociateClientVpnTargetNetworkRequest",
    "AssociateClientVpnTargetNetworkRequestDict",
    "AssociateClientVpnTargetNetworkResult",
    "AssociateClientVpnTargetNetworkResultDict",
    "AssociateDhcpOptionsRequest",
    "AssociateDhcpOptionsRequestDict",
    "AssociateEnclaveCertificateIamRoleRequest",
    "AssociateEnclaveCertificateIamRoleRequestDict",
    "AssociateEnclaveCertificateIamRoleResult",
    "AssociateEnclaveCertificateIamRoleResultDict",
    "AssociateIamInstanceProfileRequest",
    "AssociateIamInstanceProfileRequestDict",
    "AssociateIamInstanceProfileResult",
    "AssociateIamInstanceProfileResultDict",
    "AssociateInstanceEventWindowRequest",
    "AssociateInstanceEventWindowRequestDict",
    "AssociateInstanceEventWindowResult",
    "AssociateInstanceEventWindowResultDict",
    "AssociateIpamByoasnRequest",
    "AssociateIpamByoasnRequestDict",
    "AssociateIpamByoasnResult",
    "AssociateIpamByoasnResultDict",
    "AssociateIpamResourceDiscoveryRequest",
    "AssociateIpamResourceDiscoveryRequestDict",
    "AssociateIpamResourceDiscoveryResult",
    "AssociateIpamResourceDiscoveryResultDict",
    "AssociateNatGatewayAddressRequest",
    "AssociateNatGatewayAddressRequestDict",
    "AssociateNatGatewayAddressResult",
    "AssociateNatGatewayAddressResultDict",
    "AssociateRouteServerRequest",
    "AssociateRouteServerRequestDict",
    "AssociateRouteServerResult",
    "AssociateRouteServerResultDict",
    "AssociateRouteTableRequest",
    "AssociateRouteTableRequestDict",
    "AssociateRouteTableResult",
    "AssociateRouteTableResultDict",
    "AssociateSecurityGroupVpcRequest",
    "AssociateSecurityGroupVpcRequestDict",
    "AssociateSecurityGroupVpcResult",
    "AssociateSecurityGroupVpcResultDict",
    "AssociateSubnetCidrBlockRequest",
    "AssociateSubnetCidrBlockRequestDict",
    "AssociateSubnetCidrBlockResult",
    "AssociateSubnetCidrBlockResultDict",
    "AssociateTransitGatewayMulticastDomainRequest",
    "AssociateTransitGatewayMulticastDomainRequestDict",
    "AssociateTransitGatewayMulticastDomainResult",
    "AssociateTransitGatewayMulticastDomainResultDict",
    "AssociateTransitGatewayPolicyTableRequest",
    "AssociateTransitGatewayPolicyTableRequestDict",
    "AssociateTransitGatewayPolicyTableResult",
    "AssociateTransitGatewayPolicyTableResultDict",
    "AssociateTransitGatewayRouteTableRequest",
    "AssociateTransitGatewayRouteTableRequestDict",
    "AssociateTransitGatewayRouteTableResult",
    "AssociateTransitGatewayRouteTableResultDict",
    "AssociateTrunkInterfaceRequest",
    "AssociateTrunkInterfaceRequestDict",
    "AssociateTrunkInterfaceResult",
    "AssociateTrunkInterfaceResultDict",
    "AssociateVpcCidrBlockRequest",
    "AssociateVpcCidrBlockRequestDict",
    "AssociateVpcCidrBlockResult",
    "AssociateVpcCidrBlockResultDict",
    "AssociatedRole",
    "AssociatedRoleDict",
    "AssociatedTargetNetwork",
    "AssociatedTargetNetworkDict",
    "AssociationStatus",
    "AssociationStatusDict",
    "AthenaIntegration",
    "AthenaIntegrationDict",
    "AttachClassicLinkVpcRequest",
    "AttachClassicLinkVpcRequestDict",
    "AttachClassicLinkVpcResult",
    "AttachClassicLinkVpcResultDict",
    "AttachImageWatermarkRequest",
    "AttachImageWatermarkRequestDict",
    "AttachImageWatermarkResult",
    "AttachImageWatermarkResultDict",
    "AttachInternetGatewayRequest",
    "AttachInternetGatewayRequestDict",
    "AttachNetworkInterfaceRequest",
    "AttachNetworkInterfaceRequestDict",
    "AttachNetworkInterfaceResult",
    "AttachNetworkInterfaceResultDict",
    "AttachVerifiedAccessTrustProviderRequest",
    "AttachVerifiedAccessTrustProviderRequestDict",
    "AttachVerifiedAccessTrustProviderResult",
    "AttachVerifiedAccessTrustProviderResultDict",
    "AttachVolumeRequest",
    "AttachVolumeRequestDict",
    "AttachVpnGatewayRequest",
    "AttachVpnGatewayRequestDict",
    "AttachVpnGatewayResult",
    "AttachVpnGatewayResultDict",
    "AttachmentEnaSrdSpecification",
    "AttachmentEnaSrdSpecificationDict",
    "AttachmentEnaSrdUdpSpecification",
    "AttachmentEnaSrdUdpSpecificationDict",
    "AttributeBooleanValue",
    "AttributeBooleanValueDict",
    "AttributeSummary",
    "AttributeSummaryDict",
    "AttributeValue",
    "AttributeValueDict",
    "AuthException",
    "AuthExceptionDict",
    "AuthExceptionError",
    "AuthExceptionErrorDict",
    "AuthorizationRule",
    "AuthorizationRuleDict",
    "AuthorizeClientVpnIngressRequest",
    "AuthorizeClientVpnIngressRequestDict",
    "AuthorizeClientVpnIngressResult",
    "AuthorizeClientVpnIngressResultDict",
    "AuthorizeSecurityGroupEgressRequest",
    "AuthorizeSecurityGroupEgressRequestDict",
    "AuthorizeSecurityGroupEgressResult",
    "AuthorizeSecurityGroupEgressResultDict",
    "AuthorizeSecurityGroupIngressRequest",
    "AuthorizeSecurityGroupIngressRequestDict",
    "AuthorizeSecurityGroupIngressResult",
    "AuthorizeSecurityGroupIngressResultDict",
    "AvailabilityZone",
    "AvailabilityZoneAddress",
    "AvailabilityZoneAddressDict",
    "AvailabilityZoneDict",
    "AvailabilityZoneGeography",
    "AvailabilityZoneGeographyDict",
    "AvailabilityZoneMessage",
    "AvailabilityZoneMessageDict",
    "AvailabilityZoneSubGeography",
    "AvailabilityZoneSubGeographyDict",
    "AvailableCapacity",
    "AvailableCapacityDict",
    "BaselineEbsBandwidthMbps",
    "BaselineEbsBandwidthMbpsDict",
    "BaselineEbsBandwidthMbpsRequest",
    "BaselineEbsBandwidthMbpsRequestDict",
    "BaselinePerformanceFactors",
    "BaselinePerformanceFactorsDict",
    "BaselinePerformanceFactorsRequest",
    "BaselinePerformanceFactorsRequestDict",
    "BatchModifyIpamRoutingPolicyRegistrationsRequest",
    "BatchModifyIpamRoutingPolicyRegistrationsRequestDict",
    "BatchModifyIpamRoutingPolicyRegistrationsResult",
    "BatchModifyIpamRoutingPolicyRegistrationsResultDict",
    "BlockDeviceMapping",
    "BlockDeviceMappingDict",
    "BlockDeviceMappingResponse",
    "BlockDeviceMappingResponseDict",
    "BlockPublicAccessStates",
    "BlockPublicAccessStatesDict",
    "BundleInstanceRequest",
    "BundleInstanceRequestDict",
    "BundleInstanceResult",
    "BundleInstanceResultDict",
    "BundleTask",
    "BundleTaskDict",
    "BundleTaskError",
    "BundleTaskErrorDict",
    "Byoasn",
    "ByoasnDict",
    "ByoipCidr",
    "ByoipCidrDict",
    "CancelBundleTaskRequest",
    "CancelBundleTaskRequestDict",
    "CancelBundleTaskResult",
    "CancelBundleTaskResultDict",
    "CancelCapacityReservationFleetError",
    "CancelCapacityReservationFleetErrorDict",
    "CancelCapacityReservationFleetsRequest",
    "CancelCapacityReservationFleetsRequestDict",
    "CancelCapacityReservationFleetsResult",
    "CancelCapacityReservationFleetsResultDict",
    "CancelCapacityReservationRequest",
    "CancelCapacityReservationRequestDict",
    "CancelCapacityReservationResult",
    "CancelCapacityReservationResultDict",
    "CancelConversionRequest",
    "CancelConversionRequestDict",
    "CancelDeclarativePoliciesReportRequest",
    "CancelDeclarativePoliciesReportRequestDict",
    "CancelDeclarativePoliciesReportResult",
    "CancelDeclarativePoliciesReportResultDict",
    "CancelExportTaskRequest",
    "CancelExportTaskRequestDict",
    "CancelImageLaunchPermissionRequest",
    "CancelImageLaunchPermissionRequestDict",
    "CancelImageLaunchPermissionResult",
    "CancelImageLaunchPermissionResultDict",
    "CancelImportTaskRequest",
    "CancelImportTaskRequestDict",
    "CancelImportTaskResult",
    "CancelImportTaskResultDict",
    "CancelReservedInstancesListingRequest",
    "CancelReservedInstancesListingRequestDict",
    "CancelReservedInstancesListingResult",
    "CancelReservedInstancesListingResultDict",
    "CancelSpotFleetRequestsError",
    "CancelSpotFleetRequestsErrorDict",
    "CancelSpotFleetRequestsErrorItem",
    "CancelSpotFleetRequestsErrorItemDict",
    "CancelSpotFleetRequestsRequest",
    "CancelSpotFleetRequestsRequestDict",
    "CancelSpotFleetRequestsResponse",
    "CancelSpotFleetRequestsResponseDict",
    "CancelSpotFleetRequestsSuccessItem",
    "CancelSpotFleetRequestsSuccessItemDict",
    "CancelSpotInstanceRequestsRequest",
    "CancelSpotInstanceRequestsRequestDict",
    "CancelSpotInstanceRequestsResult",
    "CancelSpotInstanceRequestsResultDict",
    "CancellationTerms",
    "CancellationTermsDict",
    "CancelledSpotInstanceRequest",
    "CancelledSpotInstanceRequestDict",
    "CapacityAllocation",
    "CapacityAllocationDict",
    "CapacityAllocationMetadataEntry",
    "CapacityAllocationMetadataEntryDict",
    "CapacityBlock",
    "CapacityBlockDict",
    "CapacityBlockExtension",
    "CapacityBlockExtensionDict",
    "CapacityBlockExtensionOffering",
    "CapacityBlockExtensionOfferingDict",
    "CapacityBlockOffering",
    "CapacityBlockOfferingDict",
    "CapacityBlockStatus",
    "CapacityBlockStatusDict",
    "CapacityManagerCondition",
    "CapacityManagerConditionDict",
    "CapacityManagerDataExportResponse",
    "CapacityManagerDataExportResponseDict",
    "CapacityManagerDimension",
    "CapacityManagerDimensionDict",
    "CapacityManagerMonitoredTagKey",
    "CapacityManagerMonitoredTagKeyDict",
    "CapacityManagerSupportabilityScore",
    "CapacityManagerSupportabilityScoreDict",
    "CapacityManagerTagDimension",
    "CapacityManagerTagDimensionDict",
    "CapacityReservation",
    "CapacityReservationAdjustmentDetails",
    "CapacityReservationAdjustmentDetailsDict",
    "CapacityReservationAmazonElasticComputeCloudOperationsApi",
    "CapacityReservationAmazonElasticComputeCloudOperationsApiDict",
    "CapacityReservationBillingRequest",
    "CapacityReservationBillingRequestDict",
    "CapacityReservationCancellationQuote",
    "CapacityReservationCancellationQuoteDict",
    "CapacityReservationCommitmentInfo",
    "CapacityReservationCommitmentInfoDict",
    "CapacityReservationConfiguration",
    "CapacityReservationConfigurationDict",
    "CapacityReservationDict",
    "CapacityReservationFleet",
    "CapacityReservationFleetCancellationState",
    "CapacityReservationFleetCancellationStateDict",
    "CapacityReservationFleetDict",
    "CapacityReservationGroup",
    "CapacityReservationGroupDict",
    "CapacityReservationInfo",
    "CapacityReservationInfoDict",
    "CapacityReservationModificationQuote",
    "CapacityReservationModificationQuoteDict",
    "CapacityReservationOptions",
    "CapacityReservationOptionsDict",
    "CapacityReservationOptionsRequest",
    "CapacityReservationOptionsRequestDict",
    "CapacityReservationSpecification",
    "CapacityReservationSpecificationDict",
    "CapacityReservationSpecificationResponse",
    "CapacityReservationSpecificationResponseDict",
    "CapacityReservationStatus",
    "CapacityReservationStatusDict",
    "CapacityReservationTarget",
    "CapacityReservationTargetDict",
    "CapacityReservationTargetResponse",
    "CapacityReservationTargetResponseDict",
    "CapacityReservationTopology",
    "CapacityReservationTopologyDict",
    "CarrierGateway",
    "CarrierGatewayDict",
    "CertificateAuthentication",
    "CertificateAuthenticationDict",
    "CertificateAuthenticationRequest",
    "CertificateAuthenticationRequestDict",
    "CidrAuthorizationContext",
    "CidrAuthorizationContextDict",
    "CidrBlock",
    "CidrBlockDict",
    "ClassicLinkDnsSupport",
    "ClassicLinkDnsSupportDict",
    "ClassicLinkInstance",
    "ClassicLinkInstanceDict",
    "ClassicLoadBalancer",
    "ClassicLoadBalancerDict",
    "ClassicLoadBalancersConfig",
    "ClassicLoadBalancersConfigDict",
    "ClientCertificateRevocationListStatus",
    "ClientCertificateRevocationListStatusDict",
    "ClientConnectOptions",
    "ClientConnectOptionsDict",
    "ClientConnectResponseOptions",
    "ClientConnectResponseOptionsDict",
    "ClientData",
    "ClientDataDict",
    "ClientLoginBannerOptions",
    "ClientLoginBannerOptionsDict",
    "ClientLoginBannerResponseOptions",
    "ClientLoginBannerResponseOptionsDict",
    "ClientRouteEnforcementOptions",
    "ClientRouteEnforcementOptionsDict",
    "ClientRouteEnforcementResponseOptions",
    "ClientRouteEnforcementResponseOptionsDict",
    "ClientVpnAuthentication",
    "ClientVpnAuthenticationDict",
    "ClientVpnAuthenticationRequest",
    "ClientVpnAuthenticationRequestDict",
    "ClientVpnAuthorizationRuleStatus",
    "ClientVpnAuthorizationRuleStatusDict",
    "ClientVpnConnection",
    "ClientVpnConnectionDict",
    "ClientVpnConnectionStatus",
    "ClientVpnConnectionStatusDict",
    "ClientVpnEndpoint",
    "ClientVpnEndpointAttributeStatus",
    "ClientVpnEndpointAttributeStatusDict",
    "ClientVpnEndpointDict",
    "ClientVpnEndpointStatus",
    "ClientVpnEndpointStatusDict",
    "ClientVpnRoute",
    "ClientVpnRouteDict",
    "ClientVpnRouteStatus",
    "ClientVpnRouteStatusDict",
    "ClientVpnTrustProvider",
    "ClientVpnTrustProviderDict",
    "ClientVpnTrustProviderRequest",
    "ClientVpnTrustProviderRequestDict",
    "CloudWatchLogOptions",
    "CloudWatchLogOptionsDict",
    "CloudWatchLogOptionsSpecification",
    "CloudWatchLogOptionsSpecificationDict",
    "CoipAddressUsage",
    "CoipAddressUsageDict",
    "CoipCidr",
    "CoipCidrDict",
    "CoipPool",
    "CoipPoolDict",
    "ConfirmProductInstanceRequest",
    "ConfirmProductInstanceRequestDict",
    "ConfirmProductInstanceResult",
    "ConfirmProductInstanceResultDict",
    "ConnectionLogOptions",
    "ConnectionLogOptionsDict",
    "ConnectionLogResponseOptions",
    "ConnectionLogResponseOptionsDict",
    "ConnectionNotification",
    "ConnectionNotificationDict",
    "ConnectionTrackingConfiguration",
    "ConnectionTrackingConfigurationDict",
    "ConnectionTrackingSpecification",
    "ConnectionTrackingSpecificationDict",
    "ConnectionTrackingSpecificationRequest",
    "ConnectionTrackingSpecificationRequestDict",
    "ConnectionTrackingSpecificationResponse",
    "ConnectionTrackingSpecificationResponseDict",
    "ConversionTask",
    "ConversionTaskAmazonElasticComputeCloudOperationsApi",
    "ConversionTaskAmazonElasticComputeCloudOperationsApiDict",
    "ConversionTaskDict",
    "CopyFpgaImageRequest",
    "CopyFpgaImageRequestDict",
    "CopyFpgaImageResult",
    "CopyFpgaImageResultDict",
    "CopyImageRequest",
    "CopyImageRequestDict",
    "CopyImageResult",
    "CopyImageResultDict",
    "CopySnapshotRequest",
    "CopySnapshotRequestDict",
    "CopySnapshotResult",
    "CopySnapshotResultDict",
    "CopyVolumesRequest",
    "CopyVolumesRequestDict",
    "CopyVolumesResult",
    "CopyVolumesResultDict",
    "CpuOptions",
    "CpuOptionsDict",
    "CpuOptionsRequest",
    "CpuOptionsRequestDict",
    "CpuPerformanceFactor",
    "CpuPerformanceFactorDict",
    "CpuPerformanceFactorRequest",
    "CpuPerformanceFactorRequestDict",
    "CreateApplicationStatusCheckRequest",
    "CreateApplicationStatusCheckRequestDict",
    "CreateApplicationStatusCheckResult",
    "CreateApplicationStatusCheckResultDict",
    "CreateCapacityManagerDataExportRequest",
    "CreateCapacityManagerDataExportRequestDict",
    "CreateCapacityManagerDataExportResult",
    "CreateCapacityManagerDataExportResultDict",
    "CreateCapacityReservationBySplittingRequest",
    "CreateCapacityReservationBySplittingRequestDict",
    "CreateCapacityReservationBySplittingResult",
    "CreateCapacityReservationBySplittingResultDict",
    "CreateCapacityReservationCancellationQuoteRequest",
    "CreateCapacityReservationCancellationQuoteRequestDict",
    "CreateCapacityReservationCancellationQuoteResult",
    "CreateCapacityReservationCancellationQuoteResultDict",
    "CreateCapacityReservationDateChangeQuoteRequest",
    "CreateCapacityReservationDateChangeQuoteRequestDict",
    "CreateCapacityReservationDateChangeQuoteResult",
    "CreateCapacityReservationDateChangeQuoteResultDict",
    "CreateCapacityReservationFleetRequest",
    "CreateCapacityReservationFleetRequestDict",
    "CreateCapacityReservationFleetResult",
    "CreateCapacityReservationFleetResultDict",
    "CreateCapacityReservationRequest",
    "CreateCapacityReservationRequestDict",
    "CreateCapacityReservationResult",
    "CreateCapacityReservationResultDict",
    "CreateCarrierGatewayRequest",
    "CreateCarrierGatewayRequestDict",
    "CreateCarrierGatewayResult",
    "CreateCarrierGatewayResultDict",
    "CreateClientVpnEndpointRequest",
    "CreateClientVpnEndpointRequestDict",
    "CreateClientVpnEndpointResult",
    "CreateClientVpnEndpointResultDict",
    "CreateClientVpnRouteRequest",
    "CreateClientVpnRouteRequestDict",
    "CreateClientVpnRouteResult",
    "CreateClientVpnRouteResultDict",
    "CreateCoipCidrRequest",
    "CreateCoipCidrRequestDict",
    "CreateCoipCidrResult",
    "CreateCoipCidrResultDict",
    "CreateCoipPoolRequest",
    "CreateCoipPoolRequestDict",
    "CreateCoipPoolResult",
    "CreateCoipPoolResultDict",
    "CreateCustomerGatewayRequest",
    "CreateCustomerGatewayRequestDict",
    "CreateCustomerGatewayResult",
    "CreateCustomerGatewayResultDict",
    "CreateDefaultSubnetRequest",
    "CreateDefaultSubnetRequestDict",
    "CreateDefaultSubnetResult",
    "CreateDefaultSubnetResultDict",
    "CreateDefaultVpcRequest",
    "CreateDefaultVpcRequestDict",
    "CreateDefaultVpcResult",
    "CreateDefaultVpcResultDict",
    "CreateDelegateMacVolumeOwnershipTaskRequest",
    "CreateDelegateMacVolumeOwnershipTaskRequestDict",
    "CreateDelegateMacVolumeOwnershipTaskResult",
    "CreateDelegateMacVolumeOwnershipTaskResultDict",
    "CreateDhcpOptionsRequest",
    "CreateDhcpOptionsRequestDict",
    "CreateDhcpOptionsResult",
    "CreateDhcpOptionsResultDict",
    "CreateEgressOnlyInternetGatewayRequest",
    "CreateEgressOnlyInternetGatewayRequestDict",
    "CreateEgressOnlyInternetGatewayResult",
    "CreateEgressOnlyInternetGatewayResultDict",
    "CreateFleetError",
    "CreateFleetErrorDict",
    "CreateFleetInstance",
    "CreateFleetInstanceDict",
    "CreateFleetRequest",
    "CreateFleetRequestDict",
    "CreateFleetResult",
    "CreateFleetResultDict",
    "CreateFlowLogsRequest",
    "CreateFlowLogsRequestDict",
    "CreateFlowLogsResult",
    "CreateFlowLogsResultDict",
    "CreateFpgaImageRequest",
    "CreateFpgaImageRequestDict",
    "CreateFpgaImageResult",
    "CreateFpgaImageResultDict",
    "CreateImageRequest",
    "CreateImageRequestDict",
    "CreateImageResult",
    "CreateImageResultDict",
    "CreateImageUsageReportRequest",
    "CreateImageUsageReportRequestDict",
    "CreateImageUsageReportResult",
    "CreateImageUsageReportResultDict",
    "CreateInstanceConnectEndpointRequest",
    "CreateInstanceConnectEndpointRequestDict",
    "CreateInstanceConnectEndpointResult",
    "CreateInstanceConnectEndpointResultDict",
    "CreateInstanceEventWindowRequest",
    "CreateInstanceEventWindowRequestDict",
    "CreateInstanceEventWindowResult",
    "CreateInstanceEventWindowResultDict",
    "CreateInstanceExportTaskRequest",
    "CreateInstanceExportTaskRequestDict",
    "CreateInstanceExportTaskResult",
    "CreateInstanceExportTaskResultDict",
    "CreateInternetGatewayRequest",
    "CreateInternetGatewayRequestDict",
    "CreateInternetGatewayResult",
    "CreateInternetGatewayResultDict",
    "CreateInterruptibleCapacityReservationAllocationRequest",
    "CreateInterruptibleCapacityReservationAllocationRequestDict",
    "CreateInterruptibleCapacityReservationAllocationResult",
    "CreateInterruptibleCapacityReservationAllocationResultDict",
    "CreateIpamExternalResourceVerificationTokenRequest",
    "CreateIpamExternalResourceVerificationTokenRequestDict",
    "CreateIpamExternalResourceVerificationTokenResult",
    "CreateIpamExternalResourceVerificationTokenResultDict",
    "CreateIpamInternetRegistryAssociationRequest",
    "CreateIpamInternetRegistryAssociationRequestDict",
    "CreateIpamInternetRegistryAssociationResult",
    "CreateIpamInternetRegistryAssociationResultDict",
    "CreateIpamPolicyRequest",
    "CreateIpamPolicyRequestDict",
    "CreateIpamPolicyResult",
    "CreateIpamPolicyResultDict",
    "CreateIpamPoolRequest",
    "CreateIpamPoolRequestDict",
    "CreateIpamPoolResult",
    "CreateIpamPoolResultDict",
    "CreateIpamPrefixListResolverRequest",
    "CreateIpamPrefixListResolverRequestDict",
    "CreateIpamPrefixListResolverResult",
    "CreateIpamPrefixListResolverResultDict",
    "CreateIpamPrefixListResolverTargetRequest",
    "CreateIpamPrefixListResolverTargetRequestDict",
    "CreateIpamPrefixListResolverTargetResult",
    "CreateIpamPrefixListResolverTargetResultDict",
    "CreateIpamRequest",
    "CreateIpamRequestDict",
    "CreateIpamResourceDiscoveryRequest",
    "CreateIpamResourceDiscoveryRequestDict",
    "CreateIpamResourceDiscoveryResult",
    "CreateIpamResourceDiscoveryResultDict",
    "CreateIpamResult",
    "CreateIpamResultDict",
    "CreateIpamRoutingPolicyRegistrationRequest",
    "CreateIpamRoutingPolicyRegistrationRequestDict",
    "CreateIpamRoutingPolicyRegistrationResult",
    "CreateIpamRoutingPolicyRegistrationResultDict",
    "CreateIpamScopeRequest",
    "CreateIpamScopeRequestDict",
    "CreateIpamScopeResult",
    "CreateIpamScopeResultDict",
    "CreateKeyPairRequest",
    "CreateKeyPairRequestDict",
    "CreateLaunchTemplateRequest",
    "CreateLaunchTemplateRequestDict",
    "CreateLaunchTemplateResult",
    "CreateLaunchTemplateResultDict",
    "CreateLaunchTemplateVersionRequest",
    "CreateLaunchTemplateVersionRequestDict",
    "CreateLaunchTemplateVersionResult",
    "CreateLaunchTemplateVersionResultDict",
    "CreateLocalGatewayRouteRequest",
    "CreateLocalGatewayRouteRequestDict",
    "CreateLocalGatewayRouteResult",
    "CreateLocalGatewayRouteResultDict",
    "CreateLocalGatewayRouteTableRequest",
    "CreateLocalGatewayRouteTableRequestDict",
    "CreateLocalGatewayRouteTableResult",
    "CreateLocalGatewayRouteTableResultDict",
    "CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest",
    "CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict",
    "CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationResult",
    "CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationResultDict",
    "CreateLocalGatewayRouteTableVpcAssociationRequest",
    "CreateLocalGatewayRouteTableVpcAssociationRequestDict",
    "CreateLocalGatewayRouteTableVpcAssociationResult",
    "CreateLocalGatewayRouteTableVpcAssociationResultDict",
    "CreateLocalGatewayVirtualInterfaceGroupRequest",
    "CreateLocalGatewayVirtualInterfaceGroupRequestDict",
    "CreateLocalGatewayVirtualInterfaceGroupResult",
    "CreateLocalGatewayVirtualInterfaceGroupResultDict",
    "CreateLocalGatewayVirtualInterfaceRequest",
    "CreateLocalGatewayVirtualInterfaceRequestDict",
    "CreateLocalGatewayVirtualInterfaceResult",
    "CreateLocalGatewayVirtualInterfaceResultDict",
    "CreateMacSystemIntegrityProtectionModificationTaskRequest",
    "CreateMacSystemIntegrityProtectionModificationTaskRequestDict",
    "CreateMacSystemIntegrityProtectionModificationTaskResult",
    "CreateMacSystemIntegrityProtectionModificationTaskResultDict",
    "CreateManagedPrefixListRequest",
    "CreateManagedPrefixListRequestDict",
    "CreateManagedPrefixListResult",
    "CreateManagedPrefixListResultDict",
    "CreateNatGatewayRequest",
    "CreateNatGatewayRequestDict",
    "CreateNatGatewayResult",
    "CreateNatGatewayResultDict",
    "CreateNetworkAclEntryRequest",
    "CreateNetworkAclEntryRequestDict",
    "CreateNetworkAclRequest",
    "CreateNetworkAclRequestDict",
    "CreateNetworkAclResult",
    "CreateNetworkAclResultDict",
    "CreateNetworkInsightsAccessScopeRequest",
    "CreateNetworkInsightsAccessScopeRequestDict",
    "CreateNetworkInsightsAccessScopeResult",
    "CreateNetworkInsightsAccessScopeResultDict",
    "CreateNetworkInsightsPathRequest",
    "CreateNetworkInsightsPathRequestDict",
    "CreateNetworkInsightsPathResult",
    "CreateNetworkInsightsPathResultDict",
    "CreateNetworkInterfacePermissionRequest",
    "CreateNetworkInterfacePermissionRequestDict",
    "CreateNetworkInterfacePermissionResult",
    "CreateNetworkInterfacePermissionResultDict",
    "CreateNetworkInterfaceRequest",
    "CreateNetworkInterfaceRequestDict",
    "CreateNetworkInterfaceResult",
    "CreateNetworkInterfaceResultDict",
    "CreatePlacementGroupRequest",
    "CreatePlacementGroupRequestDict",
    "CreatePlacementGroupResult",
    "CreatePlacementGroupResultDict",
    "CreatePublicIpv4PoolRequest",
    "CreatePublicIpv4PoolRequestDict",
    "CreatePublicIpv4PoolResult",
    "CreatePublicIpv4PoolResultDict",
    "CreateReplaceRootVolumeTaskRequest",
    "CreateReplaceRootVolumeTaskRequestDict",
    "CreateReplaceRootVolumeTaskResult",
    "CreateReplaceRootVolumeTaskResultDict",
    "CreateReservedInstancesListingRequest",
    "CreateReservedInstancesListingRequestDict",
    "CreateReservedInstancesListingResult",
    "CreateReservedInstancesListingResultDict",
    "CreateRestoreImageTaskRequest",
    "CreateRestoreImageTaskRequestDict",
    "CreateRestoreImageTaskResult",
    "CreateRestoreImageTaskResultDict",
    "CreateRouteRequest",
    "CreateRouteRequestDict",
    "CreateRouteResult",
    "CreateRouteResultDict",
    "CreateRouteServerEndpointRequest",
    "CreateRouteServerEndpointRequestDict",
    "CreateRouteServerEndpointResult",
    "CreateRouteServerEndpointResultDict",
    "CreateRouteServerPeerRequest",
    "CreateRouteServerPeerRequestDict",
    "CreateRouteServerPeerResult",
    "CreateRouteServerPeerResultDict",
    "CreateRouteServerRequest",
    "CreateRouteServerRequestDict",
    "CreateRouteServerResult",
    "CreateRouteServerResultDict",
    "CreateRouteTableRequest",
    "CreateRouteTableRequestDict",
    "CreateRouteTableResult",
    "CreateRouteTableResultDict",
    "CreateSecondaryNetworkRequest",
    "CreateSecondaryNetworkRequestDict",
    "CreateSecondaryNetworkResult",
    "CreateSecondaryNetworkResultDict",
    "CreateSecondarySubnetRequest",
    "CreateSecondarySubnetRequestDict",
    "CreateSecondarySubnetResult",
    "CreateSecondarySubnetResultDict",
    "CreateSecurityGroupRequest",
    "CreateSecurityGroupRequestDict",
    "CreateSecurityGroupResult",
    "CreateSecurityGroupResultDict",
    "CreateSnapshotRequest",
    "CreateSnapshotRequestDict",
    "CreateSnapshotsRequest",
    "CreateSnapshotsRequestDict",
    "CreateSnapshotsResult",
    "CreateSnapshotsResultDict",
    "CreateSpotDatafeedSubscriptionRequest",
    "CreateSpotDatafeedSubscriptionRequestDict",
    "CreateSpotDatafeedSubscriptionResult",
    "CreateSpotDatafeedSubscriptionResultDict",
    "CreateStoreImageTaskRequest",
    "CreateStoreImageTaskRequestDict",
    "CreateStoreImageTaskResult",
    "CreateStoreImageTaskResultDict",
    "CreateSubnetCidrReservationRequest",
    "CreateSubnetCidrReservationRequestDict",
    "CreateSubnetCidrReservationResult",
    "CreateSubnetCidrReservationResultDict",
    "CreateSubnetRequest",
    "CreateSubnetRequestDict",
    "CreateSubnetResult",
    "CreateSubnetResultDict",
    "CreateTagsRequest",
    "CreateTagsRequestDict",
    "CreateTrafficMirrorFilterRequest",
    "CreateTrafficMirrorFilterRequestDict",
    "CreateTrafficMirrorFilterResult",
    "CreateTrafficMirrorFilterResultDict",
    "CreateTrafficMirrorFilterRuleRequest",
    "CreateTrafficMirrorFilterRuleRequestDict",
    "CreateTrafficMirrorFilterRuleResult",
    "CreateTrafficMirrorFilterRuleResultDict",
    "CreateTrafficMirrorSessionRequest",
    "CreateTrafficMirrorSessionRequestDict",
    "CreateTrafficMirrorSessionResult",
    "CreateTrafficMirrorSessionResultDict",
    "CreateTrafficMirrorTargetRequest",
    "CreateTrafficMirrorTargetRequestDict",
    "CreateTrafficMirrorTargetResult",
    "CreateTrafficMirrorTargetResultDict",
    "CreateTransitGatewayConnectPeerRequest",
    "CreateTransitGatewayConnectPeerRequestDict",
    "CreateTransitGatewayConnectPeerResult",
    "CreateTransitGatewayConnectPeerResultDict",
    "CreateTransitGatewayConnectRequest",
    "CreateTransitGatewayConnectRequestDict",
    "CreateTransitGatewayConnectRequestOptions",
    "CreateTransitGatewayConnectRequestOptionsDict",
    "CreateTransitGatewayConnectResult",
    "CreateTransitGatewayConnectResultDict",
    "CreateTransitGatewayMeteringPolicyEntryRequest",
    "CreateTransitGatewayMeteringPolicyEntryRequestDict",
    "CreateTransitGatewayMeteringPolicyEntryResult",
    "CreateTransitGatewayMeteringPolicyEntryResultDict",
    "CreateTransitGatewayMeteringPolicyRequest",
    "CreateTransitGatewayMeteringPolicyRequestDict",
    "CreateTransitGatewayMeteringPolicyResult",
    "CreateTransitGatewayMeteringPolicyResultDict",
    "CreateTransitGatewayMulticastDomainRequest",
    "CreateTransitGatewayMulticastDomainRequestDict",
    "CreateTransitGatewayMulticastDomainRequestOptions",
    "CreateTransitGatewayMulticastDomainRequestOptionsDict",
    "CreateTransitGatewayMulticastDomainResult",
    "CreateTransitGatewayMulticastDomainResultDict",
    "CreateTransitGatewayPeeringAttachmentRequest",
    "CreateTransitGatewayPeeringAttachmentRequestDict",
    "CreateTransitGatewayPeeringAttachmentRequestOptions",
    "CreateTransitGatewayPeeringAttachmentRequestOptionsDict",
    "CreateTransitGatewayPeeringAttachmentResult",
    "CreateTransitGatewayPeeringAttachmentResultDict",
    "CreateTransitGatewayPolicyTableEntryRequest",
    "CreateTransitGatewayPolicyTableEntryRequestDict",
    "CreateTransitGatewayPolicyTableEntryResult",
    "CreateTransitGatewayPolicyTableEntryResultDict",
    "CreateTransitGatewayPolicyTableRequest",
    "CreateTransitGatewayPolicyTableRequestDict",
    "CreateTransitGatewayPolicyTableResult",
    "CreateTransitGatewayPolicyTableResultDict",
    "CreateTransitGatewayPrefixListReferenceRequest",
    "CreateTransitGatewayPrefixListReferenceRequestDict",
    "CreateTransitGatewayPrefixListReferenceResult",
    "CreateTransitGatewayPrefixListReferenceResultDict",
    "CreateTransitGatewayRequest",
    "CreateTransitGatewayRequestDict",
    "CreateTransitGatewayResult",
    "CreateTransitGatewayResultDict",
    "CreateTransitGatewayRouteRequest",
    "CreateTransitGatewayRouteRequestDict",
    "CreateTransitGatewayRouteResult",
    "CreateTransitGatewayRouteResultDict",
    "CreateTransitGatewayRouteTableAnnouncementRequest",
    "CreateTransitGatewayRouteTableAnnouncementRequestDict",
    "CreateTransitGatewayRouteTableAnnouncementResult",
    "CreateTransitGatewayRouteTableAnnouncementResultDict",
    "CreateTransitGatewayRouteTableRequest",
    "CreateTransitGatewayRouteTableRequestDict",
    "CreateTransitGatewayRouteTableResult",
    "CreateTransitGatewayRouteTableResultDict",
    "CreateTransitGatewayVpcAttachmentRequest",
    "CreateTransitGatewayVpcAttachmentRequestDict",
    "CreateTransitGatewayVpcAttachmentRequestOptions",
    "CreateTransitGatewayVpcAttachmentRequestOptionsDict",
    "CreateTransitGatewayVpcAttachmentResult",
    "CreateTransitGatewayVpcAttachmentResultDict",
    "CreateVerifiedAccessEndpointCidrOptions",
    "CreateVerifiedAccessEndpointCidrOptionsDict",
    "CreateVerifiedAccessEndpointEniOptions",
    "CreateVerifiedAccessEndpointEniOptionsDict",
    "CreateVerifiedAccessEndpointLoadBalancerOptions",
    "CreateVerifiedAccessEndpointLoadBalancerOptionsDict",
    "CreateVerifiedAccessEndpointPortRange",
    "CreateVerifiedAccessEndpointPortRangeDict",
    "CreateVerifiedAccessEndpointRdsOptions",
    "CreateVerifiedAccessEndpointRdsOptionsDict",
    "CreateVerifiedAccessEndpointRequest",
    "CreateVerifiedAccessEndpointRequestDict",
    "CreateVerifiedAccessEndpointResult",
    "CreateVerifiedAccessEndpointResultDict",
    "CreateVerifiedAccessGroupRequest",
    "CreateVerifiedAccessGroupRequestDict",
    "CreateVerifiedAccessGroupResult",
    "CreateVerifiedAccessGroupResultDict",
    "CreateVerifiedAccessInstanceRequest",
    "CreateVerifiedAccessInstanceRequestDict",
    "CreateVerifiedAccessInstanceResult",
    "CreateVerifiedAccessInstanceResultDict",
    "CreateVerifiedAccessNativeApplicationOidcOptions",
    "CreateVerifiedAccessNativeApplicationOidcOptionsDict",
    "CreateVerifiedAccessTrustProviderDeviceOptions",
    "CreateVerifiedAccessTrustProviderDeviceOptionsDict",
    "CreateVerifiedAccessTrustProviderOidcOptions",
    "CreateVerifiedAccessTrustProviderOidcOptionsDict",
    "CreateVerifiedAccessTrustProviderRequest",
    "CreateVerifiedAccessTrustProviderRequestDict",
    "CreateVerifiedAccessTrustProviderResult",
    "CreateVerifiedAccessTrustProviderResultDict",
    "CreateVolumePermission",
    "CreateVolumePermissionDict",
    "CreateVolumePermissionModifications",
    "CreateVolumePermissionModificationsDict",
    "CreateVolumeRequest",
    "CreateVolumeRequestDict",
    "CreateVpcBlockPublicAccessExclusionRequest",
    "CreateVpcBlockPublicAccessExclusionRequestDict",
    "CreateVpcBlockPublicAccessExclusionResult",
    "CreateVpcBlockPublicAccessExclusionResultDict",
    "CreateVpcEncryptionControlRequest",
    "CreateVpcEncryptionControlRequestDict",
    "CreateVpcEncryptionControlResult",
    "CreateVpcEncryptionControlResultDict",
    "CreateVpcEndpointConnectionNotificationRequest",
    "CreateVpcEndpointConnectionNotificationRequestDict",
    "CreateVpcEndpointConnectionNotificationResult",
    "CreateVpcEndpointConnectionNotificationResultDict",
    "CreateVpcEndpointRequest",
    "CreateVpcEndpointRequestDict",
    "CreateVpcEndpointResult",
    "CreateVpcEndpointResultDict",
    "CreateVpcEndpointServiceConfigurationRequest",
    "CreateVpcEndpointServiceConfigurationRequestDict",
    "CreateVpcEndpointServiceConfigurationResult",
    "CreateVpcEndpointServiceConfigurationResultDict",
    "CreateVpcPeeringConnectionRequest",
    "CreateVpcPeeringConnectionRequestDict",
    "CreateVpcPeeringConnectionResult",
    "CreateVpcPeeringConnectionResultDict",
    "CreateVpcRequest",
    "CreateVpcRequestDict",
    "CreateVpcResult",
    "CreateVpcResultDict",
    "CreateVpnConcentratorRequest",
    "CreateVpnConcentratorRequestDict",
    "CreateVpnConcentratorResult",
    "CreateVpnConcentratorResultDict",
    "CreateVpnConnectionRequest",
    "CreateVpnConnectionRequestDict",
    "CreateVpnConnectionResult",
    "CreateVpnConnectionResultDict",
    "CreateVpnConnectionRouteRequest",
    "CreateVpnConnectionRouteRequestDict",
    "CreateVpnGatewayRequest",
    "CreateVpnGatewayRequestDict",
    "CreateVpnGatewayResult",
    "CreateVpnGatewayResultDict",
    "CreationDateCondition",
    "CreationDateConditionDict",
    "CreationDateConditionRequest",
    "CreationDateConditionRequestDict",
    "CreditSpecification",
    "CreditSpecificationDict",
    "CreditSpecificationRequest",
    "CreditSpecificationRequestDict",
    "CustomTagKeyValueRequestPair",
    "CustomTagKeyValueRequestPairDict",
    "CustomTagKeyValueResponsePair",
    "CustomTagKeyValueResponsePairDict",
    "CustomerGateway",
    "CustomerGatewayDict",
    "DataQuery",
    "DataQueryDict",
    "DataResponse",
    "DataResponseDict",
    "DeclarativePoliciesReport",
    "DeclarativePoliciesReportDict",
    "DefaultConnectionTrackingConfiguration",
    "DefaultConnectionTrackingConfigurationDict",
    "DeleteApplicationStatusCheckRequest",
    "DeleteApplicationStatusCheckRequestDict",
    "DeleteApplicationStatusCheckResult",
    "DeleteApplicationStatusCheckResultDict",
    "DeleteCapacityManagerDataExportRequest",
    "DeleteCapacityManagerDataExportRequestDict",
    "DeleteCapacityManagerDataExportResult",
    "DeleteCapacityManagerDataExportResultDict",
    "DeleteCarrierGatewayRequest",
    "DeleteCarrierGatewayRequestDict",
    "DeleteCarrierGatewayResult",
    "DeleteCarrierGatewayResultDict",
    "DeleteClientVpnEndpointAuthorizationPolicyRequest",
    "DeleteClientVpnEndpointAuthorizationPolicyRequestDict",
    "DeleteClientVpnEndpointAuthorizationPolicyResult",
    "DeleteClientVpnEndpointAuthorizationPolicyResultDict",
    "DeleteClientVpnEndpointRequest",
    "DeleteClientVpnEndpointRequestDict",
    "DeleteClientVpnEndpointResult",
    "DeleteClientVpnEndpointResultDict",
    "DeleteClientVpnRouteRequest",
    "DeleteClientVpnRouteRequestDict",
    "DeleteClientVpnRouteResult",
    "DeleteClientVpnRouteResultDict",
    "DeleteCoipCidrRequest",
    "DeleteCoipCidrRequestDict",
    "DeleteCoipCidrResult",
    "DeleteCoipCidrResultDict",
    "DeleteCoipPoolRequest",
    "DeleteCoipPoolRequestDict",
    "DeleteCoipPoolResult",
    "DeleteCoipPoolResultDict",
    "DeleteCustomerGatewayRequest",
    "DeleteCustomerGatewayRequestDict",
    "DeleteDhcpOptionsRequest",
    "DeleteDhcpOptionsRequestDict",
    "DeleteEgressOnlyInternetGatewayRequest",
    "DeleteEgressOnlyInternetGatewayRequestDict",
    "DeleteEgressOnlyInternetGatewayResult",
    "DeleteEgressOnlyInternetGatewayResultDict",
    "DeleteFleetError",
    "DeleteFleetErrorDict",
    "DeleteFleetErrorItem",
    "DeleteFleetErrorItemDict",
    "DeleteFleetSuccessItem",
    "DeleteFleetSuccessItemDict",
    "DeleteFleetsRequest",
    "DeleteFleetsRequestDict",
    "DeleteFleetsResult",
    "DeleteFleetsResultDict",
    "DeleteFlowLogsRequest",
    "DeleteFlowLogsRequestDict",
    "DeleteFlowLogsResult",
    "DeleteFlowLogsResultDict",
    "DeleteFpgaImageRequest",
    "DeleteFpgaImageRequestDict",
    "DeleteFpgaImageResult",
    "DeleteFpgaImageResultDict",
    "DeleteImageUsageReportRequest",
    "DeleteImageUsageReportRequestDict",
    "DeleteImageUsageReportResult",
    "DeleteImageUsageReportResultDict",
    "DeleteInstanceConnectEndpointRequest",
    "DeleteInstanceConnectEndpointRequestDict",
    "DeleteInstanceConnectEndpointResult",
    "DeleteInstanceConnectEndpointResultDict",
    "DeleteInstanceEventWindowRequest",
    "DeleteInstanceEventWindowRequestDict",
    "DeleteInstanceEventWindowResult",
    "DeleteInstanceEventWindowResultDict",
    "DeleteInternetGatewayRequest",
    "DeleteInternetGatewayRequestDict",
    "DeleteIpamExternalResourceVerificationTokenRequest",
    "DeleteIpamExternalResourceVerificationTokenRequestDict",
    "DeleteIpamExternalResourceVerificationTokenResult",
    "DeleteIpamExternalResourceVerificationTokenResultDict",
    "DeleteIpamInternetRegistryAssociationRequest",
    "DeleteIpamInternetRegistryAssociationRequestDict",
    "DeleteIpamInternetRegistryAssociationResult",
    "DeleteIpamInternetRegistryAssociationResultDict",
    "DeleteIpamPolicyRequest",
    "DeleteIpamPolicyRequestDict",
    "DeleteIpamPolicyResult",
    "DeleteIpamPolicyResultDict",
    "DeleteIpamPoolRequest",
    "DeleteIpamPoolRequestDict",
    "DeleteIpamPoolResult",
    "DeleteIpamPoolResultDict",
    "DeleteIpamPrefixListResolverRequest",
    "DeleteIpamPrefixListResolverRequestDict",
    "DeleteIpamPrefixListResolverResult",
    "DeleteIpamPrefixListResolverResultDict",
    "DeleteIpamPrefixListResolverTargetRequest",
    "DeleteIpamPrefixListResolverTargetRequestDict",
    "DeleteIpamPrefixListResolverTargetResult",
    "DeleteIpamPrefixListResolverTargetResultDict",
    "DeleteIpamRequest",
    "DeleteIpamRequestDict",
    "DeleteIpamResourceDiscoveryRequest",
    "DeleteIpamResourceDiscoveryRequestDict",
    "DeleteIpamResourceDiscoveryResult",
    "DeleteIpamResourceDiscoveryResultDict",
    "DeleteIpamResult",
    "DeleteIpamResultDict",
    "DeleteIpamRoutingPolicyRegistrationRequest",
    "DeleteIpamRoutingPolicyRegistrationRequestDict",
    "DeleteIpamRoutingPolicyRegistrationResult",
    "DeleteIpamRoutingPolicyRegistrationResultDict",
    "DeleteIpamScopeRequest",
    "DeleteIpamScopeRequestDict",
    "DeleteIpamScopeResult",
    "DeleteIpamScopeResultDict",
    "DeleteKeyPairRequest",
    "DeleteKeyPairRequestDict",
    "DeleteKeyPairResult",
    "DeleteKeyPairResultDict",
    "DeleteLaunchTemplateRequest",
    "DeleteLaunchTemplateRequestDict",
    "DeleteLaunchTemplateResult",
    "DeleteLaunchTemplateResultDict",
    "DeleteLaunchTemplateVersionsRequest",
    "DeleteLaunchTemplateVersionsRequestDict",
    "DeleteLaunchTemplateVersionsResponseErrorItem",
    "DeleteLaunchTemplateVersionsResponseErrorItemDict",
    "DeleteLaunchTemplateVersionsResponseSuccessItem",
    "DeleteLaunchTemplateVersionsResponseSuccessItemDict",
    "DeleteLaunchTemplateVersionsResult",
    "DeleteLaunchTemplateVersionsResultDict",
    "DeleteLocalGatewayRouteRequest",
    "DeleteLocalGatewayRouteRequestDict",
    "DeleteLocalGatewayRouteResult",
    "DeleteLocalGatewayRouteResultDict",
    "DeleteLocalGatewayRouteTableRequest",
    "DeleteLocalGatewayRouteTableRequestDict",
    "DeleteLocalGatewayRouteTableResult",
    "DeleteLocalGatewayRouteTableResultDict",
    "DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest",
    "DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict",
    "DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationResult",
    "DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationResultDict",
    "DeleteLocalGatewayRouteTableVpcAssociationRequest",
    "DeleteLocalGatewayRouteTableVpcAssociationRequestDict",
    "DeleteLocalGatewayRouteTableVpcAssociationResult",
    "DeleteLocalGatewayRouteTableVpcAssociationResultDict",
    "DeleteLocalGatewayVirtualInterfaceGroupRequest",
    "DeleteLocalGatewayVirtualInterfaceGroupRequestDict",
    "DeleteLocalGatewayVirtualInterfaceGroupResult",
    "DeleteLocalGatewayVirtualInterfaceGroupResultDict",
    "DeleteLocalGatewayVirtualInterfaceRequest",
    "DeleteLocalGatewayVirtualInterfaceRequestDict",
    "DeleteLocalGatewayVirtualInterfaceResult",
    "DeleteLocalGatewayVirtualInterfaceResultDict",
    "DeleteManagedPrefixListRequest",
    "DeleteManagedPrefixListRequestDict",
    "DeleteManagedPrefixListResult",
    "DeleteManagedPrefixListResultDict",
    "DeleteNatGatewayRequest",
    "DeleteNatGatewayRequestDict",
    "DeleteNatGatewayResult",
    "DeleteNatGatewayResultDict",
    "DeleteNetworkAclEntryRequest",
    "DeleteNetworkAclEntryRequestDict",
    "DeleteNetworkAclRequest",
    "DeleteNetworkAclRequestDict",
    "DeleteNetworkInsightsAccessScopeAnalysisRequest",
    "DeleteNetworkInsightsAccessScopeAnalysisRequestDict",
    "DeleteNetworkInsightsAccessScopeAnalysisResult",
    "DeleteNetworkInsightsAccessScopeAnalysisResultDict",
    "DeleteNetworkInsightsAccessScopeRequest",
    "DeleteNetworkInsightsAccessScopeRequestDict",
    "DeleteNetworkInsightsAccessScopeResult",
    "DeleteNetworkInsightsAccessScopeResultDict",
    "DeleteNetworkInsightsAnalysisRequest",
    "DeleteNetworkInsightsAnalysisRequestDict",
    "DeleteNetworkInsightsAnalysisResult",
    "DeleteNetworkInsightsAnalysisResultDict",
    "DeleteNetworkInsightsPathRequest",
    "DeleteNetworkInsightsPathRequestDict",
    "DeleteNetworkInsightsPathResult",
    "DeleteNetworkInsightsPathResultDict",
    "DeleteNetworkInterfacePermissionRequest",
    "DeleteNetworkInterfacePermissionRequestDict",
    "DeleteNetworkInterfacePermissionResult",
    "DeleteNetworkInterfacePermissionResultDict",
    "DeleteNetworkInterfaceRequest",
    "DeleteNetworkInterfaceRequestDict",
    "DeletePlacementGroupRequest",
    "DeletePlacementGroupRequestDict",
    "DeletePublicIpv4PoolRequest",
    "DeletePublicIpv4PoolRequestDict",
    "DeletePublicIpv4PoolResult",
    "DeletePublicIpv4PoolResultDict",
    "DeleteQueuedReservedInstancesError",
    "DeleteQueuedReservedInstancesErrorDict",
    "DeleteQueuedReservedInstancesRequest",
    "DeleteQueuedReservedInstancesRequestDict",
    "DeleteQueuedReservedInstancesResult",
    "DeleteQueuedReservedInstancesResultDict",
    "DeleteRouteRequest",
    "DeleteRouteRequestDict",
    "DeleteRouteServerEndpointRequest",
    "DeleteRouteServerEndpointRequestDict",
    "DeleteRouteServerEndpointResult",
    "DeleteRouteServerEndpointResultDict",
    "DeleteRouteServerPeerRequest",
    "DeleteRouteServerPeerRequestDict",
    "DeleteRouteServerPeerResult",
    "DeleteRouteServerPeerResultDict",
    "DeleteRouteServerRequest",
    "DeleteRouteServerRequestDict",
    "DeleteRouteServerResult",
    "DeleteRouteServerResultDict",
    "DeleteRouteTableRequest",
    "DeleteRouteTableRequestDict",
    "DeleteSecondaryNetworkRequest",
    "DeleteSecondaryNetworkRequestDict",
    "DeleteSecondaryNetworkResult",
    "DeleteSecondaryNetworkResultDict",
    "DeleteSecondarySubnetRequest",
    "DeleteSecondarySubnetRequestDict",
    "DeleteSecondarySubnetResult",
    "DeleteSecondarySubnetResultDict",
    "DeleteSecurityGroupRequest",
    "DeleteSecurityGroupRequestDict",
    "DeleteSecurityGroupResult",
    "DeleteSecurityGroupResultDict",
    "DeleteSnapshotRequest",
    "DeleteSnapshotRequestDict",
    "DeleteSnapshotReturnCode",
    "DeleteSnapshotReturnCodeDict",
    "DeleteSpotDatafeedSubscriptionRequest",
    "DeleteSpotDatafeedSubscriptionRequestDict",
    "DeleteSubnetCidrReservationRequest",
    "DeleteSubnetCidrReservationRequestDict",
    "DeleteSubnetCidrReservationResult",
    "DeleteSubnetCidrReservationResultDict",
    "DeleteSubnetRequest",
    "DeleteSubnetRequestDict",
    "DeleteTagsRequest",
    "DeleteTagsRequestDict",
    "DeleteTrafficMirrorFilterRequest",
    "DeleteTrafficMirrorFilterRequestDict",
    "DeleteTrafficMirrorFilterResult",
    "DeleteTrafficMirrorFilterResultDict",
    "DeleteTrafficMirrorFilterRuleRequest",
    "DeleteTrafficMirrorFilterRuleRequestDict",
    "DeleteTrafficMirrorFilterRuleResult",
    "DeleteTrafficMirrorFilterRuleResultDict",
    "DeleteTrafficMirrorSessionRequest",
    "DeleteTrafficMirrorSessionRequestDict",
    "DeleteTrafficMirrorSessionResult",
    "DeleteTrafficMirrorSessionResultDict",
    "DeleteTrafficMirrorTargetRequest",
    "DeleteTrafficMirrorTargetRequestDict",
    "DeleteTrafficMirrorTargetResult",
    "DeleteTrafficMirrorTargetResultDict",
    "DeleteTransitGatewayClientVpnAttachmentRequest",
    "DeleteTransitGatewayClientVpnAttachmentRequestDict",
    "DeleteTransitGatewayClientVpnAttachmentResult",
    "DeleteTransitGatewayClientVpnAttachmentResultDict",
    "DeleteTransitGatewayConnectPeerRequest",
    "DeleteTransitGatewayConnectPeerRequestDict",
    "DeleteTransitGatewayConnectPeerResult",
    "DeleteTransitGatewayConnectPeerResultDict",
    "DeleteTransitGatewayConnectRequest",
    "DeleteTransitGatewayConnectRequestDict",
    "DeleteTransitGatewayConnectResult",
    "DeleteTransitGatewayConnectResultDict",
    "DeleteTransitGatewayMeteringPolicyEntryRequest",
    "DeleteTransitGatewayMeteringPolicyEntryRequestDict",
    "DeleteTransitGatewayMeteringPolicyEntryResult",
    "DeleteTransitGatewayMeteringPolicyEntryResultDict",
    "DeleteTransitGatewayMeteringPolicyRequest",
    "DeleteTransitGatewayMeteringPolicyRequestDict",
    "DeleteTransitGatewayMeteringPolicyResult",
    "DeleteTransitGatewayMeteringPolicyResultDict",
    "DeleteTransitGatewayMulticastDomainRequest",
    "DeleteTransitGatewayMulticastDomainRequestDict",
    "DeleteTransitGatewayMulticastDomainResult",
    "DeleteTransitGatewayMulticastDomainResultDict",
    "DeleteTransitGatewayPeeringAttachmentRequest",
    "DeleteTransitGatewayPeeringAttachmentRequestDict",
    "DeleteTransitGatewayPeeringAttachmentResult",
    "DeleteTransitGatewayPeeringAttachmentResultDict",
    "DeleteTransitGatewayPolicyTableEntryRequest",
    "DeleteTransitGatewayPolicyTableEntryRequestDict",
    "DeleteTransitGatewayPolicyTableEntryResult",
    "DeleteTransitGatewayPolicyTableEntryResultDict",
    "DeleteTransitGatewayPolicyTableRequest",
    "DeleteTransitGatewayPolicyTableRequestDict",
    "DeleteTransitGatewayPolicyTableResult",
    "DeleteTransitGatewayPolicyTableResultDict",
    "DeleteTransitGatewayPrefixListReferenceRequest",
    "DeleteTransitGatewayPrefixListReferenceRequestDict",
    "DeleteTransitGatewayPrefixListReferenceResult",
    "DeleteTransitGatewayPrefixListReferenceResultDict",
    "DeleteTransitGatewayRequest",
    "DeleteTransitGatewayRequestDict",
    "DeleteTransitGatewayResult",
    "DeleteTransitGatewayResultDict",
    "DeleteTransitGatewayRouteRequest",
    "DeleteTransitGatewayRouteRequestDict",
    "DeleteTransitGatewayRouteResult",
    "DeleteTransitGatewayRouteResultDict",
    "DeleteTransitGatewayRouteTableAnnouncementRequest",
    "DeleteTransitGatewayRouteTableAnnouncementRequestDict",
    "DeleteTransitGatewayRouteTableAnnouncementResult",
    "DeleteTransitGatewayRouteTableAnnouncementResultDict",
    "DeleteTransitGatewayRouteTableRequest",
    "DeleteTransitGatewayRouteTableRequestDict",
    "DeleteTransitGatewayRouteTableResult",
    "DeleteTransitGatewayRouteTableResultDict",
    "DeleteTransitGatewayVpcAttachmentRequest",
    "DeleteTransitGatewayVpcAttachmentRequestDict",
    "DeleteTransitGatewayVpcAttachmentResult",
    "DeleteTransitGatewayVpcAttachmentResultDict",
    "DeleteVerifiedAccessEndpointRequest",
    "DeleteVerifiedAccessEndpointRequestDict",
    "DeleteVerifiedAccessEndpointResult",
    "DeleteVerifiedAccessEndpointResultDict",
    "DeleteVerifiedAccessGroupRequest",
    "DeleteVerifiedAccessGroupRequestDict",
    "DeleteVerifiedAccessGroupResult",
    "DeleteVerifiedAccessGroupResultDict",
    "DeleteVerifiedAccessInstanceRequest",
    "DeleteVerifiedAccessInstanceRequestDict",
    "DeleteVerifiedAccessInstanceResult",
    "DeleteVerifiedAccessInstanceResultDict",
    "DeleteVerifiedAccessTrustProviderRequest",
    "DeleteVerifiedAccessTrustProviderRequestDict",
    "DeleteVerifiedAccessTrustProviderResult",
    "DeleteVerifiedAccessTrustProviderResultDict",
    "DeleteVolumeRequest",
    "DeleteVolumeRequestDict",
    "DeleteVpcBlockPublicAccessExclusionRequest",
    "DeleteVpcBlockPublicAccessExclusionRequestDict",
    "DeleteVpcBlockPublicAccessExclusionResult",
    "DeleteVpcBlockPublicAccessExclusionResultDict",
    "DeleteVpcEncryptionControlRequest",
    "DeleteVpcEncryptionControlRequestDict",
    "DeleteVpcEncryptionControlResult",
    "DeleteVpcEncryptionControlResultDict",
    "DeleteVpcEndpointConnectionNotificationsRequest",
    "DeleteVpcEndpointConnectionNotificationsRequestDict",
    "DeleteVpcEndpointConnectionNotificationsResult",
    "DeleteVpcEndpointConnectionNotificationsResultDict",
    "DeleteVpcEndpointServiceConfigurationsRequest",
    "DeleteVpcEndpointServiceConfigurationsRequestDict",
    "DeleteVpcEndpointServiceConfigurationsResult",
    "DeleteVpcEndpointServiceConfigurationsResultDict",
    "DeleteVpcEndpointsRequest",
    "DeleteVpcEndpointsRequestDict",
    "DeleteVpcEndpointsResult",
    "DeleteVpcEndpointsResultDict",
    "DeleteVpcPeeringConnectionRequest",
    "DeleteVpcPeeringConnectionRequestDict",
    "DeleteVpcPeeringConnectionResult",
    "DeleteVpcPeeringConnectionResultDict",
    "DeleteVpcRequest",
    "DeleteVpcRequestDict",
    "DeleteVpnConcentratorRequest",
    "DeleteVpnConcentratorRequestDict",
    "DeleteVpnConcentratorResult",
    "DeleteVpnConcentratorResultDict",
    "DeleteVpnConnectionRequest",
    "DeleteVpnConnectionRequestDict",
    "DeleteVpnConnectionRouteRequest",
    "DeleteVpnConnectionRouteRequestDict",
    "DeleteVpnGatewayRequest",
    "DeleteVpnGatewayRequestDict",
    "DeprecationTimeCondition",
    "DeprecationTimeConditionDict",
    "DeprecationTimeConditionRequest",
    "DeprecationTimeConditionRequestDict",
    "DeprovisionByoipCidrRequest",
    "DeprovisionByoipCidrRequestDict",
    "DeprovisionByoipCidrResult",
    "DeprovisionByoipCidrResultDict",
    "DeprovisionIpamByoasnRequest",
    "DeprovisionIpamByoasnRequestDict",
    "DeprovisionIpamByoasnResult",
    "DeprovisionIpamByoasnResultDict",
    "DeprovisionIpamPoolCidrRequest",
    "DeprovisionIpamPoolCidrRequestDict",
    "DeprovisionIpamPoolCidrResult",
    "DeprovisionIpamPoolCidrResultDict",
    "DeprovisionPublicIpv4PoolCidrRequest",
    "DeprovisionPublicIpv4PoolCidrRequestDict",
    "DeprovisionPublicIpv4PoolCidrResult",
    "DeprovisionPublicIpv4PoolCidrResultDict",
    "DeregisterImageRequest",
    "DeregisterImageRequestDict",
    "DeregisterImageResult",
    "DeregisterImageResultDict",
    "DeregisterInstanceEventNotificationAttributesRequest",
    "DeregisterInstanceEventNotificationAttributesRequestDict",
    "DeregisterInstanceEventNotificationAttributesResult",
    "DeregisterInstanceEventNotificationAttributesResultDict",
    "DeregisterInstanceTagAttributeRequest",
    "DeregisterInstanceTagAttributeRequestDict",
    "DeregisterTransitGatewayMulticastGroupMembersRequest",
    "DeregisterTransitGatewayMulticastGroupMembersRequestDict",
    "DeregisterTransitGatewayMulticastGroupMembersResult",
    "DeregisterTransitGatewayMulticastGroupMembersResultDict",
    "DeregisterTransitGatewayMulticastGroupSourcesRequest",
    "DeregisterTransitGatewayMulticastGroupSourcesRequestDict",
    "DeregisterTransitGatewayMulticastGroupSourcesResult",
    "DeregisterTransitGatewayMulticastGroupSourcesResultDict",
    "DescribeAccountAttributesRequest",
    "DescribeAccountAttributesRequestDict",
    "DescribeAccountAttributesResult",
    "DescribeAccountAttributesResultDict",
    "DescribeAccountVpcEncryptionControlRequest",
    "DescribeAccountVpcEncryptionControlRequestDict",
    "DescribeAccountVpcEncryptionControlResult",
    "DescribeAccountVpcEncryptionControlResultDict",
    "DescribeAddressTransfersRequest",
    "DescribeAddressTransfersRequestDict",
    "DescribeAddressTransfersResult",
    "DescribeAddressTransfersResultDict",
    "DescribeAddressesAttributeRequest",
    "DescribeAddressesAttributeRequestDict",
    "DescribeAddressesAttributeResult",
    "DescribeAddressesAttributeResultDict",
    "DescribeAddressesRequest",
    "DescribeAddressesRequestDict",
    "DescribeAddressesResult",
    "DescribeAddressesResultDict",
    "DescribeAggregateIdFormatRequest",
    "DescribeAggregateIdFormatRequestDict",
    "DescribeAggregateIdFormatResult",
    "DescribeAggregateIdFormatResultDict",
    "DescribeApplicationStatusCheckAssociationsRequest",
    "DescribeApplicationStatusCheckAssociationsRequestDict",
    "DescribeApplicationStatusCheckAssociationsResult",
    "DescribeApplicationStatusCheckAssociationsResultDict",
    "DescribeApplicationStatusChecksRequest",
    "DescribeApplicationStatusChecksRequestDict",
    "DescribeApplicationStatusChecksResult",
    "DescribeApplicationStatusChecksResultDict",
    "DescribeApplicationStatusRequest",
    "DescribeApplicationStatusRequestDict",
    "DescribeApplicationStatusResult",
    "DescribeApplicationStatusResultDict",
    "DescribeAvailabilityZonesRequest",
    "DescribeAvailabilityZonesRequestDict",
    "DescribeAvailabilityZonesResult",
    "DescribeAvailabilityZonesResultDict",
    "DescribeAwsNetworkPerformanceMetricSubscriptionsRequest",
    "DescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict",
    "DescribeAwsNetworkPerformanceMetricSubscriptionsResult",
    "DescribeAwsNetworkPerformanceMetricSubscriptionsResultDict",
    "DescribeBundleTasksRequest",
    "DescribeBundleTasksRequestDict",
    "DescribeBundleTasksResult",
    "DescribeBundleTasksResultDict",
    "DescribeByoipCidrsRequest",
    "DescribeByoipCidrsRequestDict",
    "DescribeByoipCidrsResult",
    "DescribeByoipCidrsResultDict",
    "DescribeCapacityBlockExtensionHistoryRequest",
    "DescribeCapacityBlockExtensionHistoryRequestDict",
    "DescribeCapacityBlockExtensionHistoryResult",
    "DescribeCapacityBlockExtensionHistoryResultDict",
    "DescribeCapacityBlockExtensionOfferingsRequest",
    "DescribeCapacityBlockExtensionOfferingsRequestDict",
    "DescribeCapacityBlockExtensionOfferingsResult",
    "DescribeCapacityBlockExtensionOfferingsResultDict",
    "DescribeCapacityBlockOfferingsRequest",
    "DescribeCapacityBlockOfferingsRequestDict",
    "DescribeCapacityBlockOfferingsResult",
    "DescribeCapacityBlockOfferingsResultDict",
    "DescribeCapacityBlockStatusRequest",
    "DescribeCapacityBlockStatusRequestDict",
    "DescribeCapacityBlockStatusResult",
    "DescribeCapacityBlockStatusResultDict",
    "DescribeCapacityBlocksRequest",
    "DescribeCapacityBlocksRequestDict",
    "DescribeCapacityBlocksResult",
    "DescribeCapacityBlocksResultDict",
    "DescribeCapacityManagerDataExportsRequest",
    "DescribeCapacityManagerDataExportsRequestDict",
    "DescribeCapacityManagerDataExportsResult",
    "DescribeCapacityManagerDataExportsResultDict",
    "DescribeCapacityReservationBillingRequestsRequest",
    "DescribeCapacityReservationBillingRequestsRequestDict",
    "DescribeCapacityReservationBillingRequestsResult",
    "DescribeCapacityReservationBillingRequestsResultDict",
    "DescribeCapacityReservationCancellationQuotesRequest",
    "DescribeCapacityReservationCancellationQuotesRequestDict",
    "DescribeCapacityReservationCancellationQuotesResult",
    "DescribeCapacityReservationCancellationQuotesResultDict",
    "DescribeCapacityReservationDateChangeQuotesRequest",
    "DescribeCapacityReservationDateChangeQuotesRequestDict",
    "DescribeCapacityReservationDateChangeQuotesResult",
    "DescribeCapacityReservationDateChangeQuotesResultDict",
    "DescribeCapacityReservationFleetsRequest",
    "DescribeCapacityReservationFleetsRequestDict",
    "DescribeCapacityReservationFleetsResult",
    "DescribeCapacityReservationFleetsResultDict",
    "DescribeCapacityReservationTopologyRequest",
    "DescribeCapacityReservationTopologyRequestDict",
    "DescribeCapacityReservationTopologyResult",
    "DescribeCapacityReservationTopologyResultDict",
    "DescribeCapacityReservationsRequest",
    "DescribeCapacityReservationsRequestDict",
    "DescribeCapacityReservationsResult",
    "DescribeCapacityReservationsResultDict",
    "DescribeCarrierGatewaysRequest",
    "DescribeCarrierGatewaysRequestDict",
    "DescribeCarrierGatewaysResult",
    "DescribeCarrierGatewaysResultDict",
    "DescribeClassicLinkInstancesRequest",
    "DescribeClassicLinkInstancesRequestDict",
    "DescribeClassicLinkInstancesResult",
    "DescribeClassicLinkInstancesResultDict",
    "DescribeClientVpnAuthorizationRulesRequest",
    "DescribeClientVpnAuthorizationRulesRequestDict",
    "DescribeClientVpnAuthorizationRulesResult",
    "DescribeClientVpnAuthorizationRulesResultDict",
    "DescribeClientVpnConnectionsRequest",
    "DescribeClientVpnConnectionsRequestDict",
    "DescribeClientVpnConnectionsResult",
    "DescribeClientVpnConnectionsResultDict",
    "DescribeClientVpnEndpointsRequest",
    "DescribeClientVpnEndpointsRequestDict",
    "DescribeClientVpnEndpointsResult",
    "DescribeClientVpnEndpointsResultDict",
    "DescribeClientVpnRoutesRequest",
    "DescribeClientVpnRoutesRequestDict",
    "DescribeClientVpnRoutesResult",
    "DescribeClientVpnRoutesResultDict",
    "DescribeClientVpnTargetNetworksRequest",
    "DescribeClientVpnTargetNetworksRequestDict",
    "DescribeClientVpnTargetNetworksResult",
    "DescribeClientVpnTargetNetworksResultDict",
    "DescribeCoipPoolsRequest",
    "DescribeCoipPoolsRequestDict",
    "DescribeCoipPoolsResult",
    "DescribeCoipPoolsResultDict",
    "DescribeConversionTasksRequest",
    "DescribeConversionTasksRequestDict",
    "DescribeConversionTasksResult",
    "DescribeConversionTasksResultDict",
    "DescribeCustomerGatewaysRequest",
    "DescribeCustomerGatewaysRequestDict",
    "DescribeCustomerGatewaysResult",
    "DescribeCustomerGatewaysResultDict",
    "DescribeDeclarativePoliciesReportsRequest",
    "DescribeDeclarativePoliciesReportsRequestDict",
    "DescribeDeclarativePoliciesReportsResult",
    "DescribeDeclarativePoliciesReportsResultDict",
    "DescribeDhcpOptionsRequest",
    "DescribeDhcpOptionsRequestDict",
    "DescribeDhcpOptionsResult",
    "DescribeDhcpOptionsResultDict",
    "DescribeEgressOnlyInternetGatewaysRequest",
    "DescribeEgressOnlyInternetGatewaysRequestDict",
    "DescribeEgressOnlyInternetGatewaysResult",
    "DescribeEgressOnlyInternetGatewaysResultDict",
    "DescribeElasticGpusRequest",
    "DescribeElasticGpusRequestDict",
    "DescribeElasticGpusResult",
    "DescribeElasticGpusResultDict",
    "DescribeExportImageTasksRequest",
    "DescribeExportImageTasksRequestDict",
    "DescribeExportImageTasksResult",
    "DescribeExportImageTasksResultDict",
    "DescribeExportTasksRequest",
    "DescribeExportTasksRequestDict",
    "DescribeExportTasksResult",
    "DescribeExportTasksResultDict",
    "DescribeFastLaunchImagesRequest",
    "DescribeFastLaunchImagesRequestDict",
    "DescribeFastLaunchImagesResult",
    "DescribeFastLaunchImagesResultDict",
    "DescribeFastLaunchImagesSuccessItem",
    "DescribeFastLaunchImagesSuccessItemDict",
    "DescribeFastSnapshotRestoreSuccessItem",
    "DescribeFastSnapshotRestoreSuccessItemDict",
    "DescribeFastSnapshotRestoresRequest",
    "DescribeFastSnapshotRestoresRequestDict",
    "DescribeFastSnapshotRestoresResult",
    "DescribeFastSnapshotRestoresResultDict",
    "DescribeFleetError",
    "DescribeFleetErrorDict",
    "DescribeFleetHistoryRequest",
    "DescribeFleetHistoryRequestDict",
    "DescribeFleetHistoryResult",
    "DescribeFleetHistoryResultDict",
    "DescribeFleetInstancesRequest",
    "DescribeFleetInstancesRequestDict",
    "DescribeFleetInstancesResult",
    "DescribeFleetInstancesResultDict",
    "DescribeFleetsInstances",
    "DescribeFleetsInstancesDict",
    "DescribeFleetsRequest",
    "DescribeFleetsRequestDict",
    "DescribeFleetsResult",
    "DescribeFleetsResultDict",
    "DescribeFlowLogsRequest",
    "DescribeFlowLogsRequestDict",
    "DescribeFlowLogsResult",
    "DescribeFlowLogsResultDict",
    "DescribeFpgaImageAttributeRequest",
    "DescribeFpgaImageAttributeRequestDict",
    "DescribeFpgaImageAttributeResult",
    "DescribeFpgaImageAttributeResultDict",
    "DescribeFpgaImagesRequest",
    "DescribeFpgaImagesRequestDict",
    "DescribeFpgaImagesResult",
    "DescribeFpgaImagesResultDict",
    "DescribeHostReservationOfferingsRequest",
    "DescribeHostReservationOfferingsRequestDict",
    "DescribeHostReservationOfferingsResult",
    "DescribeHostReservationOfferingsResultDict",
    "DescribeHostReservationsRequest",
    "DescribeHostReservationsRequestDict",
    "DescribeHostReservationsResult",
    "DescribeHostReservationsResultDict",
    "DescribeHostsRequest",
    "DescribeHostsRequestDict",
    "DescribeHostsResult",
    "DescribeHostsResultDict",
    "DescribeIamInstanceProfileAssociationsRequest",
    "DescribeIamInstanceProfileAssociationsRequestDict",
    "DescribeIamInstanceProfileAssociationsResult",
    "DescribeIamInstanceProfileAssociationsResultDict",
    "DescribeIdFormatRequest",
    "DescribeIdFormatRequestDict",
    "DescribeIdFormatResult",
    "DescribeIdFormatResultDict",
    "DescribeIdentityIdFormatRequest",
    "DescribeIdentityIdFormatRequestDict",
    "DescribeIdentityIdFormatResult",
    "DescribeIdentityIdFormatResultDict",
    "DescribeImageAttributeRequest",
    "DescribeImageAttributeRequestDict",
    "DescribeImageReferencesRequest",
    "DescribeImageReferencesRequestDict",
    "DescribeImageReferencesResult",
    "DescribeImageReferencesResultDict",
    "DescribeImageUsageReportEntriesRequest",
    "DescribeImageUsageReportEntriesRequestDict",
    "DescribeImageUsageReportEntriesResult",
    "DescribeImageUsageReportEntriesResultDict",
    "DescribeImageUsageReportsRequest",
    "DescribeImageUsageReportsRequestDict",
    "DescribeImageUsageReportsResult",
    "DescribeImageUsageReportsResultDict",
    "DescribeImagesRequest",
    "DescribeImagesRequestDict",
    "DescribeImagesResult",
    "DescribeImagesResultDict",
    "DescribeImportImageTasksRequest",
    "DescribeImportImageTasksRequestDict",
    "DescribeImportImageTasksResult",
    "DescribeImportImageTasksResultDict",
    "DescribeImportSnapshotTasksRequest",
    "DescribeImportSnapshotTasksRequestDict",
    "DescribeImportSnapshotTasksResult",
    "DescribeImportSnapshotTasksResultDict",
    "DescribeInstanceAttributeRequest",
    "DescribeInstanceAttributeRequestDict",
    "DescribeInstanceConnectEndpointsRequest",
    "DescribeInstanceConnectEndpointsRequestDict",
    "DescribeInstanceConnectEndpointsResult",
    "DescribeInstanceConnectEndpointsResultDict",
    "DescribeInstanceCreditSpecificationsRequest",
    "DescribeInstanceCreditSpecificationsRequestDict",
    "DescribeInstanceCreditSpecificationsResult",
    "DescribeInstanceCreditSpecificationsResultDict",
    "DescribeInstanceEventNotificationAttributesRequest",
    "DescribeInstanceEventNotificationAttributesRequestDict",
    "DescribeInstanceEventNotificationAttributesResult",
    "DescribeInstanceEventNotificationAttributesResultDict",
    "DescribeInstanceEventWindowsRequest",
    "DescribeInstanceEventWindowsRequestDict",
    "DescribeInstanceEventWindowsResult",
    "DescribeInstanceEventWindowsResultDict",
    "DescribeInstanceImageMetadataRequest",
    "DescribeInstanceImageMetadataRequestDict",
    "DescribeInstanceImageMetadataResult",
    "DescribeInstanceImageMetadataResultDict",
    "DescribeInstanceSqlHaHistoryStatesRequest",
    "DescribeInstanceSqlHaHistoryStatesRequestDict",
    "DescribeInstanceSqlHaHistoryStatesResult",
    "DescribeInstanceSqlHaHistoryStatesResultDict",
    "DescribeInstanceSqlHaStatesRequest",
    "DescribeInstanceSqlHaStatesRequestDict",
    "DescribeInstanceSqlHaStatesResult",
    "DescribeInstanceSqlHaStatesResultDict",
    "DescribeInstanceStatusRequest",
    "DescribeInstanceStatusRequestDict",
    "DescribeInstanceStatusResult",
    "DescribeInstanceStatusResultDict",
    "DescribeInstanceTopologyRequest",
    "DescribeInstanceTopologyRequestDict",
    "DescribeInstanceTopologyResult",
    "DescribeInstanceTopologyResultDict",
    "DescribeInstanceTypeOfferingsRequest",
    "DescribeInstanceTypeOfferingsRequestDict",
    "DescribeInstanceTypeOfferingsResult",
    "DescribeInstanceTypeOfferingsResultDict",
    "DescribeInstanceTypesRequest",
    "DescribeInstanceTypesRequestDict",
    "DescribeInstanceTypesResult",
    "DescribeInstanceTypesResultDict",
    "DescribeInstancesRequest",
    "DescribeInstancesRequestDict",
    "DescribeInstancesResult",
    "DescribeInstancesResultDict",
    "DescribeInternetGatewaysRequest",
    "DescribeInternetGatewaysRequestDict",
    "DescribeInternetGatewaysResult",
    "DescribeInternetGatewaysResultDict",
    "DescribeIpamByoasnRequest",
    "DescribeIpamByoasnRequestDict",
    "DescribeIpamByoasnResult",
    "DescribeIpamByoasnResultDict",
    "DescribeIpamExternalResourceVerificationTokensRequest",
    "DescribeIpamExternalResourceVerificationTokensRequestDict",
    "DescribeIpamExternalResourceVerificationTokensResult",
    "DescribeIpamExternalResourceVerificationTokensResultDict",
    "DescribeIpamInternetRegistryAssociationsRequest",
    "DescribeIpamInternetRegistryAssociationsRequestDict",
    "DescribeIpamInternetRegistryAssociationsResult",
    "DescribeIpamInternetRegistryAssociationsResultDict",
    "DescribeIpamPoliciesRequest",
    "DescribeIpamPoliciesRequestDict",
    "DescribeIpamPoliciesResult",
    "DescribeIpamPoliciesResultDict",
    "DescribeIpamPoolAllocationsRequest",
    "DescribeIpamPoolAllocationsRequestDict",
    "DescribeIpamPoolAllocationsResult",
    "DescribeIpamPoolAllocationsResultDict",
    "DescribeIpamPoolsRequest",
    "DescribeIpamPoolsRequestDict",
    "DescribeIpamPoolsResult",
    "DescribeIpamPoolsResultDict",
    "DescribeIpamPrefixListResolverTargetsRequest",
    "DescribeIpamPrefixListResolverTargetsRequestDict",
    "DescribeIpamPrefixListResolverTargetsResult",
    "DescribeIpamPrefixListResolverTargetsResultDict",
    "DescribeIpamPrefixListResolversRequest",
    "DescribeIpamPrefixListResolversRequestDict",
    "DescribeIpamPrefixListResolversResult",
    "DescribeIpamPrefixListResolversResultDict",
    "DescribeIpamResourceDiscoveriesRequest",
    "DescribeIpamResourceDiscoveriesRequestDict",
    "DescribeIpamResourceDiscoveriesResult",
    "DescribeIpamResourceDiscoveriesResultDict",
    "DescribeIpamResourceDiscoveryAssociationsRequest",
    "DescribeIpamResourceDiscoveryAssociationsRequestDict",
    "DescribeIpamResourceDiscoveryAssociationsResult",
    "DescribeIpamResourceDiscoveryAssociationsResultDict",
    "DescribeIpamScopesRequest",
    "DescribeIpamScopesRequestDict",
    "DescribeIpamScopesResult",
    "DescribeIpamScopesResultDict",
    "DescribeIpamsRequest",
    "DescribeIpamsRequestDict",
    "DescribeIpamsResult",
    "DescribeIpamsResultDict",
    "DescribeIpv6PoolsRequest",
    "DescribeIpv6PoolsRequestDict",
    "DescribeIpv6PoolsResult",
    "DescribeIpv6PoolsResultDict",
    "DescribeKeyPairsRequest",
    "DescribeKeyPairsRequestDict",
    "DescribeKeyPairsResult",
    "DescribeKeyPairsResultDict",
    "DescribeLaunchTemplateVersionsRequest",
    "DescribeLaunchTemplateVersionsRequestDict",
    "DescribeLaunchTemplateVersionsResult",
    "DescribeLaunchTemplateVersionsResultDict",
    "DescribeLaunchTemplatesRequest",
    "DescribeLaunchTemplatesRequestDict",
    "DescribeLaunchTemplatesResult",
    "DescribeLaunchTemplatesResultDict",
    "DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest",
    "DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict",
    "DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsResult",
    "DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsResultDict",
    "DescribeLocalGatewayRouteTableVpcAssociationsRequest",
    "DescribeLocalGatewayRouteTableVpcAssociationsRequestDict",
    "DescribeLocalGatewayRouteTableVpcAssociationsResult",
    "DescribeLocalGatewayRouteTableVpcAssociationsResultDict",
    "DescribeLocalGatewayRouteTablesRequest",
    "DescribeLocalGatewayRouteTablesRequestDict",
    "DescribeLocalGatewayRouteTablesResult",
    "DescribeLocalGatewayRouteTablesResultDict",
    "DescribeLocalGatewayVirtualInterfaceGroupsRequest",
    "DescribeLocalGatewayVirtualInterfaceGroupsRequestDict",
    "DescribeLocalGatewayVirtualInterfaceGroupsResult",
    "DescribeLocalGatewayVirtualInterfaceGroupsResultDict",
    "DescribeLocalGatewayVirtualInterfacesRequest",
    "DescribeLocalGatewayVirtualInterfacesRequestDict",
    "DescribeLocalGatewayVirtualInterfacesResult",
    "DescribeLocalGatewayVirtualInterfacesResultDict",
    "DescribeLocalGatewaysRequest",
    "DescribeLocalGatewaysRequestDict",
    "DescribeLocalGatewaysResult",
    "DescribeLocalGatewaysResultDict",
    "DescribeLockedSnapshotsRequest",
    "DescribeLockedSnapshotsRequestDict",
    "DescribeLockedSnapshotsResult",
    "DescribeLockedSnapshotsResultDict",
    "DescribeMacHostsRequest",
    "DescribeMacHostsRequestDict",
    "DescribeMacHostsResult",
    "DescribeMacHostsResultDict",
    "DescribeMacModificationTasksRequest",
    "DescribeMacModificationTasksRequestDict",
    "DescribeMacModificationTasksResult",
    "DescribeMacModificationTasksResultDict",
    "DescribeManagedPrefixListsRequest",
    "DescribeManagedPrefixListsRequestDict",
    "DescribeManagedPrefixListsResult",
    "DescribeManagedPrefixListsResultDict",
    "DescribeMovingAddressesRequest",
    "DescribeMovingAddressesRequestDict",
    "DescribeMovingAddressesResult",
    "DescribeMovingAddressesResultDict",
    "DescribeNatGatewaysRequest",
    "DescribeNatGatewaysRequestDict",
    "DescribeNatGatewaysResult",
    "DescribeNatGatewaysResultDict",
    "DescribeNetworkAclsRequest",
    "DescribeNetworkAclsRequestDict",
    "DescribeNetworkAclsResult",
    "DescribeNetworkAclsResultDict",
    "DescribeNetworkInsightsAccessScopeAnalysesRequest",
    "DescribeNetworkInsightsAccessScopeAnalysesRequestDict",
    "DescribeNetworkInsightsAccessScopeAnalysesResult",
    "DescribeNetworkInsightsAccessScopeAnalysesResultDict",
    "DescribeNetworkInsightsAccessScopesRequest",
    "DescribeNetworkInsightsAccessScopesRequestDict",
    "DescribeNetworkInsightsAccessScopesResult",
    "DescribeNetworkInsightsAccessScopesResultDict",
    "DescribeNetworkInsightsAnalysesRequest",
    "DescribeNetworkInsightsAnalysesRequestDict",
    "DescribeNetworkInsightsAnalysesResult",
    "DescribeNetworkInsightsAnalysesResultDict",
    "DescribeNetworkInsightsPathsRequest",
    "DescribeNetworkInsightsPathsRequestDict",
    "DescribeNetworkInsightsPathsResult",
    "DescribeNetworkInsightsPathsResultDict",
    "DescribeNetworkInterfaceAttributeRequest",
    "DescribeNetworkInterfaceAttributeRequestDict",
    "DescribeNetworkInterfaceAttributeResult",
    "DescribeNetworkInterfaceAttributeResultDict",
    "DescribeNetworkInterfacePermissionsRequest",
    "DescribeNetworkInterfacePermissionsRequestDict",
    "DescribeNetworkInterfacePermissionsResult",
    "DescribeNetworkInterfacePermissionsResultDict",
    "DescribeNetworkInterfacesRequest",
    "DescribeNetworkInterfacesRequestDict",
    "DescribeNetworkInterfacesResult",
    "DescribeNetworkInterfacesResultDict",
    "DescribeOutpostLagsRequest",
    "DescribeOutpostLagsRequestDict",
    "DescribeOutpostLagsResult",
    "DescribeOutpostLagsResultDict",
    "DescribePlacementGroupsRequest",
    "DescribePlacementGroupsRequestDict",
    "DescribePlacementGroupsResult",
    "DescribePlacementGroupsResultDict",
    "DescribePrefixListsRequest",
    "DescribePrefixListsRequestDict",
    "DescribePrefixListsResult",
    "DescribePrefixListsResultDict",
    "DescribePrincipalIdFormatRequest",
    "DescribePrincipalIdFormatRequestDict",
    "DescribePrincipalIdFormatResult",
    "DescribePrincipalIdFormatResultDict",
    "DescribePublicIpv4PoolsRequest",
    "DescribePublicIpv4PoolsRequestDict",
    "DescribePublicIpv4PoolsResult",
    "DescribePublicIpv4PoolsResultDict",
    "DescribeRegionsRequest",
    "DescribeRegionsRequestDict",
    "DescribeRegionsResult",
    "DescribeRegionsResultDict",
    "DescribeReplaceRootVolumeTasksRequest",
    "DescribeReplaceRootVolumeTasksRequestDict",
    "DescribeReplaceRootVolumeTasksResult",
    "DescribeReplaceRootVolumeTasksResultDict",
    "DescribeReservedInstancesListingsRequest",
    "DescribeReservedInstancesListingsRequestDict",
    "DescribeReservedInstancesListingsResult",
    "DescribeReservedInstancesListingsResultDict",
    "DescribeReservedInstancesModificationsRequest",
    "DescribeReservedInstancesModificationsRequestDict",
    "DescribeReservedInstancesModificationsResult",
    "DescribeReservedInstancesModificationsResultDict",
    "DescribeReservedInstancesOfferingsRequest",
    "DescribeReservedInstancesOfferingsRequestDict",
    "DescribeReservedInstancesOfferingsResult",
    "DescribeReservedInstancesOfferingsResultDict",
    "DescribeReservedInstancesRequest",
    "DescribeReservedInstancesRequestDict",
    "DescribeReservedInstancesResult",
    "DescribeReservedInstancesResultDict",
    "DescribeRouteServerEndpointsRequest",
    "DescribeRouteServerEndpointsRequestDict",
    "DescribeRouteServerEndpointsResult",
    "DescribeRouteServerEndpointsResultDict",
    "DescribeRouteServerPeersRequest",
    "DescribeRouteServerPeersRequestDict",
    "DescribeRouteServerPeersResult",
    "DescribeRouteServerPeersResultDict",
    "DescribeRouteServersRequest",
    "DescribeRouteServersRequestDict",
    "DescribeRouteServersResult",
    "DescribeRouteServersResultDict",
    "DescribeRouteTablesRequest",
    "DescribeRouteTablesRequestDict",
    "DescribeRouteTablesResult",
    "DescribeRouteTablesResultDict",
    "DescribeScheduledInstanceAvailabilityRequest",
    "DescribeScheduledInstanceAvailabilityRequestDict",
    "DescribeScheduledInstanceAvailabilityResult",
    "DescribeScheduledInstanceAvailabilityResultDict",
    "DescribeScheduledInstancesRequest",
    "DescribeScheduledInstancesRequestDict",
    "DescribeScheduledInstancesResult",
    "DescribeScheduledInstancesResultDict",
    "DescribeSecondaryInterfacesRequest",
    "DescribeSecondaryInterfacesRequestDict",
    "DescribeSecondaryInterfacesResult",
    "DescribeSecondaryInterfacesResultDict",
    "DescribeSecondaryNetworksRequest",
    "DescribeSecondaryNetworksRequestDict",
    "DescribeSecondaryNetworksResult",
    "DescribeSecondaryNetworksResultDict",
    "DescribeSecondarySubnetsRequest",
    "DescribeSecondarySubnetsRequestDict",
    "DescribeSecondarySubnetsResult",
    "DescribeSecondarySubnetsResultDict",
    "DescribeSecurityGroupReferencesRequest",
    "DescribeSecurityGroupReferencesRequestDict",
    "DescribeSecurityGroupReferencesResult",
    "DescribeSecurityGroupReferencesResultDict",
    "DescribeSecurityGroupRulesRequest",
    "DescribeSecurityGroupRulesRequestDict",
    "DescribeSecurityGroupRulesResult",
    "DescribeSecurityGroupRulesResultDict",
    "DescribeSecurityGroupVpcAssociationsRequest",
    "DescribeSecurityGroupVpcAssociationsRequestDict",
    "DescribeSecurityGroupVpcAssociationsResult",
    "DescribeSecurityGroupVpcAssociationsResultDict",
    "DescribeSecurityGroupsRequest",
    "DescribeSecurityGroupsRequestDict",
    "DescribeSecurityGroupsResult",
    "DescribeSecurityGroupsResultDict",
    "DescribeServiceLinkVirtualInterfacesRequest",
    "DescribeServiceLinkVirtualInterfacesRequestDict",
    "DescribeServiceLinkVirtualInterfacesResult",
    "DescribeServiceLinkVirtualInterfacesResultDict",
    "DescribeSnapshotAttributeRequest",
    "DescribeSnapshotAttributeRequestDict",
    "DescribeSnapshotAttributeResult",
    "DescribeSnapshotAttributeResultDict",
    "DescribeSnapshotTierStatusRequest",
    "DescribeSnapshotTierStatusRequestDict",
    "DescribeSnapshotTierStatusResult",
    "DescribeSnapshotTierStatusResultDict",
    "DescribeSnapshotsRequest",
    "DescribeSnapshotsRequestDict",
    "DescribeSnapshotsResult",
    "DescribeSnapshotsResultDict",
    "DescribeSpotDatafeedSubscriptionRequest",
    "DescribeSpotDatafeedSubscriptionRequestDict",
    "DescribeSpotDatafeedSubscriptionResult",
    "DescribeSpotDatafeedSubscriptionResultDict",
    "DescribeSpotFleetInstancesRequest",
    "DescribeSpotFleetInstancesRequestDict",
    "DescribeSpotFleetInstancesResponse",
    "DescribeSpotFleetInstancesResponseDict",
    "DescribeSpotFleetRequestHistoryRequest",
    "DescribeSpotFleetRequestHistoryRequestDict",
    "DescribeSpotFleetRequestHistoryResponse",
    "DescribeSpotFleetRequestHistoryResponseDict",
    "DescribeSpotFleetRequestsRequest",
    "DescribeSpotFleetRequestsRequestDict",
    "DescribeSpotFleetRequestsResponse",
    "DescribeSpotFleetRequestsResponseDict",
    "DescribeSpotInstanceRequestsRequest",
    "DescribeSpotInstanceRequestsRequestDict",
    "DescribeSpotInstanceRequestsResult",
    "DescribeSpotInstanceRequestsResultDict",
    "DescribeSpotPriceHistoryRequest",
    "DescribeSpotPriceHistoryRequestDict",
    "DescribeSpotPriceHistoryResult",
    "DescribeSpotPriceHistoryResultDict",
    "DescribeStaleSecurityGroupsRequest",
    "DescribeStaleSecurityGroupsRequestDict",
    "DescribeStaleSecurityGroupsResult",
    "DescribeStaleSecurityGroupsResultDict",
    "DescribeStoreImageTasksRequest",
    "DescribeStoreImageTasksRequestDict",
    "DescribeStoreImageTasksResult",
    "DescribeStoreImageTasksResultDict",
    "DescribeSubnetsRequest",
    "DescribeSubnetsRequestDict",
    "DescribeSubnetsResult",
    "DescribeSubnetsResultDict",
    "DescribeTagsRequest",
    "DescribeTagsRequestDict",
    "DescribeTagsResult",
    "DescribeTagsResultDict",
    "DescribeTrafficMirrorFilterRulesRequest",
    "DescribeTrafficMirrorFilterRulesRequestDict",
    "DescribeTrafficMirrorFilterRulesResult",
    "DescribeTrafficMirrorFilterRulesResultDict",
    "DescribeTrafficMirrorFiltersRequest",
    "DescribeTrafficMirrorFiltersRequestDict",
    "DescribeTrafficMirrorFiltersResult",
    "DescribeTrafficMirrorFiltersResultDict",
    "DescribeTrafficMirrorSessionsRequest",
    "DescribeTrafficMirrorSessionsRequestDict",
    "DescribeTrafficMirrorSessionsResult",
    "DescribeTrafficMirrorSessionsResultDict",
    "DescribeTrafficMirrorTargetsRequest",
    "DescribeTrafficMirrorTargetsRequestDict",
    "DescribeTrafficMirrorTargetsResult",
    "DescribeTrafficMirrorTargetsResultDict",
    "DescribeTransitGatewayAttachmentsRequest",
    "DescribeTransitGatewayAttachmentsRequestDict",
    "DescribeTransitGatewayAttachmentsResult",
    "DescribeTransitGatewayAttachmentsResultDict",
    "DescribeTransitGatewayConnectPeersRequest",
    "DescribeTransitGatewayConnectPeersRequestDict",
    "DescribeTransitGatewayConnectPeersResult",
    "DescribeTransitGatewayConnectPeersResultDict",
    "DescribeTransitGatewayConnectsRequest",
    "DescribeTransitGatewayConnectsRequestDict",
    "DescribeTransitGatewayConnectsResult",
    "DescribeTransitGatewayConnectsResultDict",
    "DescribeTransitGatewayMeteringPoliciesRequest",
    "DescribeTransitGatewayMeteringPoliciesRequestDict",
    "DescribeTransitGatewayMeteringPoliciesResult",
    "DescribeTransitGatewayMeteringPoliciesResultDict",
    "DescribeTransitGatewayMulticastDomainsRequest",
    "DescribeTransitGatewayMulticastDomainsRequestDict",
    "DescribeTransitGatewayMulticastDomainsResult",
    "DescribeTransitGatewayMulticastDomainsResultDict",
    "DescribeTransitGatewayPeeringAttachmentsRequest",
    "DescribeTransitGatewayPeeringAttachmentsRequestDict",
    "DescribeTransitGatewayPeeringAttachmentsResult",
    "DescribeTransitGatewayPeeringAttachmentsResultDict",
    "DescribeTransitGatewayPolicyTablesRequest",
    "DescribeTransitGatewayPolicyTablesRequestDict",
    "DescribeTransitGatewayPolicyTablesResult",
    "DescribeTransitGatewayPolicyTablesResultDict",
    "DescribeTransitGatewayRouteTableAnnouncementsRequest",
    "DescribeTransitGatewayRouteTableAnnouncementsRequestDict",
    "DescribeTransitGatewayRouteTableAnnouncementsResult",
    "DescribeTransitGatewayRouteTableAnnouncementsResultDict",
    "DescribeTransitGatewayRouteTablesRequest",
    "DescribeTransitGatewayRouteTablesRequestDict",
    "DescribeTransitGatewayRouteTablesResult",
    "DescribeTransitGatewayRouteTablesResultDict",
    "DescribeTransitGatewayVpcAttachmentsRequest",
    "DescribeTransitGatewayVpcAttachmentsRequestDict",
    "DescribeTransitGatewayVpcAttachmentsResult",
    "DescribeTransitGatewayVpcAttachmentsResultDict",
    "DescribeTransitGatewaysRequest",
    "DescribeTransitGatewaysRequestDict",
    "DescribeTransitGatewaysResult",
    "DescribeTransitGatewaysResultDict",
    "DescribeTrunkInterfaceAssociationsRequest",
    "DescribeTrunkInterfaceAssociationsRequestDict",
    "DescribeTrunkInterfaceAssociationsResult",
    "DescribeTrunkInterfaceAssociationsResultDict",
    "DescribeVerifiedAccessEndpointsRequest",
    "DescribeVerifiedAccessEndpointsRequestDict",
    "DescribeVerifiedAccessEndpointsResult",
    "DescribeVerifiedAccessEndpointsResultDict",
    "DescribeVerifiedAccessGroupsRequest",
    "DescribeVerifiedAccessGroupsRequestDict",
    "DescribeVerifiedAccessGroupsResult",
    "DescribeVerifiedAccessGroupsResultDict",
    "DescribeVerifiedAccessInstanceLoggingConfigurationsRequest",
    "DescribeVerifiedAccessInstanceLoggingConfigurationsRequestDict",
    "DescribeVerifiedAccessInstanceLoggingConfigurationsResult",
    "DescribeVerifiedAccessInstanceLoggingConfigurationsResultDict",
    "DescribeVerifiedAccessInstancesRequest",
    "DescribeVerifiedAccessInstancesRequestDict",
    "DescribeVerifiedAccessInstancesResult",
    "DescribeVerifiedAccessInstancesResultDict",
    "DescribeVerifiedAccessTrustProvidersRequest",
    "DescribeVerifiedAccessTrustProvidersRequestDict",
    "DescribeVerifiedAccessTrustProvidersResult",
    "DescribeVerifiedAccessTrustProvidersResultDict",
    "DescribeVolumeAttributeRequest",
    "DescribeVolumeAttributeRequestDict",
    "DescribeVolumeAttributeResult",
    "DescribeVolumeAttributeResultDict",
    "DescribeVolumeStatusRequest",
    "DescribeVolumeStatusRequestDict",
    "DescribeVolumeStatusResult",
    "DescribeVolumeStatusResultDict",
    "DescribeVolumesModificationsRequest",
    "DescribeVolumesModificationsRequestDict",
    "DescribeVolumesModificationsResult",
    "DescribeVolumesModificationsResultDict",
    "DescribeVolumesRequest",
    "DescribeVolumesRequestDict",
    "DescribeVolumesResult",
    "DescribeVolumesResultDict",
    "DescribeVpcAttributeRequest",
    "DescribeVpcAttributeRequestDict",
    "DescribeVpcAttributeResult",
    "DescribeVpcAttributeResultDict",
    "DescribeVpcBlockPublicAccessExclusionsRequest",
    "DescribeVpcBlockPublicAccessExclusionsRequestDict",
    "DescribeVpcBlockPublicAccessExclusionsResult",
    "DescribeVpcBlockPublicAccessExclusionsResultDict",
    "DescribeVpcBlockPublicAccessOptionsRequest",
    "DescribeVpcBlockPublicAccessOptionsRequestDict",
    "DescribeVpcBlockPublicAccessOptionsResult",
    "DescribeVpcBlockPublicAccessOptionsResultDict",
    "DescribeVpcClassicLinkDnsSupportRequest",
    "DescribeVpcClassicLinkDnsSupportRequestDict",
    "DescribeVpcClassicLinkDnsSupportResult",
    "DescribeVpcClassicLinkDnsSupportResultDict",
    "DescribeVpcClassicLinkRequest",
    "DescribeVpcClassicLinkRequestDict",
    "DescribeVpcClassicLinkResult",
    "DescribeVpcClassicLinkResultDict",
    "DescribeVpcEncryptionControlsRequest",
    "DescribeVpcEncryptionControlsRequestDict",
    "DescribeVpcEncryptionControlsResult",
    "DescribeVpcEncryptionControlsResultDict",
    "DescribeVpcEndpointAssociationsRequest",
    "DescribeVpcEndpointAssociationsRequestDict",
    "DescribeVpcEndpointAssociationsResult",
    "DescribeVpcEndpointAssociationsResultDict",
    "DescribeVpcEndpointConnectionNotificationsRequest",
    "DescribeVpcEndpointConnectionNotificationsRequestDict",
    "DescribeVpcEndpointConnectionNotificationsResult",
    "DescribeVpcEndpointConnectionNotificationsResultDict",
    "DescribeVpcEndpointConnectionsRequest",
    "DescribeVpcEndpointConnectionsRequestDict",
    "DescribeVpcEndpointConnectionsResult",
    "DescribeVpcEndpointConnectionsResultDict",
    "DescribeVpcEndpointServiceConfigurationsRequest",
    "DescribeVpcEndpointServiceConfigurationsRequestDict",
    "DescribeVpcEndpointServiceConfigurationsResult",
    "DescribeVpcEndpointServiceConfigurationsResultDict",
    "DescribeVpcEndpointServicePermissionsRequest",
    "DescribeVpcEndpointServicePermissionsRequestDict",
    "DescribeVpcEndpointServicePermissionsResult",
    "DescribeVpcEndpointServicePermissionsResultDict",
    "DescribeVpcEndpointServicesRequest",
    "DescribeVpcEndpointServicesRequestDict",
    "DescribeVpcEndpointServicesResult",
    "DescribeVpcEndpointServicesResultDict",
    "DescribeVpcEndpointsRequest",
    "DescribeVpcEndpointsRequestDict",
    "DescribeVpcEndpointsResult",
    "DescribeVpcEndpointsResultDict",
    "DescribeVpcPeeringConnectionsRequest",
    "DescribeVpcPeeringConnectionsRequestDict",
    "DescribeVpcPeeringConnectionsResult",
    "DescribeVpcPeeringConnectionsResultDict",
    "DescribeVpcsRequest",
    "DescribeVpcsRequestDict",
    "DescribeVpcsResult",
    "DescribeVpcsResultDict",
    "DescribeVpnConcentratorsRequest",
    "DescribeVpnConcentratorsRequestDict",
    "DescribeVpnConcentratorsResult",
    "DescribeVpnConcentratorsResultDict",
    "DescribeVpnConnectionsRequest",
    "DescribeVpnConnectionsRequestDict",
    "DescribeVpnConnectionsResult",
    "DescribeVpnConnectionsResultDict",
    "DescribeVpnGatewaysRequest",
    "DescribeVpnGatewaysRequestDict",
    "DescribeVpnGatewaysResult",
    "DescribeVpnGatewaysResultDict",
    "DestinationOptionsRequest",
    "DestinationOptionsRequestDict",
    "DestinationOptionsResponse",
    "DestinationOptionsResponseDict",
    "DetachClassicLinkVpcRequest",
    "DetachClassicLinkVpcRequestDict",
    "DetachClassicLinkVpcResult",
    "DetachClassicLinkVpcResultDict",
    "DetachImageWatermarkRequest",
    "DetachImageWatermarkRequestDict",
    "DetachImageWatermarkResult",
    "DetachImageWatermarkResultDict",
    "DetachInternetGatewayRequest",
    "DetachInternetGatewayRequestDict",
    "DetachNetworkInterfaceRequest",
    "DetachNetworkInterfaceRequestDict",
    "DetachVerifiedAccessTrustProviderRequest",
    "DetachVerifiedAccessTrustProviderRequestDict",
    "DetachVerifiedAccessTrustProviderResult",
    "DetachVerifiedAccessTrustProviderResultDict",
    "DetachVolumeRequest",
    "DetachVolumeRequestDict",
    "DetachVpnGatewayRequest",
    "DetachVpnGatewayRequestDict",
    "DeviceOptions",
    "DeviceOptionsDict",
    "DevicePostureOptions",
    "DevicePostureOptionsDict",
    "DevicePostureResponseOptions",
    "DevicePostureResponseOptionsDict",
    "DhcpConfiguration",
    "DhcpConfigurationDict",
    "DhcpOptions",
    "DhcpOptionsDict",
    "DimensionCondition",
    "DimensionConditionDict",
    "DirectoryServiceAuthentication",
    "DirectoryServiceAuthenticationDict",
    "DirectoryServiceAuthenticationRequest",
    "DirectoryServiceAuthenticationRequestDict",
    "DisableAddressTransferRequest",
    "DisableAddressTransferRequestDict",
    "DisableAddressTransferResult",
    "DisableAddressTransferResultDict",
    "DisableAllowedImagesSettingsRequest",
    "DisableAllowedImagesSettingsRequestDict",
    "DisableAllowedImagesSettingsResult",
    "DisableAllowedImagesSettingsResultDict",
    "DisableApplicationStatusCheckSuppressionRequest",
    "DisableApplicationStatusCheckSuppressionRequestDict",
    "DisableApplicationStatusCheckSuppressionResult",
    "DisableApplicationStatusCheckSuppressionResultDict",
    "DisableAwsNetworkPerformanceMetricSubscriptionRequest",
    "DisableAwsNetworkPerformanceMetricSubscriptionRequestDict",
    "DisableAwsNetworkPerformanceMetricSubscriptionResult",
    "DisableAwsNetworkPerformanceMetricSubscriptionResultDict",
    "DisableCapacityManagerRequest",
    "DisableCapacityManagerRequestDict",
    "DisableCapacityManagerResult",
    "DisableCapacityManagerResultDict",
    "DisableEbsEncryptionByDefaultRequest",
    "DisableEbsEncryptionByDefaultRequestDict",
    "DisableEbsEncryptionByDefaultResult",
    "DisableEbsEncryptionByDefaultResultDict",
    "DisableFastLaunchRequest",
    "DisableFastLaunchRequestDict",
    "DisableFastLaunchResult",
    "DisableFastLaunchResultDict",
    "DisableFastSnapshotRestoreErrorItem",
    "DisableFastSnapshotRestoreErrorItemDict",
    "DisableFastSnapshotRestoreStateError",
    "DisableFastSnapshotRestoreStateErrorDict",
    "DisableFastSnapshotRestoreStateErrorItem",
    "DisableFastSnapshotRestoreStateErrorItemDict",
    "DisableFastSnapshotRestoreSuccessItem",
    "DisableFastSnapshotRestoreSuccessItemDict",
    "DisableFastSnapshotRestoresRequest",
    "DisableFastSnapshotRestoresRequestDict",
    "DisableFastSnapshotRestoresResult",
    "DisableFastSnapshotRestoresResultDict",
    "DisableImageBlockPublicAccessRequest",
    "DisableImageBlockPublicAccessRequestDict",
    "DisableImageBlockPublicAccessResult",
    "DisableImageBlockPublicAccessResultDict",
    "DisableImageDeprecationRequest",
    "DisableImageDeprecationRequestDict",
    "DisableImageDeprecationResult",
    "DisableImageDeprecationResultDict",
    "DisableImageDeregistrationProtectionRequest",
    "DisableImageDeregistrationProtectionRequestDict",
    "DisableImageDeregistrationProtectionResult",
    "DisableImageDeregistrationProtectionResultDict",
    "DisableImageRequest",
    "DisableImageRequestDict",
    "DisableImageResult",
    "DisableImageResultDict",
    "DisableInstanceSqlHaStandbyDetectionsRequest",
    "DisableInstanceSqlHaStandbyDetectionsRequestDict",
    "DisableInstanceSqlHaStandbyDetectionsResult",
    "DisableInstanceSqlHaStandbyDetectionsResultDict",
    "DisableIpamOrganizationAdminAccountRequest",
    "DisableIpamOrganizationAdminAccountRequestDict",
    "DisableIpamOrganizationAdminAccountResult",
    "DisableIpamOrganizationAdminAccountResultDict",
    "DisableIpamPolicyRequest",
    "DisableIpamPolicyRequestDict",
    "DisableIpamPolicyResult",
    "DisableIpamPolicyResultDict",
    "DisableRouteServerPropagationRequest",
    "DisableRouteServerPropagationRequestDict",
    "DisableRouteServerPropagationResult",
    "DisableRouteServerPropagationResultDict",
    "DisableSerialConsoleAccessRequest",
    "DisableSerialConsoleAccessRequestDict",
    "DisableSerialConsoleAccessResult",
    "DisableSerialConsoleAccessResultDict",
    "DisableSnapshotBlockPublicAccessRequest",
    "DisableSnapshotBlockPublicAccessRequestDict",
    "DisableSnapshotBlockPublicAccessResult",
    "DisableSnapshotBlockPublicAccessResultDict",
    "DisableTransitGatewayRouteTablePropagationRequest",
    "DisableTransitGatewayRouteTablePropagationRequestDict",
    "DisableTransitGatewayRouteTablePropagationResult",
    "DisableTransitGatewayRouteTablePropagationResultDict",
    "DisableVgwRoutePropagationRequest",
    "DisableVgwRoutePropagationRequestDict",
    "DisableVpcClassicLinkDnsSupportRequest",
    "DisableVpcClassicLinkDnsSupportRequestDict",
    "DisableVpcClassicLinkDnsSupportResult",
    "DisableVpcClassicLinkDnsSupportResultDict",
    "DisableVpcClassicLinkRequest",
    "DisableVpcClassicLinkRequestDict",
    "DisableVpcClassicLinkResult",
    "DisableVpcClassicLinkResultDict",
    "DisassociateAddressRequest",
    "DisassociateAddressRequestDict",
    "DisassociateApplicationStatusCheckRequest",
    "DisassociateApplicationStatusCheckRequestDict",
    "DisassociateApplicationStatusCheckResult",
    "DisassociateApplicationStatusCheckResultDict",
    "DisassociateCapacityReservationBillingOwnerRequest",
    "DisassociateCapacityReservationBillingOwnerRequestDict",
    "DisassociateCapacityReservationBillingOwnerResult",
    "DisassociateCapacityReservationBillingOwnerResultDict",
    "DisassociateClientVpnTargetNetworkRequest",
    "DisassociateClientVpnTargetNetworkRequestDict",
    "DisassociateClientVpnTargetNetworkResult",
    "DisassociateClientVpnTargetNetworkResultDict",
    "DisassociateEnclaveCertificateIamRoleRequest",
    "DisassociateEnclaveCertificateIamRoleRequestDict",
    "DisassociateEnclaveCertificateIamRoleResult",
    "DisassociateEnclaveCertificateIamRoleResultDict",
    "DisassociateIamInstanceProfileRequest",
    "DisassociateIamInstanceProfileRequestDict",
    "DisassociateIamInstanceProfileResult",
    "DisassociateIamInstanceProfileResultDict",
    "DisassociateInstanceEventWindowRequest",
    "DisassociateInstanceEventWindowRequestDict",
    "DisassociateInstanceEventWindowResult",
    "DisassociateInstanceEventWindowResultDict",
    "DisassociateIpamByoasnRequest",
    "DisassociateIpamByoasnRequestDict",
    "DisassociateIpamByoasnResult",
    "DisassociateIpamByoasnResultDict",
    "DisassociateIpamResourceDiscoveryRequest",
    "DisassociateIpamResourceDiscoveryRequestDict",
    "DisassociateIpamResourceDiscoveryResult",
    "DisassociateIpamResourceDiscoveryResultDict",
    "DisassociateNatGatewayAddressRequest",
    "DisassociateNatGatewayAddressRequestDict",
    "DisassociateNatGatewayAddressResult",
    "DisassociateNatGatewayAddressResultDict",
    "DisassociateRouteServerRequest",
    "DisassociateRouteServerRequestDict",
    "DisassociateRouteServerResult",
    "DisassociateRouteServerResultDict",
    "DisassociateRouteTableRequest",
    "DisassociateRouteTableRequestDict",
    "DisassociateSecurityGroupVpcRequest",
    "DisassociateSecurityGroupVpcRequestDict",
    "DisassociateSecurityGroupVpcResult",
    "DisassociateSecurityGroupVpcResultDict",
    "DisassociateSubnetCidrBlockRequest",
    "DisassociateSubnetCidrBlockRequestDict",
    "DisassociateSubnetCidrBlockResult",
    "DisassociateSubnetCidrBlockResultDict",
    "DisassociateTransitGatewayMulticastDomainRequest",
    "DisassociateTransitGatewayMulticastDomainRequestDict",
    "DisassociateTransitGatewayMulticastDomainResult",
    "DisassociateTransitGatewayMulticastDomainResultDict",
    "DisassociateTransitGatewayPolicyTableRequest",
    "DisassociateTransitGatewayPolicyTableRequestDict",
    "DisassociateTransitGatewayPolicyTableResult",
    "DisassociateTransitGatewayPolicyTableResultDict",
    "DisassociateTransitGatewayRouteTableRequest",
    "DisassociateTransitGatewayRouteTableRequestDict",
    "DisassociateTransitGatewayRouteTableResult",
    "DisassociateTransitGatewayRouteTableResultDict",
    "DisassociateTrunkInterfaceRequest",
    "DisassociateTrunkInterfaceRequestDict",
    "DisassociateTrunkInterfaceResult",
    "DisassociateTrunkInterfaceResultDict",
    "DisassociateVpcCidrBlockRequest",
    "DisassociateVpcCidrBlockRequestDict",
    "DisassociateVpcCidrBlockResult",
    "DisassociateVpcCidrBlockResultDict",
    "DiskImage",
    "DiskImageDescription",
    "DiskImageDescriptionDict",
    "DiskImageDetail",
    "DiskImageDetailDict",
    "DiskImageDict",
    "DiskImageVolumeDescription",
    "DiskImageVolumeDescriptionDict",
    "DiskInfo",
    "DiskInfoDict",
    "DnsEntry",
    "DnsEntryDict",
    "DnsOptions",
    "DnsOptionsDict",
    "DnsOptionsSpecification",
    "DnsOptionsSpecificationDict",
    "DnsServersOptionsModifyStructure",
    "DnsServersOptionsModifyStructureDict",
    "EbsBlockDevice",
    "EbsBlockDeviceDict",
    "EbsBlockDeviceResponse",
    "EbsBlockDeviceResponseDict",
    "EbsCardInfo",
    "EbsCardInfoDict",
    "EbsInfo",
    "EbsInfoDict",
    "EbsInstanceBlockDevice",
    "EbsInstanceBlockDeviceAmazonElasticComputeCloudInstancesApi",
    "EbsInstanceBlockDeviceAmazonElasticComputeCloudInstancesApiDict",
    "EbsInstanceBlockDeviceDict",
    "EbsInstanceBlockDeviceSpecification",
    "EbsInstanceBlockDeviceSpecificationDict",
    "EbsOptimizedInfo",
    "EbsOptimizedInfoDict",
    "EbsStatusDetails",
    "EbsStatusDetailsDict",
    "EbsStatusSummary",
    "EbsStatusSummaryAmazonElasticComputeCloudOperationsApi",
    "EbsStatusSummaryAmazonElasticComputeCloudOperationsApiDict",
    "EbsStatusSummaryDict",
    "Ec2InstanceConnectEndpoint",
    "Ec2InstanceConnectEndpointDict",
    "Ec2InstanceNotFoundException",
    "Ec2InstanceNotFoundExceptionDict",
    "Ec2InstanceNotFoundExceptionError",
    "Ec2InstanceNotFoundExceptionErrorDict",
    "Ec2InstanceStateInvalidException",
    "Ec2InstanceStateInvalidExceptionDict",
    "Ec2InstanceStateInvalidExceptionError",
    "Ec2InstanceStateInvalidExceptionErrorDict",
    "Ec2InstanceUnavailableException",
    "Ec2InstanceUnavailableExceptionDict",
    "Ec2InstanceUnavailableExceptionError",
    "Ec2InstanceUnavailableExceptionErrorDict",
    "EfaInfo",
    "EfaInfoDict",
    "EgressOnlyInternetGateway",
    "EgressOnlyInternetGatewayDict",
    "ElasticGpuAssociation",
    "ElasticGpuAssociationDict",
    "ElasticGpuHealth",
    "ElasticGpuHealthDict",
    "ElasticGpuSpecification",
    "ElasticGpuSpecificationDict",
    "ElasticGpuSpecificationResponse",
    "ElasticGpuSpecificationResponseDict",
    "ElasticGpus",
    "ElasticGpusDict",
    "ElasticInferenceAccelerator",
    "ElasticInferenceAcceleratorAssociation",
    "ElasticInferenceAcceleratorAssociationDict",
    "ElasticInferenceAcceleratorDict",
    "EnaSrdSpecification",
    "EnaSrdSpecificationDict",
    "EnaSrdSpecificationRequest",
    "EnaSrdSpecificationRequestDict",
    "EnaSrdUdpSpecification",
    "EnaSrdUdpSpecificationDict",
    "EnaSrdUdpSpecificationRequest",
    "EnaSrdUdpSpecificationRequestDict",
    "EnableAddressTransferRequest",
    "EnableAddressTransferRequestDict",
    "EnableAddressTransferResult",
    "EnableAddressTransferResultDict",
    "EnableAllowedImagesSettingsRequest",
    "EnableAllowedImagesSettingsRequestDict",
    "EnableAllowedImagesSettingsResult",
    "EnableAllowedImagesSettingsResultDict",
    "EnableApplicationStatusCheckSuppressionRequest",
    "EnableApplicationStatusCheckSuppressionRequestDict",
    "EnableApplicationStatusCheckSuppressionResult",
    "EnableApplicationStatusCheckSuppressionResultDict",
    "EnableAwsNetworkPerformanceMetricSubscriptionRequest",
    "EnableAwsNetworkPerformanceMetricSubscriptionRequestDict",
    "EnableAwsNetworkPerformanceMetricSubscriptionResult",
    "EnableAwsNetworkPerformanceMetricSubscriptionResultDict",
    "EnableCapacityManagerRequest",
    "EnableCapacityManagerRequestDict",
    "EnableCapacityManagerResult",
    "EnableCapacityManagerResultDict",
    "EnableEbsEncryptionByDefaultRequest",
    "EnableEbsEncryptionByDefaultRequestDict",
    "EnableEbsEncryptionByDefaultResult",
    "EnableEbsEncryptionByDefaultResultDict",
    "EnableFastLaunchRequest",
    "EnableFastLaunchRequestDict",
    "EnableFastLaunchResult",
    "EnableFastLaunchResultDict",
    "EnableFastSnapshotRestoreErrorItem",
    "EnableFastSnapshotRestoreErrorItemDict",
    "EnableFastSnapshotRestoreStateError",
    "EnableFastSnapshotRestoreStateErrorDict",
    "EnableFastSnapshotRestoreStateErrorItem",
    "EnableFastSnapshotRestoreStateErrorItemDict",
    "EnableFastSnapshotRestoreSuccessItem",
    "EnableFastSnapshotRestoreSuccessItemDict",
    "EnableFastSnapshotRestoresRequest",
    "EnableFastSnapshotRestoresRequestDict",
    "EnableFastSnapshotRestoresResult",
    "EnableFastSnapshotRestoresResultDict",
    "EnableImageBlockPublicAccessRequest",
    "EnableImageBlockPublicAccessRequestDict",
    "EnableImageBlockPublicAccessResult",
    "EnableImageBlockPublicAccessResultDict",
    "EnableImageDeprecationRequest",
    "EnableImageDeprecationRequestDict",
    "EnableImageDeprecationResult",
    "EnableImageDeprecationResultDict",
    "EnableImageDeregistrationProtectionRequest",
    "EnableImageDeregistrationProtectionRequestDict",
    "EnableImageDeregistrationProtectionResult",
    "EnableImageDeregistrationProtectionResultDict",
    "EnableImageRequest",
    "EnableImageRequestDict",
    "EnableImageResult",
    "EnableImageResultDict",
    "EnableInstanceSqlHaStandbyDetectionsRequest",
    "EnableInstanceSqlHaStandbyDetectionsRequestDict",
    "EnableInstanceSqlHaStandbyDetectionsResult",
    "EnableInstanceSqlHaStandbyDetectionsResultDict",
    "EnableIpamInternetRegistryAssociationRequest",
    "EnableIpamInternetRegistryAssociationRequestDict",
    "EnableIpamInternetRegistryAssociationResult",
    "EnableIpamInternetRegistryAssociationResultDict",
    "EnableIpamOrganizationAdminAccountRequest",
    "EnableIpamOrganizationAdminAccountRequestDict",
    "EnableIpamOrganizationAdminAccountResult",
    "EnableIpamOrganizationAdminAccountResultDict",
    "EnableIpamPolicyRequest",
    "EnableIpamPolicyRequestDict",
    "EnableIpamPolicyResult",
    "EnableIpamPolicyResultDict",
    "EnableReachabilityAnalyzerOrganizationSharingRequest",
    "EnableReachabilityAnalyzerOrganizationSharingRequestDict",
    "EnableReachabilityAnalyzerOrganizationSharingResult",
    "EnableReachabilityAnalyzerOrganizationSharingResultDict",
    "EnableRouteServerPropagationRequest",
    "EnableRouteServerPropagationRequestDict",
    "EnableRouteServerPropagationResult",
    "EnableRouteServerPropagationResultDict",
    "EnableSerialConsoleAccessRequest",
    "EnableSerialConsoleAccessRequestDict",
    "EnableSerialConsoleAccessResult",
    "EnableSerialConsoleAccessResultDict",
    "EnableSnapshotBlockPublicAccessRequest",
    "EnableSnapshotBlockPublicAccessRequestDict",
    "EnableSnapshotBlockPublicAccessResult",
    "EnableSnapshotBlockPublicAccessResultDict",
    "EnableTransitGatewayRouteTablePropagationRequest",
    "EnableTransitGatewayRouteTablePropagationRequestDict",
    "EnableTransitGatewayRouteTablePropagationResult",
    "EnableTransitGatewayRouteTablePropagationResultDict",
    "EnableVgwRoutePropagationRequest",
    "EnableVgwRoutePropagationRequestDict",
    "EnableVolumeIoRequest",
    "EnableVolumeIoRequestDict",
    "EnableVpcClassicLinkDnsSupportRequest",
    "EnableVpcClassicLinkDnsSupportRequestDict",
    "EnableVpcClassicLinkDnsSupportResult",
    "EnableVpcClassicLinkDnsSupportResultDict",
    "EnableVpcClassicLinkRequest",
    "EnableVpcClassicLinkRequestDict",
    "EnableVpcClassicLinkResult",
    "EnableVpcClassicLinkResultDict",
    "EnclaveOptions",
    "EnclaveOptionsDict",
    "EnclaveOptionsRequest",
    "EnclaveOptionsRequestDict",
    "EncryptionSupportAmazonElasticComputeCloudTransitGatewayApi",
    "EncryptionSupportAmazonElasticComputeCloudTransitGatewayApiDict",
    "EventInformation",
    "EventInformationDict",
    "Explanation",
    "ExplanationDict",
    "ExportClientVpnClientCertificateRevocationListRequest",
    "ExportClientVpnClientCertificateRevocationListRequestDict",
    "ExportClientVpnClientCertificateRevocationListResult",
    "ExportClientVpnClientCertificateRevocationListResultDict",
    "ExportClientVpnClientConfigurationRequest",
    "ExportClientVpnClientConfigurationRequestDict",
    "ExportClientVpnClientConfigurationResult",
    "ExportClientVpnClientConfigurationResultDict",
    "ExportImageRequest",
    "ExportImageRequestDict",
    "ExportImageResult",
    "ExportImageResultDict",
    "ExportImageTask",
    "ExportImageTaskDict",
    "ExportTask",
    "ExportTaskDict",
    "ExportTaskS3Location",
    "ExportTaskS3LocationDict",
    "ExportTaskS3LocationRequest",
    "ExportTaskS3LocationRequestDict",
    "ExportToS3Task",
    "ExportToS3TaskDict",
    "ExportToS3TaskSpecification",
    "ExportToS3TaskSpecificationDict",
    "ExportTransitGatewayRoutesRequest",
    "ExportTransitGatewayRoutesRequestDict",
    "ExportTransitGatewayRoutesResult",
    "ExportTransitGatewayRoutesResultDict",
    "ExportVerifiedAccessInstanceClientConfigurationRequest",
    "ExportVerifiedAccessInstanceClientConfigurationRequestDict",
    "ExportVerifiedAccessInstanceClientConfigurationResult",
    "ExportVerifiedAccessInstanceClientConfigurationResultDict",
    "ExternalAuthorityConfiguration",
    "ExternalAuthorityConfigurationDict",
    "FailedCapacityReservationFleetCancellationResult",
    "FailedCapacityReservationFleetCancellationResultDict",
    "FailedQueuedPurchaseDeletion",
    "FailedQueuedPurchaseDeletionDict",
    "FastLaunchLaunchTemplateSpecificationRequest",
    "FastLaunchLaunchTemplateSpecificationRequestDict",
    "FastLaunchLaunchTemplateSpecificationResponse",
    "FastLaunchLaunchTemplateSpecificationResponseDict",
    "FastLaunchSnapshotConfigurationRequest",
    "FastLaunchSnapshotConfigurationRequestDict",
    "FastLaunchSnapshotConfigurationResponse",
    "FastLaunchSnapshotConfigurationResponseDict",
    "FederatedAuthentication",
    "FederatedAuthenticationDict",
    "FederatedAuthenticationRequest",
    "FederatedAuthenticationRequestDict",
    "Filter",
    "FilterDict",
    "FilterPortRange",
    "FilterPortRangeDict",
    "FirewallStatefulRule",
    "FirewallStatefulRuleDict",
    "FirewallStatelessRule",
    "FirewallStatelessRuleDict",
    "FleetBlockDeviceMappingRequest",
    "FleetBlockDeviceMappingRequestDict",
    "FleetCapacityReservation",
    "FleetCapacityReservationDict",
    "FleetCapacityReservationTargetRequest",
    "FleetCapacityReservationTargetRequestDict",
    "FleetData",
    "FleetDataDict",
    "FleetEbsBlockDeviceRequest",
    "FleetEbsBlockDeviceRequestDict",
    "FleetIamInstanceProfileSpecificationRequest",
    "FleetIamInstanceProfileSpecificationRequestDict",
    "FleetInstanceMetadataOptionsRequest",
    "FleetInstanceMetadataOptionsRequestDict",
    "FleetLaunchTemplateConfig",
    "FleetLaunchTemplateConfigDict",
    "FleetLaunchTemplateConfigRequest",
    "FleetLaunchTemplateConfigRequestDict",
    "FleetLaunchTemplateOverrides",
    "FleetLaunchTemplateOverridesDict",
    "FleetLaunchTemplateOverridesRequest",
    "FleetLaunchTemplateOverridesRequestDict",
    "FleetLaunchTemplateSpecification",
    "FleetLaunchTemplateSpecificationDict",
    "FleetLaunchTemplateSpecificationRequest",
    "FleetLaunchTemplateSpecificationRequestDict",
    "FleetSpotCapacityRebalance",
    "FleetSpotCapacityRebalanceDict",
    "FleetSpotCapacityRebalanceRequest",
    "FleetSpotCapacityRebalanceRequestDict",
    "FleetSpotMaintenanceStrategies",
    "FleetSpotMaintenanceStrategiesDict",
    "FleetSpotMaintenanceStrategiesRequest",
    "FleetSpotMaintenanceStrategiesRequestDict",
    "FlowLog",
    "FlowLogDict",
    "FpgaDeviceInfo",
    "FpgaDeviceInfoDict",
    "FpgaDeviceMemoryInfo",
    "FpgaDeviceMemoryInfoDict",
    "FpgaImage",
    "FpgaImageAttribute",
    "FpgaImageAttributeDict",
    "FpgaImageDict",
    "FpgaImageState",
    "FpgaImageStateDict",
    "FpgaInfo",
    "FpgaInfoDict",
    "GetActiveVpnTunnelStatusRequest",
    "GetActiveVpnTunnelStatusRequestDict",
    "GetActiveVpnTunnelStatusResult",
    "GetActiveVpnTunnelStatusResultDict",
    "GetAllowedImagesSettingsRequest",
    "GetAllowedImagesSettingsRequestDict",
    "GetAllowedImagesSettingsResult",
    "GetAllowedImagesSettingsResultDict",
    "GetAssociatedEnclaveCertificateIamRolesRequest",
    "GetAssociatedEnclaveCertificateIamRolesRequestDict",
    "GetAssociatedEnclaveCertificateIamRolesResult",
    "GetAssociatedEnclaveCertificateIamRolesResultDict",
    "GetAssociatedIpv6PoolCidrsRequest",
    "GetAssociatedIpv6PoolCidrsRequestDict",
    "GetAssociatedIpv6PoolCidrsResult",
    "GetAssociatedIpv6PoolCidrsResultDict",
    "GetAwsNetworkPerformanceDataRequest",
    "GetAwsNetworkPerformanceDataRequestDict",
    "GetAwsNetworkPerformanceDataResult",
    "GetAwsNetworkPerformanceDataResultDict",
    "GetCapacityManagerAttributesRequest",
    "GetCapacityManagerAttributesRequestDict",
    "GetCapacityManagerAttributesResult",
    "GetCapacityManagerAttributesResultDict",
    "GetCapacityManagerMetricDataRequest",
    "GetCapacityManagerMetricDataRequestDict",
    "GetCapacityManagerMetricDataResult",
    "GetCapacityManagerMetricDataResultDict",
    "GetCapacityManagerMetricDimensionsRequest",
    "GetCapacityManagerMetricDimensionsRequestDict",
    "GetCapacityManagerMetricDimensionsResult",
    "GetCapacityManagerMetricDimensionsResultDict",
    "GetCapacityManagerMonitoredTagKeysRequest",
    "GetCapacityManagerMonitoredTagKeysRequestDict",
    "GetCapacityManagerMonitoredTagKeysResult",
    "GetCapacityManagerMonitoredTagKeysResultDict",
    "GetCapacityManagerSupportabilityScoresRequest",
    "GetCapacityManagerSupportabilityScoresRequestDict",
    "GetCapacityManagerSupportabilityScoresResult",
    "GetCapacityManagerSupportabilityScoresResultDict",
    "GetCapacityReservationUsageRequest",
    "GetCapacityReservationUsageRequestDict",
    "GetCapacityReservationUsageResult",
    "GetCapacityReservationUsageResultDict",
    "GetClientVpnEndpointAuthorizationPolicyRequest",
    "GetClientVpnEndpointAuthorizationPolicyRequestDict",
    "GetClientVpnEndpointAuthorizationPolicyResult",
    "GetClientVpnEndpointAuthorizationPolicyResultDict",
    "GetCoipPoolUsageRequest",
    "GetCoipPoolUsageRequestDict",
    "GetCoipPoolUsageResult",
    "GetCoipPoolUsageResultDict",
    "GetConsoleOutputRequest",
    "GetConsoleOutputRequestDict",
    "GetConsoleOutputResult",
    "GetConsoleOutputResultDict",
    "GetConsoleScreenshotRequest",
    "GetConsoleScreenshotRequestDict",
    "GetConsoleScreenshotResult",
    "GetConsoleScreenshotResultDict",
    "GetDeclarativePoliciesReportSummaryRequest",
    "GetDeclarativePoliciesReportSummaryRequestDict",
    "GetDeclarativePoliciesReportSummaryResult",
    "GetDeclarativePoliciesReportSummaryResultDict",
    "GetDefaultCreditSpecificationRequest",
    "GetDefaultCreditSpecificationRequestDict",
    "GetDefaultCreditSpecificationResult",
    "GetDefaultCreditSpecificationResultDict",
    "GetEbsDefaultKmsKeyIdRequest",
    "GetEbsDefaultKmsKeyIdRequestDict",
    "GetEbsDefaultKmsKeyIdResult",
    "GetEbsDefaultKmsKeyIdResultDict",
    "GetEbsEncryptionByDefaultRequest",
    "GetEbsEncryptionByDefaultRequestDict",
    "GetEbsEncryptionByDefaultResult",
    "GetEbsEncryptionByDefaultResultDict",
    "GetEnabledIpamPolicyRequest",
    "GetEnabledIpamPolicyRequestDict",
    "GetEnabledIpamPolicyResult",
    "GetEnabledIpamPolicyResultDict",
    "GetFlowLogsIntegrationTemplateRequest",
    "GetFlowLogsIntegrationTemplateRequestDict",
    "GetFlowLogsIntegrationTemplateResult",
    "GetFlowLogsIntegrationTemplateResultDict",
    "GetGroupsForCapacityReservationRequest",
    "GetGroupsForCapacityReservationRequestDict",
    "GetGroupsForCapacityReservationResult",
    "GetGroupsForCapacityReservationResultDict",
    "GetHostReservationPurchasePreviewRequest",
    "GetHostReservationPurchasePreviewRequestDict",
    "GetHostReservationPurchasePreviewResult",
    "GetHostReservationPurchasePreviewResultDict",
    "GetImageAncestryRequest",
    "GetImageAncestryRequestDict",
    "GetImageAncestryResult",
    "GetImageAncestryResultDict",
    "GetImageBlockPublicAccessStateRequest",
    "GetImageBlockPublicAccessStateRequestDict",
    "GetImageBlockPublicAccessStateResult",
    "GetImageBlockPublicAccessStateResultDict",
    "GetImageFindingsRequest",
    "GetImageFindingsRequestDict",
    "GetImageFindingsResult",
    "GetImageFindingsResultDict",
    "GetInstanceMetadataDefaultsRequest",
    "GetInstanceMetadataDefaultsRequestDict",
    "GetInstanceMetadataDefaultsResult",
    "GetInstanceMetadataDefaultsResultDict",
    "GetInstanceTpmEkPubRequest",
    "GetInstanceTpmEkPubRequestDict",
    "GetInstanceTpmEkPubResult",
    "GetInstanceTpmEkPubResultDict",
    "GetInstanceTypesFromInstanceRequirementsRequest",
    "GetInstanceTypesFromInstanceRequirementsRequestDict",
    "GetInstanceTypesFromInstanceRequirementsResult",
    "GetInstanceTypesFromInstanceRequirementsResultDict",
    "GetInstanceUefiDataRequest",
    "GetInstanceUefiDataRequestDict",
    "GetInstanceUefiDataResult",
    "GetInstanceUefiDataResultDict",
    "GetIpamAddressHistoryRequest",
    "GetIpamAddressHistoryRequestDict",
    "GetIpamAddressHistoryResult",
    "GetIpamAddressHistoryResultDict",
    "GetIpamDiscoveredAccountsRequest",
    "GetIpamDiscoveredAccountsRequestDict",
    "GetIpamDiscoveredAccountsResult",
    "GetIpamDiscoveredAccountsResultDict",
    "GetIpamDiscoveredPublicAddressesRequest",
    "GetIpamDiscoveredPublicAddressesRequestDict",
    "GetIpamDiscoveredPublicAddressesResult",
    "GetIpamDiscoveredPublicAddressesResultDict",
    "GetIpamDiscoveredResourceCidrsRequest",
    "GetIpamDiscoveredResourceCidrsRequestDict",
    "GetIpamDiscoveredResourceCidrsResult",
    "GetIpamDiscoveredResourceCidrsResultDict",
    "GetIpamDiscoveredRoutesRequest",
    "GetIpamDiscoveredRoutesRequestDict",
    "GetIpamDiscoveredRoutesResult",
    "GetIpamDiscoveredRoutesResultDict",
    "GetIpamInternetRegistryAssociationAsnsRequest",
    "GetIpamInternetRegistryAssociationAsnsRequestDict",
    "GetIpamInternetRegistryAssociationAsnsResult",
    "GetIpamInternetRegistryAssociationAsnsResultDict",
    "GetIpamInternetRegistryAssociationCidrsRequest",
    "GetIpamInternetRegistryAssociationCidrsRequestDict",
    "GetIpamInternetRegistryAssociationCidrsResult",
    "GetIpamInternetRegistryAssociationCidrsResultDict",
    "GetIpamPolicyAllocationRulesRequest",
    "GetIpamPolicyAllocationRulesRequestDict",
    "GetIpamPolicyAllocationRulesResult",
    "GetIpamPolicyAllocationRulesResultDict",
    "GetIpamPolicyOrganizationTargetsRequest",
    "GetIpamPolicyOrganizationTargetsRequestDict",
    "GetIpamPolicyOrganizationTargetsResult",
    "GetIpamPolicyOrganizationTargetsResultDict",
    "GetIpamPoolAllocationsRequest",
    "GetIpamPoolAllocationsRequestDict",
    "GetIpamPoolAllocationsResult",
    "GetIpamPoolAllocationsResultDict",
    "GetIpamPoolCidrsRequest",
    "GetIpamPoolCidrsRequestDict",
    "GetIpamPoolCidrsResult",
    "GetIpamPoolCidrsResultDict",
    "GetIpamPrefixListResolverRulesRequest",
    "GetIpamPrefixListResolverRulesRequestDict",
    "GetIpamPrefixListResolverRulesResult",
    "GetIpamPrefixListResolverRulesResultDict",
    "GetIpamPrefixListResolverVersionEntriesRequest",
    "GetIpamPrefixListResolverVersionEntriesRequestDict",
    "GetIpamPrefixListResolverVersionEntriesResult",
    "GetIpamPrefixListResolverVersionEntriesResultDict",
    "GetIpamPrefixListResolverVersionsRequest",
    "GetIpamPrefixListResolverVersionsRequestDict",
    "GetIpamPrefixListResolverVersionsResult",
    "GetIpamPrefixListResolverVersionsResultDict",
    "GetIpamResourceCidrsRequest",
    "GetIpamResourceCidrsRequestDict",
    "GetIpamResourceCidrsResult",
    "GetIpamResourceCidrsResultDict",
    "GetIpamRouteOriginAuthorizationsRequest",
    "GetIpamRouteOriginAuthorizationsRequestDict",
    "GetIpamRouteOriginAuthorizationsResult",
    "GetIpamRouteOriginAuthorizationsResultDict",
    "GetIpamRouteProtectionFindingsRequest",
    "GetIpamRouteProtectionFindingsRequestDict",
    "GetIpamRouteProtectionFindingsResult",
    "GetIpamRouteProtectionFindingsResultDict",
    "GetIpamRoutingPolicyRegistrationDeltasRequest",
    "GetIpamRoutingPolicyRegistrationDeltasRequestDict",
    "GetIpamRoutingPolicyRegistrationDeltasResult",
    "GetIpamRoutingPolicyRegistrationDeltasResultDict",
    "GetIpamRoutingPolicyRegistrationsRequest",
    "GetIpamRoutingPolicyRegistrationsRequestDict",
    "GetIpamRoutingPolicyRegistrationsResult",
    "GetIpamRoutingPolicyRegistrationsResultDict",
    "GetLaunchTemplateDataRequest",
    "GetLaunchTemplateDataRequestDict",
    "GetLaunchTemplateDataResult",
    "GetLaunchTemplateDataResultDict",
    "GetManagedPrefixListAssociationsRequest",
    "GetManagedPrefixListAssociationsRequestDict",
    "GetManagedPrefixListAssociationsResult",
    "GetManagedPrefixListAssociationsResultDict",
    "GetManagedPrefixListEntriesRequest",
    "GetManagedPrefixListEntriesRequestDict",
    "GetManagedPrefixListEntriesResult",
    "GetManagedPrefixListEntriesResultDict",
    "GetManagedResourceVisibilityRequest",
    "GetManagedResourceVisibilityRequestDict",
    "GetManagedResourceVisibilityResult",
    "GetManagedResourceVisibilityResultDict",
    "GetNetworkInsightsAccessScopeAnalysisFindingsRequest",
    "GetNetworkInsightsAccessScopeAnalysisFindingsRequestDict",
    "GetNetworkInsightsAccessScopeAnalysisFindingsResult",
    "GetNetworkInsightsAccessScopeAnalysisFindingsResultDict",
    "GetNetworkInsightsAccessScopeContentRequest",
    "GetNetworkInsightsAccessScopeContentRequestDict",
    "GetNetworkInsightsAccessScopeContentResult",
    "GetNetworkInsightsAccessScopeContentResultDict",
    "GetPasswordDataRequest",
    "GetPasswordDataRequestDict",
    "GetPasswordDataResult",
    "GetPasswordDataResultDict",
    "GetReservedInstancesExchangeQuoteRequest",
    "GetReservedInstancesExchangeQuoteRequestDict",
    "GetReservedInstancesExchangeQuoteResult",
    "GetReservedInstancesExchangeQuoteResultDict",
    "GetRouteServerAssociationsRequest",
    "GetRouteServerAssociationsRequestDict",
    "GetRouteServerAssociationsResult",
    "GetRouteServerAssociationsResultDict",
    "GetRouteServerPropagationsRequest",
    "GetRouteServerPropagationsRequestDict",
    "GetRouteServerPropagationsResult",
    "GetRouteServerPropagationsResultDict",
    "GetRouteServerRoutingDatabaseRequest",
    "GetRouteServerRoutingDatabaseRequestDict",
    "GetRouteServerRoutingDatabaseResult",
    "GetRouteServerRoutingDatabaseResultDict",
    "GetSecurityGroupsForVpcRequest",
    "GetSecurityGroupsForVpcRequestDict",
    "GetSecurityGroupsForVpcResult",
    "GetSecurityGroupsForVpcResultDict",
    "GetSerialConsoleAccessStatusRequest",
    "GetSerialConsoleAccessStatusRequestDict",
    "GetSerialConsoleAccessStatusResult",
    "GetSerialConsoleAccessStatusResultDict",
    "GetSnapshotBlockPublicAccessStateRequest",
    "GetSnapshotBlockPublicAccessStateRequestDict",
    "GetSnapshotBlockPublicAccessStateResult",
    "GetSnapshotBlockPublicAccessStateResultDict",
    "GetSpotPlacementScoresRequest",
    "GetSpotPlacementScoresRequestDict",
    "GetSpotPlacementScoresResult",
    "GetSpotPlacementScoresResultDict",
    "GetSubnetCidrReservationsRequest",
    "GetSubnetCidrReservationsRequestDict",
    "GetSubnetCidrReservationsResult",
    "GetSubnetCidrReservationsResultDict",
    "GetTransitGatewayAttachmentNatConfigurationRequest",
    "GetTransitGatewayAttachmentNatConfigurationRequestDict",
    "GetTransitGatewayAttachmentNatConfigurationResult",
    "GetTransitGatewayAttachmentNatConfigurationResultDict",
    "GetTransitGatewayAttachmentPropagationsRequest",
    "GetTransitGatewayAttachmentPropagationsRequestDict",
    "GetTransitGatewayAttachmentPropagationsResult",
    "GetTransitGatewayAttachmentPropagationsResultDict",
    "GetTransitGatewayMeteringPolicyEntriesRequest",
    "GetTransitGatewayMeteringPolicyEntriesRequestDict",
    "GetTransitGatewayMeteringPolicyEntriesResult",
    "GetTransitGatewayMeteringPolicyEntriesResultDict",
    "GetTransitGatewayMulticastDomainAssociationsRequest",
    "GetTransitGatewayMulticastDomainAssociationsRequestDict",
    "GetTransitGatewayMulticastDomainAssociationsResult",
    "GetTransitGatewayMulticastDomainAssociationsResultDict",
    "GetTransitGatewayPolicyTableAssociationsRequest",
    "GetTransitGatewayPolicyTableAssociationsRequestDict",
    "GetTransitGatewayPolicyTableAssociationsResult",
    "GetTransitGatewayPolicyTableAssociationsResultDict",
    "GetTransitGatewayPolicyTableEntriesRequest",
    "GetTransitGatewayPolicyTableEntriesRequestDict",
    "GetTransitGatewayPolicyTableEntriesResult",
    "GetTransitGatewayPolicyTableEntriesResultDict",
    "GetTransitGatewayPrefixListReferencesRequest",
    "GetTransitGatewayPrefixListReferencesRequestDict",
    "GetTransitGatewayPrefixListReferencesResult",
    "GetTransitGatewayPrefixListReferencesResultDict",
    "GetTransitGatewayRouteTableAssociationsRequest",
    "GetTransitGatewayRouteTableAssociationsRequestDict",
    "GetTransitGatewayRouteTableAssociationsResult",
    "GetTransitGatewayRouteTableAssociationsResultDict",
    "GetTransitGatewayRouteTablePropagationsRequest",
    "GetTransitGatewayRouteTablePropagationsRequestDict",
    "GetTransitGatewayRouteTablePropagationsResult",
    "GetTransitGatewayRouteTablePropagationsResultDict",
    "GetVerifiedAccessEndpointPolicyRequest",
    "GetVerifiedAccessEndpointPolicyRequestDict",
    "GetVerifiedAccessEndpointPolicyResult",
    "GetVerifiedAccessEndpointPolicyResultDict",
    "GetVerifiedAccessEndpointTargetsRequest",
    "GetVerifiedAccessEndpointTargetsRequestDict",
    "GetVerifiedAccessEndpointTargetsResult",
    "GetVerifiedAccessEndpointTargetsResultDict",
    "GetVerifiedAccessGroupPolicyRequest",
    "GetVerifiedAccessGroupPolicyRequestDict",
    "GetVerifiedAccessGroupPolicyResult",
    "GetVerifiedAccessGroupPolicyResultDict",
    "GetVpcResourcesBlockingEncryptionEnforcementRequest",
    "GetVpcResourcesBlockingEncryptionEnforcementRequestDict",
    "GetVpcResourcesBlockingEncryptionEnforcementResult",
    "GetVpcResourcesBlockingEncryptionEnforcementResultDict",
    "GetVpnConnectionDeviceSampleConfigurationRequest",
    "GetVpnConnectionDeviceSampleConfigurationRequestDict",
    "GetVpnConnectionDeviceSampleConfigurationResult",
    "GetVpnConnectionDeviceSampleConfigurationResultDict",
    "GetVpnConnectionDeviceTypesRequest",
    "GetVpnConnectionDeviceTypesRequestDict",
    "GetVpnConnectionDeviceTypesResult",
    "GetVpnConnectionDeviceTypesResultDict",
    "GetVpnTunnelReplacementStatusRequest",
    "GetVpnTunnelReplacementStatusRequestDict",
    "GetVpnTunnelReplacementStatusResult",
    "GetVpnTunnelReplacementStatusResultDict",
    "GpuDeviceInfo",
    "GpuDeviceInfoDict",
    "GpuDeviceMemoryInfo",
    "GpuDeviceMemoryInfoDict",
    "GpuInfo",
    "GpuInfoDict",
    "GroupIdentifier",
    "GroupIdentifierDict",
    "HealthCheckPathDestinationRequestObject",
    "HealthCheckPathDestinationRequestObjectDict",
    "HealthCheckPathDestinationResponseObject",
    "HealthCheckPathDestinationResponseObjectDict",
    "HealthCheckPathRequestObject",
    "HealthCheckPathRequestObjectDict",
    "HealthCheckPathResponseObject",
    "HealthCheckPathResponseObjectDict",
    "HealthCheckPathSourceRequestObject",
    "HealthCheckPathSourceRequestObjectDict",
    "HealthCheckPathSourceResponseObject",
    "HealthCheckPathSourceResponseObjectDict",
    "HibernationOptions",
    "HibernationOptionsDict",
    "HibernationOptionsRequest",
    "HibernationOptionsRequestDict",
    "HistoryRecord",
    "HistoryRecordDict",
    "HistoryRecordEntry",
    "HistoryRecordEntryDict",
    "Host",
    "HostCpuOptions",
    "HostCpuOptionsDict",
    "HostCpuOptionsRequest",
    "HostCpuOptionsRequestDict",
    "HostDict",
    "HostInstance",
    "HostInstanceDict",
    "HostOffering",
    "HostOfferingDict",
    "HostProperties",
    "HostPropertiesDict",
    "HostReservation",
    "HostReservationDict",
    "IamInstanceProfile",
    "IamInstanceProfileAssociation",
    "IamInstanceProfileAssociationDict",
    "IamInstanceProfileDict",
    "IamInstanceProfileSpecification",
    "IamInstanceProfileSpecificationDict",
    "IcmpTypeCode",
    "IcmpTypeCodeDict",
    "IdFormat",
    "IdFormatDict",
    "IkeVersionsListValue",
    "IkeVersionsListValueDict",
    "IkeVersionsRequestListValue",
    "IkeVersionsRequestListValueDict",
    "Image",
    "ImageAncestryEntry",
    "ImageAncestryEntryDict",
    "ImageAttribute",
    "ImageAttributeDict",
    "ImageCriterion",
    "ImageCriterionDict",
    "ImageCriterionRequest",
    "ImageCriterionRequestDict",
    "ImageDict",
    "ImageDiskContainer",
    "ImageDiskContainerDict",
    "ImageFinding",
    "ImageFindingDict",
    "ImageMetadata",
    "ImageMetadataDict",
    "ImageRecycleBinInfo",
    "ImageRecycleBinInfoDict",
    "ImageReference",
    "ImageReferenceDict",
    "ImageUsageReport",
    "ImageUsageReportDict",
    "ImageUsageReportEntry",
    "ImageUsageReportEntryDict",
    "ImageUsageResourceType",
    "ImageUsageResourceTypeDict",
    "ImageUsageResourceTypeOption",
    "ImageUsageResourceTypeOptionDict",
    "ImageUsageResourceTypeOptionRequest",
    "ImageUsageResourceTypeOptionRequestDict",
    "ImageUsageResourceTypeRequest",
    "ImageUsageResourceTypeRequestDict",
    "ImageWatermark",
    "ImageWatermarkDict",
    "ImageWatermarkFilterRequest",
    "ImageWatermarkFilterRequestDict",
    "ImageWatermarkFilterResponse",
    "ImageWatermarkFilterResponseDict",
    "ImportClientVpnClientCertificateRevocationListRequest",
    "ImportClientVpnClientCertificateRevocationListRequestDict",
    "ImportClientVpnClientCertificateRevocationListResult",
    "ImportClientVpnClientCertificateRevocationListResultDict",
    "ImportImageLicenseConfigurationRequest",
    "ImportImageLicenseConfigurationRequestDict",
    "ImportImageLicenseConfigurationResponse",
    "ImportImageLicenseConfigurationResponseDict",
    "ImportImageRequest",
    "ImportImageRequestDict",
    "ImportImageResult",
    "ImportImageResultDict",
    "ImportImageTask",
    "ImportImageTaskDict",
    "ImportInstanceLaunchSpecification",
    "ImportInstanceLaunchSpecificationDict",
    "ImportInstanceRequest",
    "ImportInstanceRequestDict",
    "ImportInstanceResult",
    "ImportInstanceResultDict",
    "ImportInstanceTaskDetails",
    "ImportInstanceTaskDetailsDict",
    "ImportInstanceVolumeDetailItem",
    "ImportInstanceVolumeDetailItemDict",
    "ImportKeyPairRequest",
    "ImportKeyPairRequestDict",
    "ImportKeyPairResult",
    "ImportKeyPairResultDict",
    "ImportSnapshotRequest",
    "ImportSnapshotRequestDict",
    "ImportSnapshotResult",
    "ImportSnapshotResultDict",
    "ImportSnapshotTask",
    "ImportSnapshotTaskDict",
    "ImportVolumeRequest",
    "ImportVolumeRequestDict",
    "ImportVolumeResult",
    "ImportVolumeResultDict",
    "ImportVolumeTaskDetails",
    "ImportVolumeTaskDetailsDict",
    "InferenceAcceleratorInfo",
    "InferenceAcceleratorInfoDict",
    "InferenceDeviceInfo",
    "InferenceDeviceInfoDict",
    "InferenceDeviceMemoryInfo",
    "InferenceDeviceMemoryInfoDict",
    "InitializationStatusDetails",
    "InitializationStatusDetailsDict",
    "Instance",
    "InstanceApplicationStatus",
    "InstanceApplicationStatusDict",
    "InstanceAttachmentEnaSrdSpecification",
    "InstanceAttachmentEnaSrdSpecificationDict",
    "InstanceAttachmentEnaSrdUdpSpecification",
    "InstanceAttachmentEnaSrdUdpSpecificationDict",
    "InstanceAttribute",
    "InstanceAttributeDict",
    "InstanceBlockDeviceMapping",
    "InstanceBlockDeviceMappingDict",
    "InstanceBlockDeviceMappingSpecification",
    "InstanceBlockDeviceMappingSpecificationDict",
    "InstanceCapacity",
    "InstanceCapacityDict",
    "InstanceConnectEndpointDnsNames",
    "InstanceConnectEndpointDnsNamesDict",
    "InstanceConnectEndpointPublicDnsNames",
    "InstanceConnectEndpointPublicDnsNamesDict",
    "InstanceCount",
    "InstanceCountDict",
    "InstanceCreditSpecification",
    "InstanceCreditSpecificationDict",
    "InstanceCreditSpecificationRequest",
    "InstanceCreditSpecificationRequestDict",
    "InstanceDict",
    "InstanceEventWindow",
    "InstanceEventWindowAssociationRequest",
    "InstanceEventWindowAssociationRequestDict",
    "InstanceEventWindowAssociationTarget",
    "InstanceEventWindowAssociationTargetDict",
    "InstanceEventWindowDict",
    "InstanceEventWindowDisassociationRequest",
    "InstanceEventWindowDisassociationRequestDict",
    "InstanceEventWindowStateChange",
    "InstanceEventWindowStateChangeDict",
    "InstanceEventWindowTimeRange",
    "InstanceEventWindowTimeRangeDict",
    "InstanceEventWindowTimeRangeRequest",
    "InstanceEventWindowTimeRangeRequestDict",
    "InstanceExportDetails",
    "InstanceExportDetailsDict",
    "InstanceFamilyCreditSpecification",
    "InstanceFamilyCreditSpecificationDict",
    "InstanceImageMetadata",
    "InstanceImageMetadataDict",
    "InstanceIpv4Prefix",
    "InstanceIpv4PrefixDict",
    "InstanceIpv6Address",
    "InstanceIpv6AddressDict",
    "InstanceIpv6AddressRequest",
    "InstanceIpv6AddressRequestDict",
    "InstanceIpv6Prefix",
    "InstanceIpv6PrefixDict",
    "InstanceMaintenanceOptions",
    "InstanceMaintenanceOptionsDict",
    "InstanceMaintenanceOptionsRequest",
    "InstanceMaintenanceOptionsRequestDict",
    "InstanceMarketOptionsRequest",
    "InstanceMarketOptionsRequestDict",
    "InstanceMetadataDefaultsResponse",
    "InstanceMetadataDefaultsResponseDict",
    "InstanceMetadataOptionsRequest",
    "InstanceMetadataOptionsRequestDict",
    "InstanceMetadataOptionsResponse",
    "InstanceMetadataOptionsResponseAmazonElasticComputeCloudOperationsApi",
    "InstanceMetadataOptionsResponseAmazonElasticComputeCloudOperationsApiDict",
    "InstanceMetadataOptionsResponseDict",
    "InstanceMonitoring",
    "InstanceMonitoringDict",
    "InstanceNetworkInterface",
    "InstanceNetworkInterfaceAssociation",
    "InstanceNetworkInterfaceAssociationDict",
    "InstanceNetworkInterfaceAttachment",
    "InstanceNetworkInterfaceAttachmentDict",
    "InstanceNetworkInterfaceDict",
    "InstanceNetworkInterfaceSpecification",
    "InstanceNetworkInterfaceSpecificationDict",
    "InstanceNetworkPerformanceOptions",
    "InstanceNetworkPerformanceOptionsDict",
    "InstanceNetworkPerformanceOptionsRequest",
    "InstanceNetworkPerformanceOptionsRequestDict",
    "InstancePrivateIpAddress",
    "InstancePrivateIpAddressDict",
    "InstanceRequirements",
    "InstanceRequirementsDict",
    "InstanceRequirementsRequest",
    "InstanceRequirementsRequestDict",
    "InstanceRequirementsWithMetadataRequest",
    "InstanceRequirementsWithMetadataRequestDict",
    "InstanceSecondaryInterface",
    "InstanceSecondaryInterfaceAttachment",
    "InstanceSecondaryInterfaceAttachmentDict",
    "InstanceSecondaryInterfaceDict",
    "InstanceSecondaryInterfacePrivateIpAddress",
    "InstanceSecondaryInterfacePrivateIpAddressDict",
    "InstanceSecondaryInterfacePrivateIpAddressRequest",
    "InstanceSecondaryInterfacePrivateIpAddressRequestDict",
    "InstanceSecondaryInterfaceSpecificationRequest",
    "InstanceSecondaryInterfaceSpecificationRequestDict",
    "InstanceSpecification",
    "InstanceSpecificationDict",
    "InstanceState",
    "InstanceStateChange",
    "InstanceStateChangeDict",
    "InstanceStateDict",
    "InstanceStatus",
    "InstanceStatusDetails",
    "InstanceStatusDetailsDict",
    "InstanceStatusDict",
    "InstanceStatusEvent",
    "InstanceStatusEventAmazonElasticComputeCloudOperationsApi",
    "InstanceStatusEventAmazonElasticComputeCloudOperationsApiDict",
    "InstanceStatusEventDict",
    "InstanceStatusSummary",
    "InstanceStatusSummaryDict",
    "InstanceStorageInfo",
    "InstanceStorageInfoDict",
    "InstanceTagNotificationAttribute",
    "InstanceTagNotificationAttributeDict",
    "InstanceTopology",
    "InstanceTopologyDict",
    "InstanceTypeInfo",
    "InstanceTypeInfoDict",
    "InstanceTypeInfoFromInstanceRequirements",
    "InstanceTypeInfoFromInstanceRequirementsDict",
    "InstanceTypeItem",
    "InstanceTypeItemDict",
    "InstanceTypeOffering",
    "InstanceTypeOfferingDict",
    "InstanceTypeSpecification",
    "InstanceTypeSpecificationDict",
    "InstanceTypeSpecificationRequest",
    "InstanceTypeSpecificationRequestDict",
    "InstanceUsage",
    "InstanceUsageDict",
    "IntegrateServices",
    "IntegrateServicesDict",
    "InternetGateway",
    "InternetGatewayAttachment",
    "InternetGatewayAttachmentDict",
    "InternetGatewayDict",
    "InterruptibleCapacityAllocation",
    "InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApi",
    "InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApiDict",
    "InterruptibleCapacityAllocationDict",
    "InterruptionInfo",
    "InterruptionInfoDict",
    "IpPermission",
    "IpPermissionDict",
    "IpRange",
    "IpRangeDict",
    "Ipam",
    "IpamAddressHistoryRecord",
    "IpamAddressHistoryRecordDict",
    "IpamCidrAuthorizationContext",
    "IpamCidrAuthorizationContextDict",
    "IpamDict",
    "IpamDiscoveredAccount",
    "IpamDiscoveredAccountDict",
    "IpamDiscoveredPublicAddress",
    "IpamDiscoveredPublicAddressDict",
    "IpamDiscoveredResourceCidr",
    "IpamDiscoveredResourceCidrDict",
    "IpamDiscoveredRoute",
    "IpamDiscoveredRouteDict",
    "IpamDiscoveryFailureReason",
    "IpamDiscoveryFailureReasonDict",
    "IpamExternalResourceVerificationToken",
    "IpamExternalResourceVerificationTokenDict",
    "IpamInternetRegistryAssociation",
    "IpamInternetRegistryAssociationAsn",
    "IpamInternetRegistryAssociationAsnDict",
    "IpamInternetRegistryAssociationCidr",
    "IpamInternetRegistryAssociationCidrDict",
    "IpamInternetRegistryAssociationDict",
    "IpamOperatingRegion",
    "IpamOperatingRegionDict",
    "IpamOrganizationalUnitExclusion",
    "IpamOrganizationalUnitExclusionDict",
    "IpamPolicy",
    "IpamPolicyAllocationRule",
    "IpamPolicyAllocationRuleDict",
    "IpamPolicyAllocationRuleRequest",
    "IpamPolicyAllocationRuleRequestDict",
    "IpamPolicyDict",
    "IpamPolicyDocument",
    "IpamPolicyDocumentDict",
    "IpamPolicyOrganizationTarget",
    "IpamPolicyOrganizationTargetDict",
    "IpamPool",
    "IpamPoolAllocation",
    "IpamPoolAllocationAmazonElasticComputeCloudOperationsApi",
    "IpamPoolAllocationAmazonElasticComputeCloudOperationsApiDict",
    "IpamPoolAllocationDict",
    "IpamPoolCidr",
    "IpamPoolCidrDict",
    "IpamPoolCidrFailureReason",
    "IpamPoolCidrFailureReasonDict",
    "IpamPoolDict",
    "IpamPoolSourceResource",
    "IpamPoolSourceResourceDict",
    "IpamPoolSourceResourceRequest",
    "IpamPoolSourceResourceRequestDict",
    "IpamPrefixListResolver",
    "IpamPrefixListResolverDict",
    "IpamPrefixListResolverRule",
    "IpamPrefixListResolverRuleCondition",
    "IpamPrefixListResolverRuleConditionDict",
    "IpamPrefixListResolverRuleConditionRequest",
    "IpamPrefixListResolverRuleConditionRequestDict",
    "IpamPrefixListResolverRuleDict",
    "IpamPrefixListResolverRuleRequest",
    "IpamPrefixListResolverRuleRequestDict",
    "IpamPrefixListResolverTarget",
    "IpamPrefixListResolverTargetDict",
    "IpamPrefixListResolverVersion",
    "IpamPrefixListResolverVersionDict",
    "IpamPrefixListResolverVersionEntry",
    "IpamPrefixListResolverVersionEntryDict",
    "IpamPublicAddressSecurityGroup",
    "IpamPublicAddressSecurityGroupDict",
    "IpamPublicAddressTag",
    "IpamPublicAddressTagDict",
    "IpamPublicAddressTags",
    "IpamPublicAddressTagsDict",
    "IpamResourceCidr",
    "IpamResourceCidrDict",
    "IpamResourceDiscovery",
    "IpamResourceDiscoveryAssociation",
    "IpamResourceDiscoveryAssociationAmazonElasticComputeCloudOperationsApi",
    "IpamResourceDiscoveryAssociationAmazonElasticComputeCloudOperationsApiDict",
    "IpamResourceDiscoveryAssociationDict",
    "IpamResourceDiscoveryDict",
    "IpamResourceTag",
    "IpamResourceTagDict",
    "IpamRouteOriginAuthorization",
    "IpamRouteOriginAuthorizationDict",
    "IpamRouteOriginAuthorizationInfo",
    "IpamRouteOriginAuthorizationInfoDict",
    "IpamRouteOverlap",
    "IpamRouteOverlapDict",
    "IpamRouteProtectionFinding",
    "IpamRouteProtectionFindingDict",
    "IpamRoutingPolicyRegistration",
    "IpamRoutingPolicyRegistrationDelta",
    "IpamRoutingPolicyRegistrationDeltaAmazonElasticComputeCloudOperationsApi",
    "IpamRoutingPolicyRegistrationDeltaAmazonElasticComputeCloudOperationsApiDict",
    "IpamRoutingPolicyRegistrationDeltaDict",
    "IpamRoutingPolicyRegistrationDict",
    "IpamScope",
    "IpamScopeDict",
    "IpamScopeExternalAuthorityConfiguration",
    "IpamScopeExternalAuthorityConfigurationDict",
    "Ipv4PrefixSpecification",
    "Ipv4PrefixSpecificationDict",
    "Ipv4PrefixSpecificationRequest",
    "Ipv4PrefixSpecificationRequestDict",
    "Ipv4PrefixSpecificationResponse",
    "Ipv4PrefixSpecificationResponseDict",
    "Ipv6CidrAssociation",
    "Ipv6CidrAssociationDict",
    "Ipv6CidrBlock",
    "Ipv6CidrBlockDict",
    "Ipv6Pool",
    "Ipv6PoolDict",
    "Ipv6PrefixSpecification",
    "Ipv6PrefixSpecificationDict",
    "Ipv6PrefixSpecificationRequest",
    "Ipv6PrefixSpecificationRequestDict",
    "Ipv6PrefixSpecificationResponse",
    "Ipv6PrefixSpecificationResponseDict",
    "Ipv6Range",
    "Ipv6RangeDict",
    "KeyPair",
    "KeyPairDict",
    "KeyPairInfo",
    "KeyPairInfoDict",
    "LastError",
    "LastErrorDict",
    "LaunchPermission",
    "LaunchPermissionDict",
    "LaunchPermissionModifications",
    "LaunchPermissionModificationsDict",
    "LaunchSpecification",
    "LaunchSpecificationDict",
    "LaunchTemplate",
    "LaunchTemplateAndOverridesResponse",
    "LaunchTemplateAndOverridesResponseDict",
    "LaunchTemplateBlockDeviceMapping",
    "LaunchTemplateBlockDeviceMappingDict",
    "LaunchTemplateBlockDeviceMappingRequest",
    "LaunchTemplateBlockDeviceMappingRequestDict",
    "LaunchTemplateCapacityReservationSpecificationRequest",
    "LaunchTemplateCapacityReservationSpecificationRequestDict",
    "LaunchTemplateCapacityReservationSpecificationResponse",
    "LaunchTemplateCapacityReservationSpecificationResponseDict",
    "LaunchTemplateConfig",
    "LaunchTemplateConfigDict",
    "LaunchTemplateCpuOptions",
    "LaunchTemplateCpuOptionsAmazonElasticComputeCloudOperationsApi",
    "LaunchTemplateCpuOptionsAmazonElasticComputeCloudOperationsApiDict",
    "LaunchTemplateCpuOptionsDict",
    "LaunchTemplateCpuOptionsRequest",
    "LaunchTemplateCpuOptionsRequestDict",
    "LaunchTemplateDict",
    "LaunchTemplateEbsBlockDevice",
    "LaunchTemplateEbsBlockDeviceAmazonElasticComputeCloudOperationsApi",
    "LaunchTemplateEbsBlockDeviceAmazonElasticComputeCloudOperationsApiDict",
    "LaunchTemplateEbsBlockDeviceDict",
    "LaunchTemplateEbsBlockDeviceRequest",
    "LaunchTemplateEbsBlockDeviceRequestDict",
    "LaunchTemplateElasticInferenceAccelerator",
    "LaunchTemplateElasticInferenceAcceleratorDict",
    "LaunchTemplateElasticInferenceAcceleratorResponse",
    "LaunchTemplateElasticInferenceAcceleratorResponseDict",
    "LaunchTemplateEnaSrdSpecification",
    "LaunchTemplateEnaSrdSpecificationDict",
    "LaunchTemplateEnaSrdUdpSpecification",
    "LaunchTemplateEnaSrdUdpSpecificationDict",
    "LaunchTemplateEnclaveOptions",
    "LaunchTemplateEnclaveOptionsDict",
    "LaunchTemplateEnclaveOptionsRequest",
    "LaunchTemplateEnclaveOptionsRequestDict",
    "LaunchTemplateHibernationOptions",
    "LaunchTemplateHibernationOptionsDict",
    "LaunchTemplateHibernationOptionsRequest",
    "LaunchTemplateHibernationOptionsRequestDict",
    "LaunchTemplateIamInstanceProfileSpecification",
    "LaunchTemplateIamInstanceProfileSpecificationDict",
    "LaunchTemplateIamInstanceProfileSpecificationRequest",
    "LaunchTemplateIamInstanceProfileSpecificationRequestDict",
    "LaunchTemplateInstanceMaintenanceOptions",
    "LaunchTemplateInstanceMaintenanceOptionsDict",
    "LaunchTemplateInstanceMaintenanceOptionsRequest",
    "LaunchTemplateInstanceMaintenanceOptionsRequestDict",
    "LaunchTemplateInstanceMarketOptions",
    "LaunchTemplateInstanceMarketOptionsAmazonElasticComputeCloudOperationsApi",
    "LaunchTemplateInstanceMarketOptionsAmazonElasticComputeCloudOperationsApiDict",
    "LaunchTemplateInstanceMarketOptionsDict",
    "LaunchTemplateInstanceMarketOptionsRequest",
    "LaunchTemplateInstanceMarketOptionsRequestDict",
    "LaunchTemplateInstanceMetadataOptions",
    "LaunchTemplateInstanceMetadataOptionsAmazonElasticComputeCloudOperationsApi",
    "LaunchTemplateInstanceMetadataOptionsAmazonElasticComputeCloudOperationsApiDict",
    "LaunchTemplateInstanceMetadataOptionsDict",
    "LaunchTemplateInstanceMetadataOptionsRequest",
    "LaunchTemplateInstanceMetadataOptionsRequestDict",
    "LaunchTemplateInstanceNetworkInterfaceSpecification",
    "LaunchTemplateInstanceNetworkInterfaceSpecificationDict",
    "LaunchTemplateInstanceNetworkInterfaceSpecificationRequest",
    "LaunchTemplateInstanceNetworkInterfaceSpecificationRequestDict",
    "LaunchTemplateInstanceSecondaryInterfaceSpecification",
    "LaunchTemplateInstanceSecondaryInterfaceSpecificationAmazonElasticComputeCloudOperationsApi",
    "LaunchTemplateInstanceSecondaryInterfaceSpecificationAmazonElasticComputeCloudOperationsApiDict",
    "LaunchTemplateInstanceSecondaryInterfaceSpecificationDict",
    "LaunchTemplateInstanceSecondaryInterfaceSpecificationRequest",
    "LaunchTemplateInstanceSecondaryInterfaceSpecificationRequestDict",
    "LaunchTemplateLicenseConfiguration",
    "LaunchTemplateLicenseConfigurationDict",
    "LaunchTemplateLicenseConfigurationRequest",
    "LaunchTemplateLicenseConfigurationRequestDict",
    "LaunchTemplateNetworkPerformanceOptions",
    "LaunchTemplateNetworkPerformanceOptionsDict",
    "LaunchTemplateNetworkPerformanceOptionsRequest",
    "LaunchTemplateNetworkPerformanceOptionsRequestDict",
    "LaunchTemplateOverrides",
    "LaunchTemplateOverridesDict",
    "LaunchTemplatePlacement",
    "LaunchTemplatePlacementAmazonElasticComputeCloudOperationsApi",
    "LaunchTemplatePlacementAmazonElasticComputeCloudOperationsApiDict",
    "LaunchTemplatePlacementDict",
    "LaunchTemplatePlacementRequest",
    "LaunchTemplatePlacementRequestDict",
    "LaunchTemplatePrivateDnsNameOptions",
    "LaunchTemplatePrivateDnsNameOptionsDict",
    "LaunchTemplatePrivateDnsNameOptionsRequest",
    "LaunchTemplatePrivateDnsNameOptionsRequestDict",
    "LaunchTemplateSpecification",
    "LaunchTemplateSpecificationDict",
    "LaunchTemplateSpotMarketOptions",
    "LaunchTemplateSpotMarketOptionsDict",
    "LaunchTemplateSpotMarketOptionsRequest",
    "LaunchTemplateSpotMarketOptionsRequestDict",
    "LaunchTemplateTagSpecification",
    "LaunchTemplateTagSpecificationDict",
    "LaunchTemplateTagSpecificationRequest",
    "LaunchTemplateTagSpecificationRequestDict",
    "LaunchTemplateVersion",
    "LaunchTemplateVersionDict",
    "LaunchTemplatesMonitoring",
    "LaunchTemplatesMonitoringDict",
    "LaunchTemplatesMonitoringRequest",
    "LaunchTemplatesMonitoringRequestDict",
    "LicenseConfiguration",
    "LicenseConfigurationDict",
    "LicenseConfigurationRequest",
    "LicenseConfigurationRequestDict",
    "ListImagesInRecycleBinRequest",
    "ListImagesInRecycleBinRequestDict",
    "ListImagesInRecycleBinResult",
    "ListImagesInRecycleBinResultDict",
    "ListSnapshotsInRecycleBinRequest",
    "ListSnapshotsInRecycleBinRequestDict",
    "ListSnapshotsInRecycleBinResult",
    "ListSnapshotsInRecycleBinResultDict",
    "ListVolumesInRecycleBinRequest",
    "ListVolumesInRecycleBinRequestDict",
    "ListVolumesInRecycleBinResult",
    "ListVolumesInRecycleBinResultDict",
    "LoadBalancersConfig",
    "LoadBalancersConfigDict",
    "LoadPermission",
    "LoadPermissionDict",
    "LoadPermissionModifications",
    "LoadPermissionModificationsDict",
    "LoadPermissionRequest",
    "LoadPermissionRequestDict",
    "LocalGateway",
    "LocalGatewayDict",
    "LocalGatewayRoute",
    "LocalGatewayRouteDict",
    "LocalGatewayRouteTable",
    "LocalGatewayRouteTableDict",
    "LocalGatewayRouteTableVirtualInterfaceGroupAssociation",
    "LocalGatewayRouteTableVirtualInterfaceGroupAssociationDict",
    "LocalGatewayRouteTableVpcAssociation",
    "LocalGatewayRouteTableVpcAssociationDict",
    "LocalGatewayVirtualInterface",
    "LocalGatewayVirtualInterfaceDict",
    "LocalGatewayVirtualInterfaceGroup",
    "LocalGatewayVirtualInterfaceGroupDict",
    "LockSnapshotRequest",
    "LockSnapshotRequestDict",
    "LockSnapshotResult",
    "LockSnapshotResultDict",
    "LockedSnapshotsInfo",
    "LockedSnapshotsInfoDict",
    "MacHost",
    "MacHostDict",
    "MacModificationTask",
    "MacModificationTaskDict",
    "MacSystemIntegrityProtectionConfiguration",
    "MacSystemIntegrityProtectionConfigurationDict",
    "MacSystemIntegrityProtectionConfigurationRequest",
    "MacSystemIntegrityProtectionConfigurationRequestDict",
    "MaintenanceDetails",
    "MaintenanceDetailsDict",
    "ManagedPrefixList",
    "ManagedPrefixListAmazonElasticComputeCloudOperationsApi",
    "ManagedPrefixListAmazonElasticComputeCloudOperationsApiDict",
    "ManagedPrefixListDict",
    "ManagedResourceVisibilitySettings",
    "ManagedResourceVisibilitySettingsDict",
    "MediaAcceleratorInfo",
    "MediaAcceleratorInfoDict",
    "MediaDeviceInfo",
    "MediaDeviceInfoDict",
    "MediaDeviceMemoryInfo",
    "MediaDeviceMemoryInfoDict",
    "MemoryGiBPerVCpu",
    "MemoryGiBPerVCpuDict",
    "MemoryGiBPerVCpuRequest",
    "MemoryGiBPerVCpuRequestDict",
    "MemoryInfo",
    "MemoryInfoDict",
    "MemoryMiB",
    "MemoryMiBDict",
    "MemoryMiBRequest",
    "MemoryMiBRequestDict",
    "MetricDataResult",
    "MetricDataResultDict",
    "MetricPoint",
    "MetricPointDict",
    "MetricValue",
    "MetricValueDict",
    "ModificationQuoteCurrentConfiguration",
    "ModificationQuoteCurrentConfigurationDict",
    "ModificationReservationUpdate",
    "ModificationReservationUpdateDict",
    "ModificationTerms",
    "ModificationTermsDict",
    "ModifyAccountVpcEncryptionControlRequest",
    "ModifyAccountVpcEncryptionControlRequestDict",
    "ModifyAccountVpcEncryptionControlResult",
    "ModifyAccountVpcEncryptionControlResultDict",
    "ModifyAddressAttributeRequest",
    "ModifyAddressAttributeRequestDict",
    "ModifyAddressAttributeResult",
    "ModifyAddressAttributeResultDict",
    "ModifyApplicationStatusCheckRequest",
    "ModifyApplicationStatusCheckRequestDict",
    "ModifyApplicationStatusCheckResult",
    "ModifyApplicationStatusCheckResultDict",
    "ModifyAvailabilityZoneGroupRequest",
    "ModifyAvailabilityZoneGroupRequestDict",
    "ModifyAvailabilityZoneGroupResult",
    "ModifyAvailabilityZoneGroupResultDict",
    "ModifyCapacityReservationFleetRequest",
    "ModifyCapacityReservationFleetRequestDict",
    "ModifyCapacityReservationFleetResult",
    "ModifyCapacityReservationFleetResultDict",
    "ModifyCapacityReservationRequest",
    "ModifyCapacityReservationRequestDict",
    "ModifyCapacityReservationResult",
    "ModifyCapacityReservationResultDict",
    "ModifyClientVpnEndpointAuthorizationPolicyRequest",
    "ModifyClientVpnEndpointAuthorizationPolicyRequestDict",
    "ModifyClientVpnEndpointAuthorizationPolicyResult",
    "ModifyClientVpnEndpointAuthorizationPolicyResultDict",
    "ModifyClientVpnEndpointRequest",
    "ModifyClientVpnEndpointRequestDict",
    "ModifyClientVpnEndpointResult",
    "ModifyClientVpnEndpointResultDict",
    "ModifyDefaultCreditSpecificationRequest",
    "ModifyDefaultCreditSpecificationRequestDict",
    "ModifyDefaultCreditSpecificationResult",
    "ModifyDefaultCreditSpecificationResultDict",
    "ModifyEbsDefaultKmsKeyIdRequest",
    "ModifyEbsDefaultKmsKeyIdRequestDict",
    "ModifyEbsDefaultKmsKeyIdResult",
    "ModifyEbsDefaultKmsKeyIdResultDict",
    "ModifyFleetRequest",
    "ModifyFleetRequestDict",
    "ModifyFleetResult",
    "ModifyFleetResultDict",
    "ModifyFpgaImageAttributeRequest",
    "ModifyFpgaImageAttributeRequestDict",
    "ModifyFpgaImageAttributeResult",
    "ModifyFpgaImageAttributeResultDict",
    "ModifyHostsRequest",
    "ModifyHostsRequestDict",
    "ModifyHostsResult",
    "ModifyHostsResultDict",
    "ModifyIdFormatRequest",
    "ModifyIdFormatRequestDict",
    "ModifyIdentityIdFormatRequest",
    "ModifyIdentityIdFormatRequestDict",
    "ModifyImageAttributeRequest",
    "ModifyImageAttributeRequestDict",
    "ModifyInstanceAttributeRequest",
    "ModifyInstanceAttributeRequestDict",
    "ModifyInstanceCapacityReservationAttributesRequest",
    "ModifyInstanceCapacityReservationAttributesRequestDict",
    "ModifyInstanceCapacityReservationAttributesResult",
    "ModifyInstanceCapacityReservationAttributesResultDict",
    "ModifyInstanceConnectEndpointRequest",
    "ModifyInstanceConnectEndpointRequestDict",
    "ModifyInstanceConnectEndpointResult",
    "ModifyInstanceConnectEndpointResultDict",
    "ModifyInstanceCpuOptionsRequest",
    "ModifyInstanceCpuOptionsRequestDict",
    "ModifyInstanceCpuOptionsResult",
    "ModifyInstanceCpuOptionsResultDict",
    "ModifyInstanceCreditSpecificationRequest",
    "ModifyInstanceCreditSpecificationRequestDict",
    "ModifyInstanceCreditSpecificationResult",
    "ModifyInstanceCreditSpecificationResultDict",
    "ModifyInstanceEventStartTimeRequest",
    "ModifyInstanceEventStartTimeRequestDict",
    "ModifyInstanceEventStartTimeResult",
    "ModifyInstanceEventStartTimeResultDict",
    "ModifyInstanceEventWindowRequest",
    "ModifyInstanceEventWindowRequestDict",
    "ModifyInstanceEventWindowResult",
    "ModifyInstanceEventWindowResultDict",
    "ModifyInstanceMaintenanceOptionsRequest",
    "ModifyInstanceMaintenanceOptionsRequestDict",
    "ModifyInstanceMaintenanceOptionsResult",
    "ModifyInstanceMaintenanceOptionsResultDict",
    "ModifyInstanceMetadataDefaultsRequest",
    "ModifyInstanceMetadataDefaultsRequestDict",
    "ModifyInstanceMetadataDefaultsResult",
    "ModifyInstanceMetadataDefaultsResultDict",
    "ModifyInstanceMetadataOptionsRequest",
    "ModifyInstanceMetadataOptionsRequestDict",
    "ModifyInstanceMetadataOptionsResult",
    "ModifyInstanceMetadataOptionsResultDict",
    "ModifyInstanceNetworkPerformanceRequest",
    "ModifyInstanceNetworkPerformanceRequestDict",
    "ModifyInstanceNetworkPerformanceResult",
    "ModifyInstanceNetworkPerformanceResultDict",
    "ModifyInstancePlacementRequest",
    "ModifyInstancePlacementRequestDict",
    "ModifyInstancePlacementResult",
    "ModifyInstancePlacementResultDict",
    "ModifyIpamPolicyAllocationRulesRequest",
    "ModifyIpamPolicyAllocationRulesRequestDict",
    "ModifyIpamPolicyAllocationRulesResult",
    "ModifyIpamPolicyAllocationRulesResultDict",
    "ModifyIpamPoolAllocationRequest",
    "ModifyIpamPoolAllocationRequestDict",
    "ModifyIpamPoolAllocationResult",
    "ModifyIpamPoolAllocationResultDict",
    "ModifyIpamPoolRequest",
    "ModifyIpamPoolRequestDict",
    "ModifyIpamPoolResult",
    "ModifyIpamPoolResultDict",
    "ModifyIpamPrefixListResolverRequest",
    "ModifyIpamPrefixListResolverRequestDict",
    "ModifyIpamPrefixListResolverResult",
    "ModifyIpamPrefixListResolverResultDict",
    "ModifyIpamPrefixListResolverTargetRequest",
    "ModifyIpamPrefixListResolverTargetRequestDict",
    "ModifyIpamPrefixListResolverTargetResult",
    "ModifyIpamPrefixListResolverTargetResultDict",
    "ModifyIpamRequest",
    "ModifyIpamRequestDict",
    "ModifyIpamResourceCidrRequest",
    "ModifyIpamResourceCidrRequestDict",
    "ModifyIpamResourceCidrResult",
    "ModifyIpamResourceCidrResultDict",
    "ModifyIpamResourceDiscoveryRequest",
    "ModifyIpamResourceDiscoveryRequestDict",
    "ModifyIpamResourceDiscoveryResult",
    "ModifyIpamResourceDiscoveryResultDict",
    "ModifyIpamResult",
    "ModifyIpamResultDict",
    "ModifyIpamRoutingPolicyRegistrationRequest",
    "ModifyIpamRoutingPolicyRegistrationRequestDict",
    "ModifyIpamRoutingPolicyRegistrationResult",
    "ModifyIpamRoutingPolicyRegistrationResultDict",
    "ModifyIpamScopeRequest",
    "ModifyIpamScopeRequestDict",
    "ModifyIpamScopeResult",
    "ModifyIpamScopeResultDict",
    "ModifyLaunchTemplateRequest",
    "ModifyLaunchTemplateRequestDict",
    "ModifyLaunchTemplateResult",
    "ModifyLaunchTemplateResultDict",
    "ModifyLocalGatewayRouteRequest",
    "ModifyLocalGatewayRouteRequestDict",
    "ModifyLocalGatewayRouteResult",
    "ModifyLocalGatewayRouteResultDict",
    "ModifyManagedPrefixListRequest",
    "ModifyManagedPrefixListRequestDict",
    "ModifyManagedPrefixListResult",
    "ModifyManagedPrefixListResultDict",
    "ModifyManagedResourceVisibilityRequest",
    "ModifyManagedResourceVisibilityRequestDict",
    "ModifyManagedResourceVisibilityResult",
    "ModifyManagedResourceVisibilityResultDict",
    "ModifyNetworkInterfaceAttributeRequest",
    "ModifyNetworkInterfaceAttributeRequestDict",
    "ModifyPrivateDnsNameOptionsRequest",
    "ModifyPrivateDnsNameOptionsRequestDict",
    "ModifyPrivateDnsNameOptionsResult",
    "ModifyPrivateDnsNameOptionsResultDict",
    "ModifyPublicIpDnsNameOptionsRequest",
    "ModifyPublicIpDnsNameOptionsRequestDict",
    "ModifyPublicIpDnsNameOptionsResult",
    "ModifyPublicIpDnsNameOptionsResultDict",
    "ModifyReservedInstancesRequest",
    "ModifyReservedInstancesRequestDict",
    "ModifyReservedInstancesResult",
    "ModifyReservedInstancesResultDict",
    "ModifyRouteServerRequest",
    "ModifyRouteServerRequestDict",
    "ModifyRouteServerResult",
    "ModifyRouteServerResultDict",
    "ModifySecurityGroupRulesRequest",
    "ModifySecurityGroupRulesRequestDict",
    "ModifySecurityGroupRulesResult",
    "ModifySecurityGroupRulesResultDict",
    "ModifySnapshotAttributeRequest",
    "ModifySnapshotAttributeRequestDict",
    "ModifySnapshotTierRequest",
    "ModifySnapshotTierRequestDict",
    "ModifySnapshotTierResult",
    "ModifySnapshotTierResultDict",
    "ModifySpotFleetRequestRequest",
    "ModifySpotFleetRequestRequestDict",
    "ModifySpotFleetRequestResponse",
    "ModifySpotFleetRequestResponseDict",
    "ModifySubnetAttributeRequest",
    "ModifySubnetAttributeRequestDict",
    "ModifyTrafficMirrorFilterNetworkServicesRequest",
    "ModifyTrafficMirrorFilterNetworkServicesRequestDict",
    "ModifyTrafficMirrorFilterNetworkServicesResult",
    "ModifyTrafficMirrorFilterNetworkServicesResultDict",
    "ModifyTrafficMirrorFilterRuleRequest",
    "ModifyTrafficMirrorFilterRuleRequestDict",
    "ModifyTrafficMirrorFilterRuleResult",
    "ModifyTrafficMirrorFilterRuleResultDict",
    "ModifyTrafficMirrorSessionRequest",
    "ModifyTrafficMirrorSessionRequestDict",
    "ModifyTrafficMirrorSessionResult",
    "ModifyTrafficMirrorSessionResultDict",
    "ModifyTransitGatewayAttachmentNatConfigurationRequest",
    "ModifyTransitGatewayAttachmentNatConfigurationRequestDict",
    "ModifyTransitGatewayAttachmentNatConfigurationResult",
    "ModifyTransitGatewayAttachmentNatConfigurationResultDict",
    "ModifyTransitGatewayMeteringPolicyRequest",
    "ModifyTransitGatewayMeteringPolicyRequestDict",
    "ModifyTransitGatewayMeteringPolicyResult",
    "ModifyTransitGatewayMeteringPolicyResultDict",
    "ModifyTransitGatewayOptions",
    "ModifyTransitGatewayOptionsDict",
    "ModifyTransitGatewayPolicyTableEntryRequest",
    "ModifyTransitGatewayPolicyTableEntryRequestDict",
    "ModifyTransitGatewayPolicyTableEntryResult",
    "ModifyTransitGatewayPolicyTableEntryResultDict",
    "ModifyTransitGatewayPrefixListReferenceRequest",
    "ModifyTransitGatewayPrefixListReferenceRequestDict",
    "ModifyTransitGatewayPrefixListReferenceResult",
    "ModifyTransitGatewayPrefixListReferenceResultDict",
    "ModifyTransitGatewayRequest",
    "ModifyTransitGatewayRequestDict",
    "ModifyTransitGatewayResult",
    "ModifyTransitGatewayResultDict",
    "ModifyTransitGatewayVpcAttachmentRequest",
    "ModifyTransitGatewayVpcAttachmentRequestDict",
    "ModifyTransitGatewayVpcAttachmentRequestOptions",
    "ModifyTransitGatewayVpcAttachmentRequestOptionsDict",
    "ModifyTransitGatewayVpcAttachmentResult",
    "ModifyTransitGatewayVpcAttachmentResultDict",
    "ModifyVerifiedAccessEndpointCidrOptions",
    "ModifyVerifiedAccessEndpointCidrOptionsDict",
    "ModifyVerifiedAccessEndpointEniOptions",
    "ModifyVerifiedAccessEndpointEniOptionsDict",
    "ModifyVerifiedAccessEndpointLoadBalancerOptions",
    "ModifyVerifiedAccessEndpointLoadBalancerOptionsDict",
    "ModifyVerifiedAccessEndpointPolicyRequest",
    "ModifyVerifiedAccessEndpointPolicyRequestDict",
    "ModifyVerifiedAccessEndpointPolicyResult",
    "ModifyVerifiedAccessEndpointPolicyResultDict",
    "ModifyVerifiedAccessEndpointPortRange",
    "ModifyVerifiedAccessEndpointPortRangeDict",
    "ModifyVerifiedAccessEndpointRdsOptions",
    "ModifyVerifiedAccessEndpointRdsOptionsDict",
    "ModifyVerifiedAccessEndpointRequest",
    "ModifyVerifiedAccessEndpointRequestDict",
    "ModifyVerifiedAccessEndpointResult",
    "ModifyVerifiedAccessEndpointResultDict",
    "ModifyVerifiedAccessGroupPolicyRequest",
    "ModifyVerifiedAccessGroupPolicyRequestDict",
    "ModifyVerifiedAccessGroupPolicyResult",
    "ModifyVerifiedAccessGroupPolicyResultDict",
    "ModifyVerifiedAccessGroupRequest",
    "ModifyVerifiedAccessGroupRequestDict",
    "ModifyVerifiedAccessGroupResult",
    "ModifyVerifiedAccessGroupResultDict",
    "ModifyVerifiedAccessInstanceLoggingConfigurationRequest",
    "ModifyVerifiedAccessInstanceLoggingConfigurationRequestDict",
    "ModifyVerifiedAccessInstanceLoggingConfigurationResult",
    "ModifyVerifiedAccessInstanceLoggingConfigurationResultDict",
    "ModifyVerifiedAccessInstanceRequest",
    "ModifyVerifiedAccessInstanceRequestDict",
    "ModifyVerifiedAccessInstanceResult",
    "ModifyVerifiedAccessInstanceResultDict",
    "ModifyVerifiedAccessNativeApplicationOidcOptions",
    "ModifyVerifiedAccessNativeApplicationOidcOptionsDict",
    "ModifyVerifiedAccessTrustProviderDeviceOptions",
    "ModifyVerifiedAccessTrustProviderDeviceOptionsDict",
    "ModifyVerifiedAccessTrustProviderOidcOptions",
    "ModifyVerifiedAccessTrustProviderOidcOptionsDict",
    "ModifyVerifiedAccessTrustProviderRequest",
    "ModifyVerifiedAccessTrustProviderRequestDict",
    "ModifyVerifiedAccessTrustProviderResult",
    "ModifyVerifiedAccessTrustProviderResultDict",
    "ModifyVolumeAttributeRequest",
    "ModifyVolumeAttributeRequestDict",
    "ModifyVolumeRequest",
    "ModifyVolumeRequestDict",
    "ModifyVolumeResult",
    "ModifyVolumeResultDict",
    "ModifyVpcAttributeRequest",
    "ModifyVpcAttributeRequestDict",
    "ModifyVpcBlockPublicAccessExclusionRequest",
    "ModifyVpcBlockPublicAccessExclusionRequestDict",
    "ModifyVpcBlockPublicAccessExclusionResult",
    "ModifyVpcBlockPublicAccessExclusionResultDict",
    "ModifyVpcBlockPublicAccessOptionsRequest",
    "ModifyVpcBlockPublicAccessOptionsRequestDict",
    "ModifyVpcBlockPublicAccessOptionsResult",
    "ModifyVpcBlockPublicAccessOptionsResultDict",
    "ModifyVpcEncryptionControlRequest",
    "ModifyVpcEncryptionControlRequestDict",
    "ModifyVpcEncryptionControlResult",
    "ModifyVpcEncryptionControlResultDict",
    "ModifyVpcEndpointConnectionNotificationRequest",
    "ModifyVpcEndpointConnectionNotificationRequestDict",
    "ModifyVpcEndpointConnectionNotificationResult",
    "ModifyVpcEndpointConnectionNotificationResultDict",
    "ModifyVpcEndpointPayerResponsibilityRequest",
    "ModifyVpcEndpointPayerResponsibilityRequestDict",
    "ModifyVpcEndpointPayerResponsibilityResult",
    "ModifyVpcEndpointPayerResponsibilityResultDict",
    "ModifyVpcEndpointRequest",
    "ModifyVpcEndpointRequestDict",
    "ModifyVpcEndpointResult",
    "ModifyVpcEndpointResultDict",
    "ModifyVpcEndpointServiceConfigurationRequest",
    "ModifyVpcEndpointServiceConfigurationRequestDict",
    "ModifyVpcEndpointServiceConfigurationResult",
    "ModifyVpcEndpointServiceConfigurationResultDict",
    "ModifyVpcEndpointServicePayerResponsibilityRequest",
    "ModifyVpcEndpointServicePayerResponsibilityRequestDict",
    "ModifyVpcEndpointServicePayerResponsibilityResult",
    "ModifyVpcEndpointServicePayerResponsibilityResultDict",
    "ModifyVpcEndpointServicePermissionsRequest",
    "ModifyVpcEndpointServicePermissionsRequestDict",
    "ModifyVpcEndpointServicePermissionsResult",
    "ModifyVpcEndpointServicePermissionsResultDict",
    "ModifyVpcPeeringConnectionOptionsRequest",
    "ModifyVpcPeeringConnectionOptionsRequestDict",
    "ModifyVpcPeeringConnectionOptionsResult",
    "ModifyVpcPeeringConnectionOptionsResultDict",
    "ModifyVpcTenancyRequest",
    "ModifyVpcTenancyRequestDict",
    "ModifyVpcTenancyResult",
    "ModifyVpcTenancyResultDict",
    "ModifyVpnConnectionOptionsRequest",
    "ModifyVpnConnectionOptionsRequestDict",
    "ModifyVpnConnectionOptionsResult",
    "ModifyVpnConnectionOptionsResultDict",
    "ModifyVpnConnectionRequest",
    "ModifyVpnConnectionRequestDict",
    "ModifyVpnConnectionResult",
    "ModifyVpnConnectionResultDict",
    "ModifyVpnTunnelCertificateRequest",
    "ModifyVpnTunnelCertificateRequestDict",
    "ModifyVpnTunnelCertificateResult",
    "ModifyVpnTunnelCertificateResultDict",
    "ModifyVpnTunnelOptionsRequest",
    "ModifyVpnTunnelOptionsRequestDict",
    "ModifyVpnTunnelOptionsResult",
    "ModifyVpnTunnelOptionsResultDict",
    "ModifyVpnTunnelOptionsSpecification",
    "ModifyVpnTunnelOptionsSpecificationDict",
    "MonitorInstancesRequest",
    "MonitorInstancesRequestDict",
    "MonitorInstancesResult",
    "MonitorInstancesResultDict",
    "Monitoring",
    "MonitoringDict",
    "MoveAddressToVpcRequest",
    "MoveAddressToVpcRequestDict",
    "MoveAddressToVpcResult",
    "MoveAddressToVpcResultDict",
    "MoveByoipCidrToIpamRequest",
    "MoveByoipCidrToIpamRequestDict",
    "MoveByoipCidrToIpamResult",
    "MoveByoipCidrToIpamResultDict",
    "MoveCapacityReservationInstancesRequest",
    "MoveCapacityReservationInstancesRequestDict",
    "MoveCapacityReservationInstancesResult",
    "MoveCapacityReservationInstancesResultDict",
    "MovingAddressStatus",
    "MovingAddressStatusDict",
    "NatGateway",
    "NatGatewayAddress",
    "NatGatewayAddressAmazonElasticComputeCloudOperationsApi",
    "NatGatewayAddressAmazonElasticComputeCloudOperationsApiDict",
    "NatGatewayAddressDict",
    "NatGatewayAttachedAppliance",
    "NatGatewayAttachedApplianceDict",
    "NatGatewayDict",
    "NativeApplicationOidcOptions",
    "NativeApplicationOidcOptionsDict",
    "NetworkAcl",
    "NetworkAclAssociation",
    "NetworkAclAssociationDict",
    "NetworkAclDict",
    "NetworkAclEntry",
    "NetworkAclEntryDict",
    "NetworkBandwidthGbps",
    "NetworkBandwidthGbpsDict",
    "NetworkBandwidthGbpsRequest",
    "NetworkBandwidthGbpsRequestDict",
    "NetworkCardInfo",
    "NetworkCardInfoDict",
    "NetworkInfo",
    "NetworkInfoDict",
    "NetworkInsightsAccessScope",
    "NetworkInsightsAccessScopeAnalysis",
    "NetworkInsightsAccessScopeAnalysisDict",
    "NetworkInsightsAccessScopeContent",
    "NetworkInsightsAccessScopeContentDict",
    "NetworkInsightsAccessScopeDict",
    "NetworkInsightsAnalysis",
    "NetworkInsightsAnalysisDict",
    "NetworkInsightsPath",
    "NetworkInsightsPathDict",
    "NetworkInterface",
    "NetworkInterfaceAssociation",
    "NetworkInterfaceAssociationDict",
    "NetworkInterfaceAttachment",
    "NetworkInterfaceAttachmentChanges",
    "NetworkInterfaceAttachmentChangesDict",
    "NetworkInterfaceAttachmentDict",
    "NetworkInterfaceCount",
    "NetworkInterfaceCountDict",
    "NetworkInterfaceCountRequest",
    "NetworkInterfaceCountRequestDict",
    "NetworkInterfaceDict",
    "NetworkInterfaceIpv6Address",
    "NetworkInterfaceIpv6AddressDict",
    "NetworkInterfacePermission",
    "NetworkInterfacePermissionDict",
    "NetworkInterfacePermissionState",
    "NetworkInterfacePermissionStateDict",
    "NetworkInterfacePrivateIpAddress",
    "NetworkInterfacePrivateIpAddressDict",
    "NeuronDeviceCoreInfo",
    "NeuronDeviceCoreInfoDict",
    "NeuronDeviceInfo",
    "NeuronDeviceInfoDict",
    "NeuronDeviceMemoryInfo",
    "NeuronDeviceMemoryInfoDict",
    "NeuronInfo",
    "NeuronInfoDict",
    "NewDhcpConfiguration",
    "NewDhcpConfigurationDict",
    "NitroTpmInfo",
    "NitroTpmInfoDict",
    "OidcOptions",
    "OidcOptionsDict",
    "OnDemandOptions",
    "OnDemandOptionsDict",
    "OnDemandOptionsRequest",
    "OnDemandOptionsRequestDict",
    "OperatorRequest",
    "OperatorRequestDict",
    "OperatorResponse",
    "OperatorResponseDict",
    "OutpostLag",
    "OutpostLagDict",
    "PacketHeaderStatement",
    "PacketHeaderStatementDict",
    "PacketHeaderStatementRequest",
    "PacketHeaderStatementRequestDict",
    "PathComponent",
    "PathComponentDict",
    "PathFilter",
    "PathFilterDict",
    "PathRequestFilter",
    "PathRequestFilterDict",
    "PathStatement",
    "PathStatementDict",
    "PathStatementRequest",
    "PathStatementRequestDict",
    "PayerResponsibilityEntry",
    "PayerResponsibilityEntryDict",
    "PciId",
    "PciIdDict",
    "PeeringAttachmentStatus",
    "PeeringAttachmentStatusDict",
    "PeeringConnectionOptions",
    "PeeringConnectionOptionsDict",
    "PeeringConnectionOptionsRequest",
    "PeeringConnectionOptionsRequestDict",
    "PeeringTgwInfo",
    "PeeringTgwInfoDict",
    "PerformanceFactorReference",
    "PerformanceFactorReferenceDict",
    "PerformanceFactorReferenceRequest",
    "PerformanceFactorReferenceRequestDict",
    "PerformanceStatusSummary",
    "PerformanceStatusSummaryAmazonElasticComputeCloudOperationsApi",
    "PerformanceStatusSummaryAmazonElasticComputeCloudOperationsApiDict",
    "PerformanceStatusSummaryDict",
    "Phase1DhGroupNumbersListValue",
    "Phase1DhGroupNumbersListValueDict",
    "Phase1DhGroupNumbersRequestListValue",
    "Phase1DhGroupNumbersRequestListValueDict",
    "Phase1EncryptionAlgorithmsListValue",
    "Phase1EncryptionAlgorithmsListValueDict",
    "Phase1EncryptionAlgorithmsRequestListValue",
    "Phase1EncryptionAlgorithmsRequestListValueDict",
    "Phase1IntegrityAlgorithmsListValue",
    "Phase1IntegrityAlgorithmsListValueDict",
    "Phase1IntegrityAlgorithmsRequestListValue",
    "Phase1IntegrityAlgorithmsRequestListValueDict",
    "Phase2DhGroupNumbersListValue",
    "Phase2DhGroupNumbersListValueDict",
    "Phase2DhGroupNumbersRequestListValue",
    "Phase2DhGroupNumbersRequestListValueDict",
    "Phase2EncryptionAlgorithmsListValue",
    "Phase2EncryptionAlgorithmsListValueDict",
    "Phase2EncryptionAlgorithmsRequestListValue",
    "Phase2EncryptionAlgorithmsRequestListValueDict",
    "Phase2IntegrityAlgorithmsListValue",
    "Phase2IntegrityAlgorithmsListValueDict",
    "Phase2IntegrityAlgorithmsRequestListValue",
    "Phase2IntegrityAlgorithmsRequestListValueDict",
    "Placement",
    "PlacementDict",
    "PlacementGroup",
    "PlacementGroupDict",
    "PlacementGroupInfo",
    "PlacementGroupInfoDict",
    "PlacementResponse",
    "PlacementResponseDict",
    "PoolCidrBlock",
    "PoolCidrBlockDict",
    "PortRange",
    "PortRangeDict",
    "PrefixList",
    "PrefixListAssociation",
    "PrefixListAssociationDict",
    "PrefixListDict",
    "PrefixListEntry",
    "PrefixListEntryDict",
    "PrefixListId",
    "PrefixListIdDict",
    "PriceSchedule",
    "PriceScheduleDict",
    "PriceScheduleSpecification",
    "PriceScheduleSpecificationDict",
    "PricingDetail",
    "PricingDetailDict",
    "PrincipalIdFormat",
    "PrincipalIdFormatDict",
    "PrivateDnsDetails",
    "PrivateDnsDetailsDict",
    "PrivateDnsNameConfiguration",
    "PrivateDnsNameConfigurationDict",
    "PrivateDnsNameOptionsOnLaunch",
    "PrivateDnsNameOptionsOnLaunchDict",
    "PrivateDnsNameOptionsRequest",
    "PrivateDnsNameOptionsRequestDict",
    "PrivateDnsNameOptionsResponse",
    "PrivateDnsNameOptionsResponseDict",
    "PrivateIpAddressSpecification",
    "PrivateIpAddressSpecificationDict",
    "ProcessorInfo",
    "ProcessorInfoDict",
    "ProductCode",
    "ProductCodeDict",
    "PropagatingVgw",
    "PropagatingVgwDict",
    "ProvisionByoipCidrRequest",
    "ProvisionByoipCidrRequestDict",
    "ProvisionByoipCidrResult",
    "ProvisionByoipCidrResultDict",
    "ProvisionIpamByoasnRequest",
    "ProvisionIpamByoasnRequestDict",
    "ProvisionIpamByoasnResult",
    "ProvisionIpamByoasnResultDict",
    "ProvisionIpamPoolCidrRequest",
    "ProvisionIpamPoolCidrRequestDict",
    "ProvisionIpamPoolCidrResult",
    "ProvisionIpamPoolCidrResultDict",
    "ProvisionPublicIpv4PoolCidrRequest",
    "ProvisionPublicIpv4PoolCidrRequestDict",
    "ProvisionPublicIpv4PoolCidrResult",
    "ProvisionPublicIpv4PoolCidrResultDict",
    "ProvisionedBandwidth",
    "ProvisionedBandwidthDict",
    "PtrUpdateStatus",
    "PtrUpdateStatusDict",
    "PublicIpDnsNameOptions",
    "PublicIpDnsNameOptionsDict",
    "PublicIpv4Pool",
    "PublicIpv4PoolDict",
    "PublicIpv4PoolRange",
    "PublicIpv4PoolRangeDict",
    "Purchase",
    "PurchaseCapacityBlockExtensionRequest",
    "PurchaseCapacityBlockExtensionRequestDict",
    "PurchaseCapacityBlockExtensionResult",
    "PurchaseCapacityBlockExtensionResultDict",
    "PurchaseCapacityBlockRequest",
    "PurchaseCapacityBlockRequestDict",
    "PurchaseCapacityBlockResult",
    "PurchaseCapacityBlockResultDict",
    "PurchaseDict",
    "PurchaseHostReservationRequest",
    "PurchaseHostReservationRequestDict",
    "PurchaseHostReservationResult",
    "PurchaseHostReservationResultDict",
    "PurchaseRequest",
    "PurchaseRequestDict",
    "PurchaseReservedInstancesOfferingRequest",
    "PurchaseReservedInstancesOfferingRequestDict",
    "PurchaseReservedInstancesOfferingResult",
    "PurchaseReservedInstancesOfferingResultDict",
    "PurchaseScheduledInstancesRequest",
    "PurchaseScheduledInstancesRequestDict",
    "PurchaseScheduledInstancesResult",
    "PurchaseScheduledInstancesResultDict",
    "RebootInstancesRequest",
    "RebootInstancesRequestDict",
    "RecurringCharge",
    "RecurringChargeDict",
    "ReferencedSecurityGroup",
    "ReferencedSecurityGroupDict",
    "Region",
    "RegionDict",
    "RegionGeography",
    "RegionGeographyDict",
    "RegionalSummary",
    "RegionalSummaryDict",
    "RegisterImageRequest",
    "RegisterImageRequestDict",
    "RegisterImageResult",
    "RegisterImageResultDict",
    "RegisterInstanceEventNotificationAttributesRequest",
    "RegisterInstanceEventNotificationAttributesRequestDict",
    "RegisterInstanceEventNotificationAttributesResult",
    "RegisterInstanceEventNotificationAttributesResultDict",
    "RegisterInstanceTagAttributeRequest",
    "RegisterInstanceTagAttributeRequestDict",
    "RegisterTransitGatewayMulticastGroupMembersRequest",
    "RegisterTransitGatewayMulticastGroupMembersRequestDict",
    "RegisterTransitGatewayMulticastGroupMembersResult",
    "RegisterTransitGatewayMulticastGroupMembersResultDict",
    "RegisterTransitGatewayMulticastGroupSourcesRequest",
    "RegisterTransitGatewayMulticastGroupSourcesRequestDict",
    "RegisterTransitGatewayMulticastGroupSourcesResult",
    "RegisterTransitGatewayMulticastGroupSourcesResultDict",
    "RegisteredInstance",
    "RegisteredInstanceDict",
    "RejectCapacityReservationBillingOwnershipRequest",
    "RejectCapacityReservationBillingOwnershipRequestDict",
    "RejectCapacityReservationBillingOwnershipResult",
    "RejectCapacityReservationBillingOwnershipResultDict",
    "RejectTransitGatewayClientVpnAttachmentRequest",
    "RejectTransitGatewayClientVpnAttachmentRequestDict",
    "RejectTransitGatewayClientVpnAttachmentResult",
    "RejectTransitGatewayClientVpnAttachmentResultDict",
    "RejectTransitGatewayMulticastDomainAssociationsRequest",
    "RejectTransitGatewayMulticastDomainAssociationsRequestDict",
    "RejectTransitGatewayMulticastDomainAssociationsResult",
    "RejectTransitGatewayMulticastDomainAssociationsResultDict",
    "RejectTransitGatewayPeeringAttachmentRequest",
    "RejectTransitGatewayPeeringAttachmentRequestDict",
    "RejectTransitGatewayPeeringAttachmentResult",
    "RejectTransitGatewayPeeringAttachmentResultDict",
    "RejectTransitGatewayVpcAttachmentRequest",
    "RejectTransitGatewayVpcAttachmentRequestDict",
    "RejectTransitGatewayVpcAttachmentResult",
    "RejectTransitGatewayVpcAttachmentResultDict",
    "RejectVpcEndpointConnectionsRequest",
    "RejectVpcEndpointConnectionsRequestDict",
    "RejectVpcEndpointConnectionsResult",
    "RejectVpcEndpointConnectionsResultDict",
    "RejectVpcPeeringConnectionRequest",
    "RejectVpcPeeringConnectionRequestDict",
    "RejectVpcPeeringConnectionResult",
    "RejectVpcPeeringConnectionResultDict",
    "ReleaseAddressRequest",
    "ReleaseAddressRequestDict",
    "ReleaseHostsRequest",
    "ReleaseHostsRequestDict",
    "ReleaseHostsResult",
    "ReleaseHostsResultDict",
    "ReleaseIpamPoolAllocationRequest",
    "ReleaseIpamPoolAllocationRequestDict",
    "ReleaseIpamPoolAllocationResult",
    "ReleaseIpamPoolAllocationResultDict",
    "RemoveIpamOperatingRegion",
    "RemoveIpamOperatingRegionDict",
    "RemoveIpamOrganizationalUnitExclusion",
    "RemoveIpamOrganizationalUnitExclusionDict",
    "RemovePrefixListEntry",
    "RemovePrefixListEntryDict",
    "ReplaceIamInstanceProfileAssociationRequest",
    "ReplaceIamInstanceProfileAssociationRequestDict",
    "ReplaceIamInstanceProfileAssociationResult",
    "ReplaceIamInstanceProfileAssociationResultDict",
    "ReplaceImageCriteriaInAllowedImagesSettingsRequest",
    "ReplaceImageCriteriaInAllowedImagesSettingsRequestDict",
    "ReplaceImageCriteriaInAllowedImagesSettingsResult",
    "ReplaceImageCriteriaInAllowedImagesSettingsResultDict",
    "ReplaceImageInstanceTypeSpecificationRequest",
    "ReplaceImageInstanceTypeSpecificationRequestDict",
    "ReplaceImageInstanceTypeSpecificationResult",
    "ReplaceImageInstanceTypeSpecificationResultDict",
    "ReplaceNetworkAclAssociationRequest",
    "ReplaceNetworkAclAssociationRequestDict",
    "ReplaceNetworkAclAssociationResult",
    "ReplaceNetworkAclAssociationResultDict",
    "ReplaceNetworkAclEntryRequest",
    "ReplaceNetworkAclEntryRequestDict",
    "ReplaceRootVolumeTask",
    "ReplaceRootVolumeTaskDict",
    "ReplaceRouteRequest",
    "ReplaceRouteRequestDict",
    "ReplaceRouteTableAssociationRequest",
    "ReplaceRouteTableAssociationRequestDict",
    "ReplaceRouteTableAssociationResult",
    "ReplaceRouteTableAssociationResultDict",
    "ReplaceTransitGatewayRouteRequest",
    "ReplaceTransitGatewayRouteRequestDict",
    "ReplaceTransitGatewayRouteResult",
    "ReplaceTransitGatewayRouteResultDict",
    "ReplaceVpnTunnelRequest",
    "ReplaceVpnTunnelRequestDict",
    "ReplaceVpnTunnelResult",
    "ReplaceVpnTunnelResultDict",
    "ReportInstanceStatusRequest",
    "ReportInstanceStatusRequestDict",
    "RequestFilterPortRange",
    "RequestFilterPortRangeDict",
    "RequestIpamResourceTag",
    "RequestIpamResourceTagDict",
    "RequestLaunchTemplateData",
    "RequestLaunchTemplateDataDict",
    "RequestSpotFleetRequest",
    "RequestSpotFleetRequestDict",
    "RequestSpotFleetResponse",
    "RequestSpotFleetResponseDict",
    "RequestSpotInstancesRequest",
    "RequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi",
    "RequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict",
    "RequestSpotInstancesRequestDict",
    "RequestSpotInstancesResult",
    "RequestSpotInstancesResultDict",
    "RequestSpotLaunchSpecification",
    "RequestSpotLaunchSpecificationDict",
    "Reservation",
    "ReservationDict",
    "ReservationFleetInstanceSpecification",
    "ReservationFleetInstanceSpecificationDict",
    "ReservationValue",
    "ReservationValueDict",
    "ReservedCapacityFallbackOptions",
    "ReservedCapacityFallbackOptionsDict",
    "ReservedCapacityFallbackOptionsRequest",
    "ReservedCapacityFallbackOptionsRequestDict",
    "ReservedCapacityOptions",
    "ReservedCapacityOptionsDict",
    "ReservedCapacityOptionsRequest",
    "ReservedCapacityOptionsRequestDict",
    "ReservedInstanceLimitPrice",
    "ReservedInstanceLimitPriceDict",
    "ReservedInstanceReservationValue",
    "ReservedInstanceReservationValueDict",
    "ReservedInstances",
    "ReservedInstancesConfiguration",
    "ReservedInstancesConfigurationDict",
    "ReservedInstancesDict",
    "ReservedInstancesId",
    "ReservedInstancesIdDict",
    "ReservedInstancesListing",
    "ReservedInstancesListingDict",
    "ReservedInstancesModification",
    "ReservedInstancesModificationDict",
    "ReservedInstancesModificationResult",
    "ReservedInstancesModificationResultDict",
    "ReservedInstancesOffering",
    "ReservedInstancesOfferingDict",
    "ResetAddressAttributeRequest",
    "ResetAddressAttributeRequestDict",
    "ResetAddressAttributeResult",
    "ResetAddressAttributeResultDict",
    "ResetEbsDefaultKmsKeyIdRequest",
    "ResetEbsDefaultKmsKeyIdRequestDict",
    "ResetEbsDefaultKmsKeyIdResult",
    "ResetEbsDefaultKmsKeyIdResultDict",
    "ResetFpgaImageAttributeRequest",
    "ResetFpgaImageAttributeRequestDict",
    "ResetFpgaImageAttributeResult",
    "ResetFpgaImageAttributeResultDict",
    "ResetImageAttributeRequest",
    "ResetImageAttributeRequestDict",
    "ResetInstanceAttributeRequest",
    "ResetInstanceAttributeRequestDict",
    "ResetNetworkInterfaceAttributeRequest",
    "ResetNetworkInterfaceAttributeRequestDict",
    "ResetSnapshotAttributeRequest",
    "ResetSnapshotAttributeRequestDict",
    "ResourceStatement",
    "ResourceStatementDict",
    "ResourceStatementRequest",
    "ResourceStatementRequestDict",
    "ResourceTypeOption",
    "ResourceTypeOptionDict",
    "ResourceTypeRequest",
    "ResourceTypeRequestDict",
    "ResponseError",
    "ResponseErrorDict",
    "ResponseLaunchTemplateData",
    "ResponseLaunchTemplateDataAmazonElasticComputeCloudOperationsApi",
    "ResponseLaunchTemplateDataAmazonElasticComputeCloudOperationsApiDict",
    "ResponseLaunchTemplateDataDict",
    "RestoreAddressToClassicRequest",
    "RestoreAddressToClassicRequestDict",
    "RestoreAddressToClassicResult",
    "RestoreAddressToClassicResultDict",
    "RestoreImageFromRecycleBinRequest",
    "RestoreImageFromRecycleBinRequestDict",
    "RestoreImageFromRecycleBinResult",
    "RestoreImageFromRecycleBinResultDict",
    "RestoreManagedPrefixListVersionRequest",
    "RestoreManagedPrefixListVersionRequestDict",
    "RestoreManagedPrefixListVersionResult",
    "RestoreManagedPrefixListVersionResultDict",
    "RestoreSnapshotFromRecycleBinRequest",
    "RestoreSnapshotFromRecycleBinRequestDict",
    "RestoreSnapshotFromRecycleBinResult",
    "RestoreSnapshotFromRecycleBinResultDict",
    "RestoreSnapshotTierRequest",
    "RestoreSnapshotTierRequestDict",
    "RestoreSnapshotTierResult",
    "RestoreSnapshotTierResultDict",
    "RestoreVolumeFromRecycleBinRequest",
    "RestoreVolumeFromRecycleBinRequestDict",
    "RestoreVolumeFromRecycleBinResult",
    "RestoreVolumeFromRecycleBinResultDict",
    "RevokeClientVpnIngressRequest",
    "RevokeClientVpnIngressRequestDict",
    "RevokeClientVpnIngressResult",
    "RevokeClientVpnIngressResultDict",
    "RevokeSecurityGroupEgressRequest",
    "RevokeSecurityGroupEgressRequestDict",
    "RevokeSecurityGroupEgressResult",
    "RevokeSecurityGroupEgressResultDict",
    "RevokeSecurityGroupIngressRequest",
    "RevokeSecurityGroupIngressRequestDict",
    "RevokeSecurityGroupIngressResult",
    "RevokeSecurityGroupIngressResultDict",
    "RevokedSecurityGroupRule",
    "RevokedSecurityGroupRuleDict",
    "Route",
    "RouteDict",
    "RouteServer",
    "RouteServerAssociation",
    "RouteServerAssociationDict",
    "RouteServerBfdStatus",
    "RouteServerBfdStatusDict",
    "RouteServerBgpOptions",
    "RouteServerBgpOptionsDict",
    "RouteServerBgpOptionsRequest",
    "RouteServerBgpOptionsRequestDict",
    "RouteServerBgpStatus",
    "RouteServerBgpStatusDict",
    "RouteServerDict",
    "RouteServerEndpoint",
    "RouteServerEndpointDict",
    "RouteServerPeer",
    "RouteServerPeerDict",
    "RouteServerPropagation",
    "RouteServerPropagationDict",
    "RouteServerRoute",
    "RouteServerRouteDict",
    "RouteServerRouteInstallationDetail",
    "RouteServerRouteInstallationDetailDict",
    "RouteTable",
    "RouteTableAssociation",
    "RouteTableAssociationDict",
    "RouteTableAssociationState",
    "RouteTableAssociationStateDict",
    "RouteTableDict",
    "RuleGroupRuleOptionsPair",
    "RuleGroupRuleOptionsPairDict",
    "RuleGroupTypePair",
    "RuleGroupTypePairDict",
    "RuleOption",
    "RuleOptionDict",
    "RunInstancesMonitoringEnabled",
    "RunInstancesMonitoringEnabledDict",
    "RunInstancesRequest",
    "RunInstancesRequestDict",
    "RunScheduledInstancesRequest",
    "RunScheduledInstancesRequestDict",
    "RunScheduledInstancesResult",
    "RunScheduledInstancesResultDict",
    "S3ObjectTag",
    "S3ObjectTagDict",
    "S3Storage",
    "S3StorageDict",
    "ScanResultCondition",
    "ScanResultConditionDict",
    "ScanResultConditionRequest",
    "ScanResultConditionRequestDict",
    "ScanResults",
    "ScanResultsDict",
    "ScheduledInstance",
    "ScheduledInstanceAvailability",
    "ScheduledInstanceAvailabilityDict",
    "ScheduledInstanceDict",
    "ScheduledInstanceRecurrence",
    "ScheduledInstanceRecurrenceDict",
    "ScheduledInstanceRecurrenceRequest",
    "ScheduledInstanceRecurrenceRequestDict",
    "ScheduledInstancesBlockDeviceMapping",
    "ScheduledInstancesBlockDeviceMappingDict",
    "ScheduledInstancesEbs",
    "ScheduledInstancesEbsDict",
    "ScheduledInstancesIamInstanceProfile",
    "ScheduledInstancesIamInstanceProfileDict",
    "ScheduledInstancesIpv6Address",
    "ScheduledInstancesIpv6AddressDict",
    "ScheduledInstancesLaunchSpecification",
    "ScheduledInstancesLaunchSpecificationDict",
    "ScheduledInstancesMonitoring",
    "ScheduledInstancesMonitoringDict",
    "ScheduledInstancesNetworkInterface",
    "ScheduledInstancesNetworkInterfaceDict",
    "ScheduledInstancesPlacement",
    "ScheduledInstancesPlacementDict",
    "ScheduledInstancesPrivateIpAddressConfig",
    "ScheduledInstancesPrivateIpAddressConfigDict",
    "SearchLocalGatewayRoutesRequest",
    "SearchLocalGatewayRoutesRequestDict",
    "SearchLocalGatewayRoutesResult",
    "SearchLocalGatewayRoutesResultDict",
    "SearchTransitGatewayMulticastGroupsRequest",
    "SearchTransitGatewayMulticastGroupsRequestDict",
    "SearchTransitGatewayMulticastGroupsResult",
    "SearchTransitGatewayMulticastGroupsResultDict",
    "SearchTransitGatewayRoutesRequest",
    "SearchTransitGatewayRoutesRequestDict",
    "SearchTransitGatewayRoutesResult",
    "SearchTransitGatewayRoutesResultDict",
    "SecondaryInterface",
    "SecondaryInterfaceAttachment",
    "SecondaryInterfaceAttachmentDict",
    "SecondaryInterfaceDict",
    "SecondaryInterfaceIpv4Address",
    "SecondaryInterfaceIpv4AddressDict",
    "SecondaryInterfacePrivateIpAddressSpecification",
    "SecondaryInterfacePrivateIpAddressSpecificationDict",
    "SecondaryInterfacePrivateIpAddressSpecificationRequest",
    "SecondaryInterfacePrivateIpAddressSpecificationRequestDict",
    "SecondaryNetwork",
    "SecondaryNetworkDict",
    "SecondaryNetworkIpv4CidrBlockAssociation",
    "SecondaryNetworkIpv4CidrBlockAssociationDict",
    "SecondarySubnet",
    "SecondarySubnetDict",
    "SecondarySubnetIpv4CidrBlockAssociation",
    "SecondarySubnetIpv4CidrBlockAssociationDict",
    "SecureBlobAttributeValue",
    "SecureBlobAttributeValueDict",
    "SecurityGroup",
    "SecurityGroupDict",
    "SecurityGroupForVpc",
    "SecurityGroupForVpcDict",
    "SecurityGroupIdentifier",
    "SecurityGroupIdentifierDict",
    "SecurityGroupReference",
    "SecurityGroupReferenceDict",
    "SecurityGroupRule",
    "SecurityGroupRuleDescription",
    "SecurityGroupRuleDescriptionDict",
    "SecurityGroupRuleDict",
    "SecurityGroupRuleRequest",
    "SecurityGroupRuleRequestDict",
    "SecurityGroupRuleUpdate",
    "SecurityGroupRuleUpdateDict",
    "SecurityGroupVpcAssociation",
    "SecurityGroupVpcAssociationDict",
    "SendDiagnosticInterruptRequest",
    "SendDiagnosticInterruptRequestDict",
    "SendSerialConsoleSshPublicKeyRequest",
    "SendSerialConsoleSshPublicKeyRequestDict",
    "SendSerialConsoleSshPublicKeyResponse",
    "SendSerialConsoleSshPublicKeyResponseDict",
    "SendSshPublicKeyRequest",
    "SendSshPublicKeyRequestDict",
    "SendSshPublicKeyResponse",
    "SendSshPublicKeyResponseDict",
    "SerialConsoleSessionUnavailableException",
    "SerialConsoleSessionUnavailableExceptionDict",
    "SerialConsoleSessionUnavailableExceptionError",
    "SerialConsoleSessionUnavailableExceptionErrorDict",
    "ServiceConfiguration",
    "ServiceConfigurationDict",
    "ServiceDetail",
    "ServiceDetailDict",
    "ServiceException",
    "ServiceExceptionDict",
    "ServiceExceptionError",
    "ServiceExceptionErrorDict",
    "ServiceLinkVirtualInterface",
    "ServiceLinkVirtualInterfaceDict",
    "ServiceTypeDetail",
    "ServiceTypeDetailDict",
    "SlotDateTimeRangeRequest",
    "SlotDateTimeRangeRequestDict",
    "SlotStartTimeRangeRequest",
    "SlotStartTimeRangeRequestDict",
    "Snapshot",
    "SnapshotDetail",
    "SnapshotDetailDict",
    "SnapshotDict",
    "SnapshotDiskContainer",
    "SnapshotDiskContainerDict",
    "SnapshotInfo",
    "SnapshotInfoDict",
    "SnapshotRecycleBinInfo",
    "SnapshotRecycleBinInfoDict",
    "SnapshotTaskDetail",
    "SnapshotTaskDetailDict",
    "SnapshotTierStatus",
    "SnapshotTierStatusDict",
    "SpotCapacityRebalance",
    "SpotCapacityRebalanceDict",
    "SpotDatafeedSubscription",
    "SpotDatafeedSubscriptionDict",
    "SpotFleetLaunchSpecification",
    "SpotFleetLaunchSpecificationDict",
    "SpotFleetMonitoring",
    "SpotFleetMonitoringDict",
    "SpotFleetRequestConfig",
    "SpotFleetRequestConfigData",
    "SpotFleetRequestConfigDataAmazonElasticComputeCloudSpotFleetRequestApi",
    "SpotFleetRequestConfigDataAmazonElasticComputeCloudSpotFleetRequestApiDict",
    "SpotFleetRequestConfigDataDict",
    "SpotFleetRequestConfigDict",
    "SpotFleetTagSpecification",
    "SpotFleetTagSpecificationDict",
    "SpotInstanceRequest",
    "SpotInstanceRequestDict",
    "SpotInstanceStateFault",
    "SpotInstanceStateFaultDict",
    "SpotInstanceStatus",
    "SpotInstanceStatusDict",
    "SpotMaintenanceStrategies",
    "SpotMaintenanceStrategiesDict",
    "SpotMarketOptions",
    "SpotMarketOptionsDict",
    "SpotOptions",
    "SpotOptionsDict",
    "SpotOptionsRequest",
    "SpotOptionsRequestDict",
    "SpotPlacement",
    "SpotPlacementDict",
    "SpotPlacementScore",
    "SpotPlacementScoreDict",
    "SpotPrice",
    "SpotPriceDict",
    "StaleIpPermission",
    "StaleIpPermissionDict",
    "StaleSecurityGroup",
    "StaleSecurityGroupDict",
    "StartDeclarativePoliciesReportRequest",
    "StartDeclarativePoliciesReportRequestDict",
    "StartDeclarativePoliciesReportResult",
    "StartDeclarativePoliciesReportResultDict",
    "StartInstancesRequest",
    "StartInstancesRequestDict",
    "StartInstancesResult",
    "StartInstancesResultDict",
    "StartNetworkInsightsAccessScopeAnalysisRequest",
    "StartNetworkInsightsAccessScopeAnalysisRequestDict",
    "StartNetworkInsightsAccessScopeAnalysisResult",
    "StartNetworkInsightsAccessScopeAnalysisResultDict",
    "StartNetworkInsightsAnalysisRequest",
    "StartNetworkInsightsAnalysisRequestDict",
    "StartNetworkInsightsAnalysisResult",
    "StartNetworkInsightsAnalysisResultDict",
    "StartVpcEndpointServicePrivateDnsVerificationRequest",
    "StartVpcEndpointServicePrivateDnsVerificationRequestDict",
    "StartVpcEndpointServicePrivateDnsVerificationResult",
    "StartVpcEndpointServicePrivateDnsVerificationResultDict",
    "StateReason",
    "StateReasonDict",
    "StopInstancesRequest",
    "StopInstancesRequestDict",
    "StopInstancesResult",
    "StopInstancesResultDict",
    "Storage",
    "StorageDict",
    "StorageLocation",
    "StorageLocationDict",
    "StoreImageTaskResult",
    "StoreImageTaskResultDict",
    "Subnet",
    "SubnetAssociation",
    "SubnetAssociationDict",
    "SubnetCidrBlockState",
    "SubnetCidrBlockStateDict",
    "SubnetCidrReservation",
    "SubnetCidrReservationDict",
    "SubnetConfiguration",
    "SubnetConfigurationDict",
    "SubnetDict",
    "SubnetIpPrefixes",
    "SubnetIpPrefixesDict",
    "SubnetIpv6CidrBlockAssociation",
    "SubnetIpv6CidrBlockAssociationDict",
    "Subscription",
    "SubscriptionDict",
    "SuccessfulAssociationResponseObject",
    "SuccessfulAssociationResponseObjectDict",
    "SuccessfulInstanceCreditSpecificationItem",
    "SuccessfulInstanceCreditSpecificationItemDict",
    "SuccessfulQueuedPurchaseDeletion",
    "SuccessfulQueuedPurchaseDeletionDict",
    "SuccessfulSuppressionResponseObject",
    "SuccessfulSuppressionResponseObjectDict",
    "SupportedRegionDetail",
    "SupportedRegionDetailDict",
    "TagDescription",
    "TagDescriptionDict",
    "TagFieldSpecificationRequest",
    "TagFieldSpecificationRequestDict",
    "TagFieldSpecificationResponse",
    "TagFieldSpecificationResponseDict",
    "TagModel",
    "TagModelDict",
    "TagSpecification",
    "TagSpecificationAmazonElasticComputeCloudFlowLogApi",
    "TagSpecificationAmazonElasticComputeCloudFlowLogApiDict",
    "TagSpecificationDict",
    "TargetCapacitySpecification",
    "TargetCapacitySpecificationDict",
    "TargetCapacitySpecificationRequest",
    "TargetCapacitySpecificationRequestDict",
    "TargetConfiguration",
    "TargetConfigurationDict",
    "TargetConfigurationRequest",
    "TargetConfigurationRequestDict",
    "TargetGroup",
    "TargetGroupDict",
    "TargetGroupsConfig",
    "TargetGroupsConfigDict",
    "TargetNetwork",
    "TargetNetworkDict",
    "TargetReservationValue",
    "TargetReservationValueDict",
    "TerminateClientVpnConnectionsRequest",
    "TerminateClientVpnConnectionsRequestDict",
    "TerminateClientVpnConnectionsResult",
    "TerminateClientVpnConnectionsResultDict",
    "TerminateConnectionStatus",
    "TerminateConnectionStatusDict",
    "TerminateInstancesRequest",
    "TerminateInstancesRequestDict",
    "TerminateInstancesResult",
    "TerminateInstancesResultDict",
    "ThrottlingException",
    "ThrottlingExceptionDict",
    "ThrottlingExceptionError",
    "ThrottlingExceptionErrorDict",
    "ThroughResourcesStatement",
    "ThroughResourcesStatementDict",
    "ThroughResourcesStatementRequest",
    "ThroughResourcesStatementRequestDict",
    "TotalLocalStorageGb",
    "TotalLocalStorageGbDict",
    "TotalLocalStorageGbRequest",
    "TotalLocalStorageGbRequestDict",
    "TrafficMirrorFilter",
    "TrafficMirrorFilterDict",
    "TrafficMirrorFilterRule",
    "TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApi",
    "TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApiDict",
    "TrafficMirrorFilterRuleDict",
    "TrafficMirrorPortRange",
    "TrafficMirrorPortRangeDict",
    "TrafficMirrorPortRangeRequest",
    "TrafficMirrorPortRangeRequestDict",
    "TrafficMirrorSession",
    "TrafficMirrorSessionDict",
    "TrafficMirrorTarget",
    "TrafficMirrorTargetDict",
    "TransitGateway",
    "TransitGatewayAssociation",
    "TransitGatewayAssociationDict",
    "TransitGatewayAttachment",
    "TransitGatewayAttachmentAssociation",
    "TransitGatewayAttachmentAssociationDict",
    "TransitGatewayAttachmentBgpConfiguration",
    "TransitGatewayAttachmentBgpConfigurationDict",
    "TransitGatewayAttachmentDict",
    "TransitGatewayAttachmentPropagation",
    "TransitGatewayAttachmentPropagationDict",
    "TransitGatewayClientVpnAttachment",
    "TransitGatewayClientVpnAttachmentDict",
    "TransitGatewayConfigurationDescribeEndpointStructure",
    "TransitGatewayConfigurationDescribeEndpointStructureDict",
    "TransitGatewayConfigurationInputStructure",
    "TransitGatewayConfigurationInputStructureDict",
    "TransitGatewayConnect",
    "TransitGatewayConnectDict",
    "TransitGatewayConnectOptions",
    "TransitGatewayConnectOptionsDict",
    "TransitGatewayConnectPeer",
    "TransitGatewayConnectPeerConfiguration",
    "TransitGatewayConnectPeerConfigurationDict",
    "TransitGatewayConnectPeerDict",
    "TransitGatewayConnectRequestBgpOptions",
    "TransitGatewayConnectRequestBgpOptionsDict",
    "TransitGatewayDict",
    "TransitGatewayMeteringPolicy",
    "TransitGatewayMeteringPolicyDict",
    "TransitGatewayMeteringPolicyEntry",
    "TransitGatewayMeteringPolicyEntryDict",
    "TransitGatewayMeteringPolicyRule",
    "TransitGatewayMeteringPolicyRuleDict",
    "TransitGatewayMulticastDeregisteredGroupMembers",
    "TransitGatewayMulticastDeregisteredGroupMembersDict",
    "TransitGatewayMulticastDeregisteredGroupSources",
    "TransitGatewayMulticastDeregisteredGroupSourcesDict",
    "TransitGatewayMulticastDomain",
    "TransitGatewayMulticastDomainAssociation",
    "TransitGatewayMulticastDomainAssociationDict",
    "TransitGatewayMulticastDomainAssociations",
    "TransitGatewayMulticastDomainAssociationsDict",
    "TransitGatewayMulticastDomainDict",
    "TransitGatewayMulticastDomainOptions",
    "TransitGatewayMulticastDomainOptionsDict",
    "TransitGatewayMulticastGroup",
    "TransitGatewayMulticastGroupDict",
    "TransitGatewayMulticastRegisteredGroupMembers",
    "TransitGatewayMulticastRegisteredGroupMembersDict",
    "TransitGatewayMulticastRegisteredGroupSources",
    "TransitGatewayMulticastRegisteredGroupSourcesDict",
    "TransitGatewayNatRule",
    "TransitGatewayNatRuleDict",
    "TransitGatewayNatRuleRequest",
    "TransitGatewayNatRuleRequestDict",
    "TransitGatewayOptions",
    "TransitGatewayOptionsDict",
    "TransitGatewayPeeringAttachment",
    "TransitGatewayPeeringAttachmentDict",
    "TransitGatewayPeeringAttachmentOptions",
    "TransitGatewayPeeringAttachmentOptionsDict",
    "TransitGatewayPolicyRule",
    "TransitGatewayPolicyRuleDict",
    "TransitGatewayPolicyRuleMetaData",
    "TransitGatewayPolicyRuleMetaDataDict",
    "TransitGatewayPolicyTable",
    "TransitGatewayPolicyTableAssociation",
    "TransitGatewayPolicyTableAssociationDict",
    "TransitGatewayPolicyTableDict",
    "TransitGatewayPolicyTableEntry",
    "TransitGatewayPolicyTableEntryDict",
    "TransitGatewayPrefixListAttachment",
    "TransitGatewayPrefixListAttachmentDict",
    "TransitGatewayPrefixListReference",
    "TransitGatewayPrefixListReferenceDict",
    "TransitGatewayPropagation",
    "TransitGatewayPropagationDict",
    "TransitGatewayRequestOptions",
    "TransitGatewayRequestOptionsDict",
    "TransitGatewayRequestPolicyRule",
    "TransitGatewayRequestPolicyRuleDict",
    "TransitGatewayRequestPolicyRuleMetaData",
    "TransitGatewayRequestPolicyRuleMetaDataDict",
    "TransitGatewayRoute",
    "TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApi",
    "TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApiDict",
    "TransitGatewayRouteAttachment",
    "TransitGatewayRouteAttachmentDict",
    "TransitGatewayRouteDict",
    "TransitGatewayRouteTable",
    "TransitGatewayRouteTableAnnouncement",
    "TransitGatewayRouteTableAnnouncementDict",
    "TransitGatewayRouteTableAssociation",
    "TransitGatewayRouteTableAssociationDict",
    "TransitGatewayRouteTableDict",
    "TransitGatewayRouteTablePropagation",
    "TransitGatewayRouteTablePropagationDict",
    "TransitGatewayRouteTableRoute",
    "TransitGatewayRouteTableRouteDict",
    "TransitGatewayVpcAttachment",
    "TransitGatewayVpcAttachmentDict",
    "TransitGatewayVpcAttachmentOptions",
    "TransitGatewayVpcAttachmentOptionsDict",
    "TrunkInterfaceAssociation",
    "TrunkInterfaceAssociationDict",
    "TunnelOption",
    "TunnelOptionDict",
    "UnassignIpv6AddressesRequest",
    "UnassignIpv6AddressesRequestDict",
    "UnassignIpv6AddressesResult",
    "UnassignIpv6AddressesResultDict",
    "UnassignPrivateIpAddressesRequest",
    "UnassignPrivateIpAddressesRequestDict",
    "UnassignPrivateNatGatewayAddressRequest",
    "UnassignPrivateNatGatewayAddressRequestDict",
    "UnassignPrivateNatGatewayAddressResult",
    "UnassignPrivateNatGatewayAddressResultDict",
    "UnlockSnapshotRequest",
    "UnlockSnapshotRequestDict",
    "UnlockSnapshotResult",
    "UnlockSnapshotResultDict",
    "UnmonitorInstancesRequest",
    "UnmonitorInstancesRequestDict",
    "UnmonitorInstancesResult",
    "UnmonitorInstancesResultDict",
    "UnsuccessfulAssociationResponseObject",
    "UnsuccessfulAssociationResponseObjectDict",
    "UnsuccessfulInstanceCreditSpecificationItem",
    "UnsuccessfulInstanceCreditSpecificationItemDict",
    "UnsuccessfulInstanceCreditSpecificationItemError",
    "UnsuccessfulInstanceCreditSpecificationItemErrorDict",
    "UnsuccessfulItem",
    "UnsuccessfulItemDict",
    "UnsuccessfulItemError",
    "UnsuccessfulItemErrorDict",
    "UnsuccessfulSuppressionResponseObject",
    "UnsuccessfulSuppressionResponseObjectDict",
    "UpdateCapacityManagerMonitoredTagKeysRequest",
    "UpdateCapacityManagerMonitoredTagKeysRequestDict",
    "UpdateCapacityManagerMonitoredTagKeysResult",
    "UpdateCapacityManagerMonitoredTagKeysResultDict",
    "UpdateCapacityManagerOrganizationsAccessRequest",
    "UpdateCapacityManagerOrganizationsAccessRequestDict",
    "UpdateCapacityManagerOrganizationsAccessResult",
    "UpdateCapacityManagerOrganizationsAccessResultDict",
    "UpdateInterruptibleCapacityReservationAllocationRequest",
    "UpdateInterruptibleCapacityReservationAllocationRequestDict",
    "UpdateInterruptibleCapacityReservationAllocationResult",
    "UpdateInterruptibleCapacityReservationAllocationResultDict",
    "UpdateSecurityGroupRuleDescriptionsEgressRequest",
    "UpdateSecurityGroupRuleDescriptionsEgressRequestDict",
    "UpdateSecurityGroupRuleDescriptionsEgressResult",
    "UpdateSecurityGroupRuleDescriptionsEgressResultDict",
    "UpdateSecurityGroupRuleDescriptionsIngressRequest",
    "UpdateSecurityGroupRuleDescriptionsIngressRequestDict",
    "UpdateSecurityGroupRuleDescriptionsIngressResult",
    "UpdateSecurityGroupRuleDescriptionsIngressResultDict",
    "UserBucket",
    "UserBucketDetails",
    "UserBucketDetailsDict",
    "UserBucketDict",
    "UserData",
    "UserDataDict",
    "UserIdGroupPair",
    "UserIdGroupPairDict",
    "VCpuCountRange",
    "VCpuCountRangeDict",
    "VCpuCountRangeRequest",
    "VCpuCountRangeRequestDict",
    "VCpuInfo",
    "VCpuInfoDict",
    "ValidateSecurityGroupQuotasForInterfaceRequest",
    "ValidateSecurityGroupQuotasForInterfaceRequestDict",
    "ValidateSecurityGroupQuotasForInterfaceResult",
    "ValidateSecurityGroupQuotasForInterfaceResultDict",
    "ValidationError",
    "ValidationErrorDict",
    "ValidationWarning",
    "ValidationWarningDict",
    "VerifiedAccessEndpoint",
    "VerifiedAccessEndpointCidrOptions",
    "VerifiedAccessEndpointCidrOptionsDict",
    "VerifiedAccessEndpointDict",
    "VerifiedAccessEndpointEniOptions",
    "VerifiedAccessEndpointEniOptionsDict",
    "VerifiedAccessEndpointLoadBalancerOptions",
    "VerifiedAccessEndpointLoadBalancerOptionsDict",
    "VerifiedAccessEndpointPortRange",
    "VerifiedAccessEndpointPortRangeDict",
    "VerifiedAccessEndpointRdsOptions",
    "VerifiedAccessEndpointRdsOptionsDict",
    "VerifiedAccessEndpointStatus",
    "VerifiedAccessEndpointStatusDict",
    "VerifiedAccessEndpointTarget",
    "VerifiedAccessEndpointTargetDict",
    "VerifiedAccessGroup",
    "VerifiedAccessGroupDict",
    "VerifiedAccessInstance",
    "VerifiedAccessInstanceCustomSubDomain",
    "VerifiedAccessInstanceCustomSubDomainDict",
    "VerifiedAccessInstanceDict",
    "VerifiedAccessInstanceLoggingConfiguration",
    "VerifiedAccessInstanceLoggingConfigurationDict",
    "VerifiedAccessInstanceOpenVpnClientConfiguration",
    "VerifiedAccessInstanceOpenVpnClientConfigurationDict",
    "VerifiedAccessInstanceOpenVpnClientConfigurationRoute",
    "VerifiedAccessInstanceOpenVpnClientConfigurationRouteDict",
    "VerifiedAccessInstanceUserTrustProviderClientConfiguration",
    "VerifiedAccessInstanceUserTrustProviderClientConfigurationDict",
    "VerifiedAccessLogCloudWatchLogsDestination",
    "VerifiedAccessLogCloudWatchLogsDestinationDict",
    "VerifiedAccessLogCloudWatchLogsDestinationOptions",
    "VerifiedAccessLogCloudWatchLogsDestinationOptionsDict",
    "VerifiedAccessLogDeliveryStatus",
    "VerifiedAccessLogDeliveryStatusDict",
    "VerifiedAccessLogKinesisDataFirehoseDestination",
    "VerifiedAccessLogKinesisDataFirehoseDestinationDict",
    "VerifiedAccessLogKinesisDataFirehoseDestinationOptions",
    "VerifiedAccessLogKinesisDataFirehoseDestinationOptionsDict",
    "VerifiedAccessLogOptions",
    "VerifiedAccessLogOptionsDict",
    "VerifiedAccessLogS3Destination",
    "VerifiedAccessLogS3DestinationDict",
    "VerifiedAccessLogS3DestinationOptions",
    "VerifiedAccessLogS3DestinationOptionsDict",
    "VerifiedAccessLogs",
    "VerifiedAccessLogsDict",
    "VerifiedAccessSseSpecificationRequest",
    "VerifiedAccessSseSpecificationRequestDict",
    "VerifiedAccessSseSpecificationResponse",
    "VerifiedAccessSseSpecificationResponseDict",
    "VerifiedAccessTrustProvider",
    "VerifiedAccessTrustProviderCondensed",
    "VerifiedAccessTrustProviderCondensedAmazonElasticComputeCloudVerifiedAccessTrustProviderApi",
    "VerifiedAccessTrustProviderCondensedAmazonElasticComputeCloudVerifiedAccessTrustProviderApiDict",
    "VerifiedAccessTrustProviderCondensedDict",
    "VerifiedAccessTrustProviderDict",
    "VgwTelemetry",
    "VgwTelemetryDict",
    "Volume",
    "VolumeAttachment",
    "VolumeAttachmentDict",
    "VolumeDetail",
    "VolumeDetailDict",
    "VolumeDict",
    "VolumeModification",
    "VolumeModificationDict",
    "VolumeRecycleBinInfo",
    "VolumeRecycleBinInfoDict",
    "VolumeStatusAction",
    "VolumeStatusActionDict",
    "VolumeStatusAttachmentStatus",
    "VolumeStatusAttachmentStatusDict",
    "VolumeStatusDetails",
    "VolumeStatusDetailsDict",
    "VolumeStatusEvent",
    "VolumeStatusEventDict",
    "VolumeStatusInfo",
    "VolumeStatusInfoDict",
    "VolumeStatusItem",
    "VolumeStatusItemDict",
    "Vpc",
    "VpcAmazonElasticComputeCloudVpcApi",
    "VpcAmazonElasticComputeCloudVpcApiDict",
    "VpcAttachment",
    "VpcAttachmentDict",
    "VpcBlockPublicAccessExclusion",
    "VpcBlockPublicAccessExclusionDict",
    "VpcBlockPublicAccessOptions",
    "VpcBlockPublicAccessOptionsDict",
    "VpcCidrBlockAssociation",
    "VpcCidrBlockAssociationDict",
    "VpcCidrBlockState",
    "VpcCidrBlockStateDict",
    "VpcClassicLink",
    "VpcClassicLinkDict",
    "VpcDict",
    "VpcEncryptionControl",
    "VpcEncryptionControlConfiguration",
    "VpcEncryptionControlConfigurationDict",
    "VpcEncryptionControlDict",
    "VpcEncryptionControlExclusion",
    "VpcEncryptionControlExclusionDict",
    "VpcEncryptionControlExclusions",
    "VpcEncryptionControlExclusionsDict",
    "VpcEncryptionNonCompliantResource",
    "VpcEncryptionNonCompliantResourceDict",
    "VpcEndpoint",
    "VpcEndpointAssociation",
    "VpcEndpointAssociationDict",
    "VpcEndpointConnection",
    "VpcEndpointConnectionDict",
    "VpcEndpointDict",
    "VpcIpv6CidrBlockAssociation",
    "VpcIpv6CidrBlockAssociationDict",
    "VpcPeeringConnection",
    "VpcPeeringConnectionDict",
    "VpcPeeringConnectionOptionsDescription",
    "VpcPeeringConnectionOptionsDescriptionDict",
    "VpcPeeringConnectionStateReason",
    "VpcPeeringConnectionStateReasonDict",
    "VpcPeeringConnectionVpcInfo",
    "VpcPeeringConnectionVpcInfoDict",
    "VpnConcentrator",
    "VpnConcentratorDict",
    "VpnConnection",
    "VpnConnectionAmazonElasticComputeCloudVpnConnectionApi",
    "VpnConnectionAmazonElasticComputeCloudVpnConnectionApiDict",
    "VpnConnectionDeviceType",
    "VpnConnectionDeviceTypeDict",
    "VpnConnectionDict",
    "VpnConnectionOptions",
    "VpnConnectionOptionsAmazonElasticComputeCloudVpnConnectionApi",
    "VpnConnectionOptionsAmazonElasticComputeCloudVpnConnectionApiDict",
    "VpnConnectionOptionsDict",
    "VpnConnectionOptionsSpecification",
    "VpnConnectionOptionsSpecificationDict",
    "VpnGateway",
    "VpnGatewayDict",
    "VpnStaticRoute",
    "VpnStaticRouteDict",
    "VpnTunnelLogOptions",
    "VpnTunnelLogOptionsDict",
    "VpnTunnelLogOptionsSpecification",
    "VpnTunnelLogOptionsSpecificationDict",
    "VpnTunnelOptionsSpecification",
    "VpnTunnelOptionsSpecificationDict",
    "WithdrawByoipCidrRequest",
    "WithdrawByoipCidrRequestDict",
    "WithdrawByoipCidrResult",
    "WithdrawByoipCidrResultDict",
]
