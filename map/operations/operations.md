<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_ec2/apis/operations.py` · 358 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.accept_capacity_reservation_billing_ownership

- **Route**: `POST /?Action=AcceptCapacityReservationBillingOwnership`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_capacity_reservation_billing_ownership(body: ActionAcceptCapacityReservationBillingOwnershipRequest | ActionAcceptCapacityReservationBillingOwnershipRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAcceptCapacityReservationBillingOwnershipRequest` | `amazon_ec2/models/action_accept_capacity_reservation_billing_ownership_request.py` |
| `ActionAcceptCapacityReservationBillingOwnershipRequestDict` | `amazon_ec2/models/action_accept_capacity_reservation_billing_ownership_request.py` |

### client.operations.accept_reserved_instances_exchange_quote

- **Route**: `POST /?Action=AcceptReservedInstancesExchangeQuote`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_reserved_instances_exchange_quote(body: ActionAcceptReservedInstancesExchangeQuoteRequest | ActionAcceptReservedInstancesExchangeQuoteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAcceptReservedInstancesExchangeQuoteRequest` | `amazon_ec2/models/action_accept_reserved_instances_exchange_quote_request.py` |
| `ActionAcceptReservedInstancesExchangeQuoteRequestDict` | `amazon_ec2/models/action_accept_reserved_instances_exchange_quote_request.py` |

### client.operations.advertise_byoip_cidr

- **Route**: `POST /?Action=AdvertiseByoipCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def advertise_byoip_cidr(body: ActionAdvertiseByoipCidrRequest | ActionAdvertiseByoipCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAdvertiseByoipCidrRequest` | `amazon_ec2/models/action_advertise_byoip_cidr_request.py` |
| `ActionAdvertiseByoipCidrRequestDict` | `amazon_ec2/models/action_advertise_byoip_cidr_request.py` |

### client.operations.allocate_address2

- **Route**: `POST /?Action=AllocateAddress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def allocate_address2(body: ActionAllocateAddressRequest | ActionAllocateAddressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAllocateAddressRequest` | `amazon_ec2/models/action_allocate_address_request.py` |
| `ActionAllocateAddressRequestDict` | `amazon_ec2/models/action_allocate_address_request.py` |

### client.operations.allocate_hosts

- **Route**: `POST /?Action=AllocateHosts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def allocate_hosts(body: ActionAllocateHostsRequest | ActionAllocateHostsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAllocateHostsRequest` | `amazon_ec2/models/action_allocate_hosts_request.py` |
| `ActionAllocateHostsRequestDict` | `amazon_ec2/models/action_allocate_hosts_request.py` |

### client.operations.allocate_ipam_pool_cidr

- **Route**: `POST /?Action=AllocateIpamPoolCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def allocate_ipam_pool_cidr(body: ActionAllocateIpamPoolCidrRequest | ActionAllocateIpamPoolCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAllocateIpamPoolCidrRequest` | `amazon_ec2/models/action_allocate_ipam_pool_cidr_request.py` |
| `ActionAllocateIpamPoolCidrRequestDict` | `amazon_ec2/models/action_allocate_ipam_pool_cidr_request.py` |

### client.operations.assign_ipv6_addresses

- **Route**: `POST /?Action=AssignIpv6Addresses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def assign_ipv6_addresses(body: ActionAssignIpv6AddressesRequest | ActionAssignIpv6AddressesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssignIpv6AddressesRequest` | `amazon_ec2/models/action_assign_ipv6_addresses_request.py` |
| `ActionAssignIpv6AddressesRequestDict` | `amazon_ec2/models/action_assign_ipv6_addresses_request.py` |

### client.operations.assign_private_ip_addresses

- **Route**: `POST /?Action=AssignPrivateIpAddresses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def assign_private_ip_addresses(body: ActionAssignPrivateIpAddressesRequest | ActionAssignPrivateIpAddressesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssignPrivateIpAddressesRequest` | `amazon_ec2/models/action_assign_private_ip_addresses_request.py` |
| `ActionAssignPrivateIpAddressesRequestDict` | `amazon_ec2/models/action_assign_private_ip_addresses_request.py` |

### client.operations.assign_private_nat_gateway_address

- **Route**: `POST /?Action=AssignPrivateNatGatewayAddress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def assign_private_nat_gateway_address(body: ActionAssignPrivateNatGatewayAddressRequest | ActionAssignPrivateNatGatewayAddressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssignPrivateNatGatewayAddressRequest` | `amazon_ec2/models/action_assign_private_nat_gateway_address_request.py` |
| `ActionAssignPrivateNatGatewayAddressRequestDict` | `amazon_ec2/models/action_assign_private_nat_gateway_address_request.py` |

### client.operations.associate_capacity_reservation_billing_owner

- **Route**: `POST /?Action=AssociateCapacityReservationBillingOwner`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_capacity_reservation_billing_owner(body: ActionAssociateCapacityReservationBillingOwnerRequest | ActionAssociateCapacityReservationBillingOwnerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateCapacityReservationBillingOwnerRequest` | `amazon_ec2/models/action_associate_capacity_reservation_billing_owner_request.py` |
| `ActionAssociateCapacityReservationBillingOwnerRequestDict` | `amazon_ec2/models/action_associate_capacity_reservation_billing_owner_request.py` |

### client.operations.associate_enclave_certificate_iam_role

- **Route**: `POST /?Action=AssociateEnclaveCertificateIamRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_enclave_certificate_iam_role(body: ActionAssociateEnclaveCertificateIamRoleRequest | ActionAssociateEnclaveCertificateIamRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateEnclaveCertificateIamRoleRequest` | `amazon_ec2/models/action_associate_enclave_certificate_iam_role_request.py` |
| `ActionAssociateEnclaveCertificateIamRoleRequestDict` | `amazon_ec2/models/action_associate_enclave_certificate_iam_role_request.py` |

### client.operations.associate_iam_instance_profile

- **Route**: `POST /?Action=AssociateIamInstanceProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_iam_instance_profile(body: ActionAssociateIamInstanceProfileRequest | ActionAssociateIamInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateIamInstanceProfileRequest` | `amazon_ec2/models/action_associate_iam_instance_profile_request.py` |
| `ActionAssociateIamInstanceProfileRequestDict` | `amazon_ec2/models/action_associate_iam_instance_profile_request.py` |

### client.operations.associate_nat_gateway_address

- **Route**: `POST /?Action=AssociateNatGatewayAddress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_nat_gateway_address(body: ActionAssociateNatGatewayAddressRequest | ActionAssociateNatGatewayAddressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateNatGatewayAddressRequest` | `amazon_ec2/models/action_associate_nat_gateway_address_request.py` |
| `ActionAssociateNatGatewayAddressRequestDict` | `amazon_ec2/models/action_associate_nat_gateway_address_request.py` |

### client.operations.associate_security_group_vpc

- **Route**: `POST /?Action=AssociateSecurityGroupVpc`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_security_group_vpc(body: ActionAssociateSecurityGroupVpcRequest | ActionAssociateSecurityGroupVpcRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateSecurityGroupVpcRequest` | `amazon_ec2/models/action_associate_security_group_vpc_request.py` |
| `ActionAssociateSecurityGroupVpcRequestDict` | `amazon_ec2/models/action_associate_security_group_vpc_request.py` |

### client.operations.associate_subnet_cidr_block

- **Route**: `POST /?Action=AssociateSubnetCidrBlock`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_subnet_cidr_block(body: ActionAssociateSubnetCidrBlockRequest | ActionAssociateSubnetCidrBlockRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateSubnetCidrBlockRequest` | `amazon_ec2/models/action_associate_subnet_cidr_block_request.py` |
| `ActionAssociateSubnetCidrBlockRequestDict` | `amazon_ec2/models/action_associate_subnet_cidr_block_request.py` |

### client.operations.associate_trunk_interface

- **Route**: `POST /?Action=AssociateTrunkInterface`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_trunk_interface(body: ActionAssociateTrunkInterfaceRequest | ActionAssociateTrunkInterfaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateTrunkInterfaceRequest` | `amazon_ec2/models/action_associate_trunk_interface_request.py` |
| `ActionAssociateTrunkInterfaceRequestDict` | `amazon_ec2/models/action_associate_trunk_interface_request.py` |

### client.operations.associate_vpc_cidr_block

- **Route**: `POST /?Action=AssociateVpcCidrBlock`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_vpc_cidr_block(body: ActionAssociateVpcCidrBlockRequest | ActionAssociateVpcCidrBlockRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateVpcCidrBlockRequest` | `amazon_ec2/models/action_associate_vpc_cidr_block_request.py` |
| `ActionAssociateVpcCidrBlockRequestDict` | `amazon_ec2/models/action_associate_vpc_cidr_block_request.py` |

### client.operations.attach_classic_link_vpc

- **Route**: `POST /?Action=AttachClassicLinkVpc`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_classic_link_vpc(body: ActionAttachClassicLinkVpcRequest | ActionAttachClassicLinkVpcRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAttachClassicLinkVpcRequest` | `amazon_ec2/models/action_attach_classic_link_vpc_request.py` |
| `ActionAttachClassicLinkVpcRequestDict` | `amazon_ec2/models/action_attach_classic_link_vpc_request.py` |

### client.operations.attach_image_watermark

- **Route**: `POST /?Action=AttachImageWatermark`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_image_watermark(body: ActionAttachImageWatermarkRequest | ActionAttachImageWatermarkRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAttachImageWatermarkRequest` | `amazon_ec2/models/action_attach_image_watermark_request.py` |
| `ActionAttachImageWatermarkRequestDict` | `amazon_ec2/models/action_attach_image_watermark_request.py` |

### client.operations.authorize_client_vpn_ingress

- **Route**: `POST /?Action=AuthorizeClientVpnIngress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def authorize_client_vpn_ingress(body: ActionAuthorizeClientVpnIngressRequest | ActionAuthorizeClientVpnIngressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAuthorizeClientVpnIngressRequest` | `amazon_ec2/models/action_authorize_client_vpn_ingress_request.py` |
| `ActionAuthorizeClientVpnIngressRequestDict` | `amazon_ec2/models/action_authorize_client_vpn_ingress_request.py` |

### client.operations.authorize_security_group_egress

- **Route**: `POST /?Action=AuthorizeSecurityGroupEgress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def authorize_security_group_egress(body: ActionAuthorizeSecurityGroupEgressRequest | ActionAuthorizeSecurityGroupEgressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAuthorizeSecurityGroupEgressRequest` | `amazon_ec2/models/action_authorize_security_group_egress_request.py` |
| `ActionAuthorizeSecurityGroupEgressRequestDict` | `amazon_ec2/models/action_authorize_security_group_egress_request.py` |

### client.operations.authorize_security_group_ingress

- **Route**: `POST /?Action=AuthorizeSecurityGroupIngress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def authorize_security_group_ingress(body: ActionAuthorizeSecurityGroupIngressRequest | ActionAuthorizeSecurityGroupIngressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAuthorizeSecurityGroupIngressRequest` | `amazon_ec2/models/action_authorize_security_group_ingress_request.py` |
| `ActionAuthorizeSecurityGroupIngressRequestDict` | `amazon_ec2/models/action_authorize_security_group_ingress_request.py` |

### client.operations.bundle_instance

- **Route**: `POST /?Action=BundleInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def bundle_instance(body: ActionBundleInstanceRequest | ActionBundleInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionBundleInstanceRequest` | `amazon_ec2/models/action_bundle_instance_request.py` |
| `ActionBundleInstanceRequestDict` | `amazon_ec2/models/action_bundle_instance_request.py` |

### client.operations.cancel_bundle_task

- **Route**: `POST /?Action=CancelBundleTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_bundle_task(body: ActionCancelBundleTaskRequest | ActionCancelBundleTaskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCancelBundleTaskRequest` | `amazon_ec2/models/action_cancel_bundle_task_request.py` |
| `ActionCancelBundleTaskRequestDict` | `amazon_ec2/models/action_cancel_bundle_task_request.py` |

### client.operations.cancel_conversion_task

- **Route**: `POST /?Action=CancelConversionTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_conversion_task(body: ActionCancelConversionTaskRequest | ActionCancelConversionTaskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCancelConversionTaskRequest` | `amazon_ec2/models/action_cancel_conversion_task_request.py` |
| `ActionCancelConversionTaskRequestDict` | `amazon_ec2/models/action_cancel_conversion_task_request.py` |

### client.operations.cancel_export_task

- **Route**: `POST /?Action=CancelExportTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_export_task(body: ActionCancelExportTaskRequest | ActionCancelExportTaskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCancelExportTaskRequest` | `amazon_ec2/models/action_cancel_export_task_request.py` |
| `ActionCancelExportTaskRequestDict` | `amazon_ec2/models/action_cancel_export_task_request.py` |

### client.operations.cancel_image_launch_permission

- **Route**: `POST /?Action=CancelImageLaunchPermission`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_image_launch_permission(body: ActionCancelImageLaunchPermissionRequest | ActionCancelImageLaunchPermissionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCancelImageLaunchPermissionRequest` | `amazon_ec2/models/action_cancel_image_launch_permission_request.py` |
| `ActionCancelImageLaunchPermissionRequestDict` | `amazon_ec2/models/action_cancel_image_launch_permission_request.py` |

### client.operations.cancel_import_task

- **Route**: `POST /?Action=CancelImportTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_import_task(body: ActionCancelImportTaskRequest | ActionCancelImportTaskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCancelImportTaskRequest` | `amazon_ec2/models/action_cancel_import_task_request.py` |
| `ActionCancelImportTaskRequestDict` | `amazon_ec2/models/action_cancel_import_task_request.py` |

### client.operations.cancel_spot_instance_requests

- **Route**: `POST /?Action=CancelSpotInstanceRequests`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_spot_instance_requests(body: ActionCancelSpotInstanceRequestsRequest | ActionCancelSpotInstanceRequestsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCancelSpotInstanceRequestsRequest` | `amazon_ec2/models/action_cancel_spot_instance_requests_request.py` |
| `ActionCancelSpotInstanceRequestsRequestDict` | `amazon_ec2/models/action_cancel_spot_instance_requests_request.py` |

### client.operations.confirm_product_instance

- **Route**: `POST /?Action=ConfirmProductInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def confirm_product_instance(body: ActionConfirmProductInstanceRequest | ActionConfirmProductInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionConfirmProductInstanceRequest` | `amazon_ec2/models/action_confirm_product_instance_request.py` |
| `ActionConfirmProductInstanceRequestDict` | `amazon_ec2/models/action_confirm_product_instance_request.py` |

### client.operations.copy_fpga_image

- **Route**: `POST /?Action=CopyFpgaImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def copy_fpga_image(body: ActionCopyFpgaImageRequest | ActionCopyFpgaImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCopyFpgaImageRequest` | `amazon_ec2/models/action_copy_fpga_image_request.py` |
| `ActionCopyFpgaImageRequestDict` | `amazon_ec2/models/action_copy_fpga_image_request.py` |

### client.operations.copy_image

- **Route**: `POST /?Action=CopyImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def copy_image(body: ActionCopyImageRequest | ActionCopyImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCopyImageRequest` | `amazon_ec2/models/action_copy_image_request.py` |
| `ActionCopyImageRequestDict` | `amazon_ec2/models/action_copy_image_request.py` |

### client.operations.copy_snapshot

- **Route**: `POST /?Action=CopySnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def copy_snapshot(body: ActionCopySnapshotRequest | ActionCopySnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCopySnapshotRequest` | `amazon_ec2/models/action_copy_snapshot_request.py` |
| `ActionCopySnapshotRequestDict` | `amazon_ec2/models/action_copy_snapshot_request.py` |

### client.operations.copy_volumes

- **Route**: `POST /?Action=CopyVolumes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def copy_volumes(body: ActionCopyVolumesRequest | ActionCopyVolumesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCopyVolumesRequest` | `amazon_ec2/models/action_copy_volumes_request.py` |
| `ActionCopyVolumesRequestDict` | `amazon_ec2/models/action_copy_volumes_request.py` |

### client.operations.create_capacity_reservation_cancellation_quote

- **Route**: `POST /?Action=CreateCapacityReservationCancellationQuote`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_capacity_reservation_cancellation_quote(body: ActionCreateCapacityReservationCancellationQuoteRequest | ActionCreateCapacityReservationCancellationQuoteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateCapacityReservationCancellationQuoteRequest` | `amazon_ec2/models/action_create_capacity_reservation_cancellation_quote_request.py` |
| `ActionCreateCapacityReservationCancellationQuoteRequestDict` | `amazon_ec2/models/action_create_capacity_reservation_cancellation_quote_request.py` |

### client.operations.create_capacity_reservation_date_change_quote

- **Route**: `POST /?Action=CreateCapacityReservationDateChangeQuote`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_capacity_reservation_date_change_quote(body: ActionCreateCapacityReservationDateChangeQuoteRequest | ActionCreateCapacityReservationDateChangeQuoteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateCapacityReservationDateChangeQuoteRequest` | `amazon_ec2/models/action_create_capacity_reservation_date_change_quote_request.py` |
| `ActionCreateCapacityReservationDateChangeQuoteRequestDict` | `amazon_ec2/models/action_create_capacity_reservation_date_change_quote_request.py` |

### client.operations.create_coip_cidr

- **Route**: `POST /?Action=CreateCoipCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_coip_cidr(body: ActionCreateCoipCidrRequest | ActionCreateCoipCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateCoipCidrRequest` | `amazon_ec2/models/action_create_coip_cidr_request.py` |
| `ActionCreateCoipCidrRequestDict` | `amazon_ec2/models/action_create_coip_cidr_request.py` |

### client.operations.create_default_subnet

- **Route**: `POST /?Action=CreateDefaultSubnet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_default_subnet(body: ActionCreateDefaultSubnetRequest | ActionCreateDefaultSubnetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateDefaultSubnetRequest` | `amazon_ec2/models/action_create_default_subnet_request.py` |
| `ActionCreateDefaultSubnetRequestDict` | `amazon_ec2/models/action_create_default_subnet_request.py` |

### client.operations.create_default_vpc

- **Route**: `POST /?Action=CreateDefaultVpc`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_default_vpc(body: ActionCreateDefaultVpcRequest | ActionCreateDefaultVpcRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateDefaultVpcRequest` | `amazon_ec2/models/action_create_default_vpc_request.py` |
| `ActionCreateDefaultVpcRequestDict` | `amazon_ec2/models/action_create_default_vpc_request.py` |

### client.operations.create_delegate_mac_volume_ownership_task

- **Route**: `POST /?Action=CreateDelegateMacVolumeOwnershipTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_delegate_mac_volume_ownership_task(body: ActionCreateDelegateMacVolumeOwnershipTaskRequest | ActionCreateDelegateMacVolumeOwnershipTaskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateDelegateMacVolumeOwnershipTaskRequest` | `amazon_ec2/models/action_create_delegate_mac_volume_ownership_task_request.py` |
| `ActionCreateDelegateMacVolumeOwnershipTaskRequestDict` | `amazon_ec2/models/action_create_delegate_mac_volume_ownership_task_request.py` |

### client.operations.create_instance_export_task

- **Route**: `POST /?Action=CreateInstanceExportTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_instance_export_task(body: ActionCreateInstanceExportTaskRequest | ActionCreateInstanceExportTaskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateInstanceExportTaskRequest` | `amazon_ec2/models/action_create_instance_export_task_request.py` |
| `ActionCreateInstanceExportTaskRequestDict` | `amazon_ec2/models/action_create_instance_export_task_request.py` |

### client.operations.create_interruptible_capacity_reservation_allocation

- **Route**: `POST /?Action=CreateInterruptibleCapacityReservationAllocation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_interruptible_capacity_reservation_allocation(body: ActionCreateInterruptibleCapacityReservationAllocationRequest | ActionCreateInterruptibleCapacityReservationAllocationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateInterruptibleCapacityReservationAllocationRequest` | `amazon_ec2/models/action_create_interruptible_capacity_reservation_allocation_request.py` |
| `ActionCreateInterruptibleCapacityReservationAllocationRequestDict` | `amazon_ec2/models/action_create_interruptible_capacity_reservation_allocation_request.py` |

### client.operations.create_mac_system_integrity_protection_modification_task

- **Route**: `POST /?Action=CreateMacSystemIntegrityProtectionModificationTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_mac_system_integrity_protection_modification_task(body: ActionCreateMacSystemIntegrityProtectionModificationTaskRequest | ActionCreateMacSystemIntegrityProtectionModificationTaskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateMacSystemIntegrityProtectionModificationTaskRequest` | `amazon_ec2/models/action_create_mac_system_integrity_protection_modification_task_request.py` |
| `ActionCreateMacSystemIntegrityProtectionModificationTaskRequestDict` | `amazon_ec2/models/action_create_mac_system_integrity_protection_modification_task_request.py` |

### client.operations.create_network_acl_entry

- **Route**: `POST /?Action=CreateNetworkAclEntry`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_network_acl_entry(body: ActionCreateNetworkAclEntryRequest | ActionCreateNetworkAclEntryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateNetworkAclEntryRequest` | `amazon_ec2/models/action_create_network_acl_entry_request.py` |
| `ActionCreateNetworkAclEntryRequestDict` | `amazon_ec2/models/action_create_network_acl_entry_request.py` |

### client.operations.create_replace_root_volume_task

- **Route**: `POST /?Action=CreateReplaceRootVolumeTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_replace_root_volume_task(body: ActionCreateReplaceRootVolumeTaskRequest | ActionCreateReplaceRootVolumeTaskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateReplaceRootVolumeTaskRequest` | `amazon_ec2/models/action_create_replace_root_volume_task_request.py` |
| `ActionCreateReplaceRootVolumeTaskRequestDict` | `amazon_ec2/models/action_create_replace_root_volume_task_request.py` |

### client.operations.create_restore_image_task

- **Route**: `POST /?Action=CreateRestoreImageTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_restore_image_task(body: ActionCreateRestoreImageTaskRequest | ActionCreateRestoreImageTaskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateRestoreImageTaskRequest` | `amazon_ec2/models/action_create_restore_image_task_request.py` |
| `ActionCreateRestoreImageTaskRequestDict` | `amazon_ec2/models/action_create_restore_image_task_request.py` |

### client.operations.create_route

- **Route**: `POST /?Action=CreateRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_route(body: ActionCreateRouteRequest | ActionCreateRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateRouteRequest` | `amazon_ec2/models/action_create_route_request.py` |
| `ActionCreateRouteRequestDict` | `amazon_ec2/models/action_create_route_request.py` |

### client.operations.create_store_image_task

- **Route**: `POST /?Action=CreateStoreImageTask`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_store_image_task(body: ActionCreateStoreImageTaskRequest | ActionCreateStoreImageTaskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateStoreImageTaskRequest` | `amazon_ec2/models/action_create_store_image_task_request.py` |
| `ActionCreateStoreImageTaskRequestDict` | `amazon_ec2/models/action_create_store_image_task_request.py` |

### client.operations.create_vpn_connection_route

- **Route**: `POST /?Action=CreateVpnConnectionRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpn_connection_route(body: ActionCreateVpnConnectionRouteRequest | ActionCreateVpnConnectionRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVpnConnectionRouteRequest` | `amazon_ec2/models/action_create_vpn_connection_route_request.py` |
| `ActionCreateVpnConnectionRouteRequestDict` | `amazon_ec2/models/action_create_vpn_connection_route_request.py` |

### client.operations.delete_coip_cidr

- **Route**: `POST /?Action=DeleteCoipCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_coip_cidr(body: ActionDeleteCoipCidrRequest | ActionDeleteCoipCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteCoipCidrRequest` | `amazon_ec2/models/action_delete_coip_cidr_request.py` |
| `ActionDeleteCoipCidrRequestDict` | `amazon_ec2/models/action_delete_coip_cidr_request.py` |

### client.operations.delete_network_acl_entry

- **Route**: `POST /?Action=DeleteNetworkAclEntry`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_network_acl_entry(body: ActionDeleteNetworkAclEntryRequest | ActionDeleteNetworkAclEntryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteNetworkAclEntryRequest` | `amazon_ec2/models/action_delete_network_acl_entry_request.py` |
| `ActionDeleteNetworkAclEntryRequestDict` | `amazon_ec2/models/action_delete_network_acl_entry_request.py` |

### client.operations.delete_network_insights_access_scope_analysis

- **Route**: `POST /?Action=DeleteNetworkInsightsAccessScopeAnalysis`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_network_insights_access_scope_analysis(body: ActionDeleteNetworkInsightsAccessScopeAnalysisRequest | ActionDeleteNetworkInsightsAccessScopeAnalysisRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteNetworkInsightsAccessScopeAnalysisRequest` | `amazon_ec2/models/action_delete_network_insights_access_scope_analysis_request.py` |
| `ActionDeleteNetworkInsightsAccessScopeAnalysisRequestDict` | `amazon_ec2/models/action_delete_network_insights_access_scope_analysis_request.py` |

### client.operations.delete_network_insights_analysis

- **Route**: `POST /?Action=DeleteNetworkInsightsAnalysis`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_network_insights_analysis(body: ActionDeleteNetworkInsightsAnalysisRequest | ActionDeleteNetworkInsightsAnalysisRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteNetworkInsightsAnalysisRequest` | `amazon_ec2/models/action_delete_network_insights_analysis_request.py` |
| `ActionDeleteNetworkInsightsAnalysisRequestDict` | `amazon_ec2/models/action_delete_network_insights_analysis_request.py` |

### client.operations.delete_queued_reserved_instances

- **Route**: `POST /?Action=DeleteQueuedReservedInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_queued_reserved_instances(body: ActionDeleteQueuedReservedInstancesRequest | ActionDeleteQueuedReservedInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteQueuedReservedInstancesRequest` | `amazon_ec2/models/action_delete_queued_reserved_instances_request.py` |
| `ActionDeleteQueuedReservedInstancesRequestDict` | `amazon_ec2/models/action_delete_queued_reserved_instances_request.py` |

### client.operations.delete_route

- **Route**: `POST /?Action=DeleteRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_route(body: ActionDeleteRouteRequest | ActionDeleteRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteRouteRequest` | `amazon_ec2/models/action_delete_route_request.py` |
| `ActionDeleteRouteRequestDict` | `amazon_ec2/models/action_delete_route_request.py` |

### client.operations.delete_vpn_connection_route

- **Route**: `POST /?Action=DeleteVpnConnectionRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpn_connection_route(body: ActionDeleteVpnConnectionRouteRequest | ActionDeleteVpnConnectionRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVpnConnectionRouteRequest` | `amazon_ec2/models/action_delete_vpn_connection_route_request.py` |
| `ActionDeleteVpnConnectionRouteRequestDict` | `amazon_ec2/models/action_delete_vpn_connection_route_request.py` |

### client.operations.deprovision_byoip_cidr

- **Route**: `POST /?Action=DeprovisionByoipCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deprovision_byoip_cidr(body: ActionDeprovisionByoipCidrRequest | ActionDeprovisionByoipCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeprovisionByoipCidrRequest` | `amazon_ec2/models/action_deprovision_byoip_cidr_request.py` |
| `ActionDeprovisionByoipCidrRequestDict` | `amazon_ec2/models/action_deprovision_byoip_cidr_request.py` |

### client.operations.deprovision_ipam_byoasn

- **Route**: `POST /?Action=DeprovisionIpamByoasn`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deprovision_ipam_byoasn(body: ActionDeprovisionIpamByoasnRequest | ActionDeprovisionIpamByoasnRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeprovisionIpamByoasnRequest` | `amazon_ec2/models/action_deprovision_ipam_byoasn_request.py` |
| `ActionDeprovisionIpamByoasnRequestDict` | `amazon_ec2/models/action_deprovision_ipam_byoasn_request.py` |

### client.operations.deprovision_ipam_pool_cidr

- **Route**: `POST /?Action=DeprovisionIpamPoolCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deprovision_ipam_pool_cidr(body: ActionDeprovisionIpamPoolCidrRequest | ActionDeprovisionIpamPoolCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeprovisionIpamPoolCidrRequest` | `amazon_ec2/models/action_deprovision_ipam_pool_cidr_request.py` |
| `ActionDeprovisionIpamPoolCidrRequestDict` | `amazon_ec2/models/action_deprovision_ipam_pool_cidr_request.py` |

### client.operations.deprovision_public_ipv4_pool_cidr

- **Route**: `POST /?Action=DeprovisionPublicIpv4PoolCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deprovision_public_ipv4_pool_cidr(body: ActionDeprovisionPublicIpv4PoolCidrRequest | ActionDeprovisionPublicIpv4PoolCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeprovisionPublicIpv4PoolCidrRequest` | `amazon_ec2/models/action_deprovision_public_ipv4_pool_cidr_request.py` |
| `ActionDeprovisionPublicIpv4PoolCidrRequestDict` | `amazon_ec2/models/action_deprovision_public_ipv4_pool_cidr_request.py` |

### client.operations.deregister_transit_gateway_multicast_group_members

- **Route**: `POST /?Action=DeregisterTransitGatewayMulticastGroupMembers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deregister_transit_gateway_multicast_group_members(body: ActionDeregisterTransitGatewayMulticastGroupMembersRequest | ActionDeregisterTransitGatewayMulticastGroupMembersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeregisterTransitGatewayMulticastGroupMembersRequest` | `amazon_ec2/models/action_deregister_transit_gateway_multicast_group_members_request.py` |
| `ActionDeregisterTransitGatewayMulticastGroupMembersRequestDict` | `amazon_ec2/models/action_deregister_transit_gateway_multicast_group_members_request.py` |

### client.operations.deregister_transit_gateway_multicast_group_sources

- **Route**: `POST /?Action=DeregisterTransitGatewayMulticastGroupSources`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deregister_transit_gateway_multicast_group_sources(body: ActionDeregisterTransitGatewayMulticastGroupSourcesRequest | ActionDeregisterTransitGatewayMulticastGroupSourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeregisterTransitGatewayMulticastGroupSourcesRequest` | `amazon_ec2/models/action_deregister_transit_gateway_multicast_group_sources_request.py` |
| `ActionDeregisterTransitGatewayMulticastGroupSourcesRequestDict` | `amazon_ec2/models/action_deregister_transit_gateway_multicast_group_sources_request.py` |

### client.operations.describe_account_attributes

- **Route**: `POST /?Action=DescribeAccountAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_account_attributes(body: ActionDescribeAccountAttributesRequest | ActionDescribeAccountAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeAccountAttributesRequest` | `amazon_ec2/models/action_describe_account_attributes_request.py` |
| `ActionDescribeAccountAttributesRequestDict` | `amazon_ec2/models/action_describe_account_attributes_request.py` |

### client.operations.describe_account_vpc_encryption_control

- **Route**: `POST /?Action=DescribeAccountVpcEncryptionControl`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_account_vpc_encryption_control(body: ActionDescribeAccountVpcEncryptionControlRequest | ActionDescribeAccountVpcEncryptionControlRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeAccountVpcEncryptionControlRequest` | `amazon_ec2/models/action_describe_account_vpc_encryption_control_request.py` |
| `ActionDescribeAccountVpcEncryptionControlRequestDict` | `amazon_ec2/models/action_describe_account_vpc_encryption_control_request.py` |

### client.operations.describe_addresses

- **Route**: `POST /?Action=DescribeAddresses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_addresses(body: ActionDescribeAddressesRequest | ActionDescribeAddressesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeAddressesRequest` | `amazon_ec2/models/action_describe_addresses_request.py` |
| `ActionDescribeAddressesRequestDict` | `amazon_ec2/models/action_describe_addresses_request.py` |

### client.operations.describe_addresses_attribute

- **Route**: `POST /?Action=DescribeAddressesAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_addresses_attribute(body: ActionDescribeAddressesAttributeRequest | ActionDescribeAddressesAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeAddressesAttributeRequest` | `amazon_ec2/models/action_describe_addresses_attribute_request.py` |
| `ActionDescribeAddressesAttributeRequestDict` | `amazon_ec2/models/action_describe_addresses_attribute_request.py` |

### client.operations.describe_aggregate_id_format

- **Route**: `POST /?Action=DescribeAggregateIdFormat`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_aggregate_id_format(body: ActionDescribeAggregateIdFormatRequest | ActionDescribeAggregateIdFormatRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeAggregateIdFormatRequest` | `amazon_ec2/models/action_describe_aggregate_id_format_request.py` |
| `ActionDescribeAggregateIdFormatRequestDict` | `amazon_ec2/models/action_describe_aggregate_id_format_request.py` |

### client.operations.describe_application_status

- **Route**: `POST /?Action=DescribeApplicationStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_application_status(body: ActionDescribeApplicationStatusRequest | ActionDescribeApplicationStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeApplicationStatusRequest` | `amazon_ec2/models/action_describe_application_status_request.py` |
| `ActionDescribeApplicationStatusRequestDict` | `amazon_ec2/models/action_describe_application_status_request.py` |

### client.operations.describe_application_status_check_associations

- **Route**: `POST /?Action=DescribeApplicationStatusCheckAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_application_status_check_associations(body: ActionDescribeApplicationStatusCheckAssociationsRequest | ActionDescribeApplicationStatusCheckAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeApplicationStatusCheckAssociationsRequest` | `amazon_ec2/models/action_describe_application_status_check_associations_request.py` |
| `ActionDescribeApplicationStatusCheckAssociationsRequestDict` | `amazon_ec2/models/action_describe_application_status_check_associations_request.py` |

### client.operations.describe_availability_zones

- **Route**: `POST /?Action=DescribeAvailabilityZones`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_availability_zones(body: ActionDescribeAvailabilityZonesRequest | ActionDescribeAvailabilityZonesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeAvailabilityZonesRequest` | `amazon_ec2/models/action_describe_availability_zones_request.py` |
| `ActionDescribeAvailabilityZonesRequestDict` | `amazon_ec2/models/action_describe_availability_zones_request.py` |

### client.operations.describe_bundle_tasks

- **Route**: `POST /?Action=DescribeBundleTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_bundle_tasks(body: ActionDescribeBundleTasksRequest | ActionDescribeBundleTasksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeBundleTasksRequest` | `amazon_ec2/models/action_describe_bundle_tasks_request.py` |
| `ActionDescribeBundleTasksRequestDict` | `amazon_ec2/models/action_describe_bundle_tasks_request.py` |

### client.operations.describe_byoip_cidrs

- **Route**: `POST /?Action=DescribeByoipCidrs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_byoip_cidrs(body: ActionDescribeByoipCidrsRequest | ActionDescribeByoipCidrsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeByoipCidrsRequest` | `amazon_ec2/models/action_describe_byoip_cidrs_request.py` |
| `ActionDescribeByoipCidrsRequestDict` | `amazon_ec2/models/action_describe_byoip_cidrs_request.py` |

### client.operations.describe_capacity_block_extension_history

- **Route**: `POST /?Action=DescribeCapacityBlockExtensionHistory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_block_extension_history(body: ActionDescribeCapacityBlockExtensionHistoryRequest | ActionDescribeCapacityBlockExtensionHistoryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityBlockExtensionHistoryRequest` | `amazon_ec2/models/action_describe_capacity_block_extension_history_request.py` |
| `ActionDescribeCapacityBlockExtensionHistoryRequestDict` | `amazon_ec2/models/action_describe_capacity_block_extension_history_request.py` |

### client.operations.describe_capacity_block_extension_offerings

- **Route**: `POST /?Action=DescribeCapacityBlockExtensionOfferings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_block_extension_offerings(body: ActionDescribeCapacityBlockExtensionOfferingsRequest | ActionDescribeCapacityBlockExtensionOfferingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityBlockExtensionOfferingsRequest` | `amazon_ec2/models/action_describe_capacity_block_extension_offerings_request.py` |
| `ActionDescribeCapacityBlockExtensionOfferingsRequestDict` | `amazon_ec2/models/action_describe_capacity_block_extension_offerings_request.py` |

### client.operations.describe_capacity_block_offerings

- **Route**: `POST /?Action=DescribeCapacityBlockOfferings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_block_offerings(body: ActionDescribeCapacityBlockOfferingsRequest | ActionDescribeCapacityBlockOfferingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityBlockOfferingsRequest` | `amazon_ec2/models/action_describe_capacity_block_offerings_request.py` |
| `ActionDescribeCapacityBlockOfferingsRequestDict` | `amazon_ec2/models/action_describe_capacity_block_offerings_request.py` |

### client.operations.describe_capacity_block_status

- **Route**: `POST /?Action=DescribeCapacityBlockStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_block_status(body: ActionDescribeCapacityBlockStatusRequest | ActionDescribeCapacityBlockStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityBlockStatusRequest` | `amazon_ec2/models/action_describe_capacity_block_status_request.py` |
| `ActionDescribeCapacityBlockStatusRequestDict` | `amazon_ec2/models/action_describe_capacity_block_status_request.py` |

### client.operations.describe_capacity_blocks

- **Route**: `POST /?Action=DescribeCapacityBlocks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_blocks(body: ActionDescribeCapacityBlocksRequest | ActionDescribeCapacityBlocksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityBlocksRequest` | `amazon_ec2/models/action_describe_capacity_blocks_request.py` |
| `ActionDescribeCapacityBlocksRequestDict` | `amazon_ec2/models/action_describe_capacity_blocks_request.py` |

### client.operations.describe_capacity_reservation_billing_requests

- **Route**: `POST /?Action=DescribeCapacityReservationBillingRequests`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_reservation_billing_requests(body: ActionDescribeCapacityReservationBillingRequestsRequest | ActionDescribeCapacityReservationBillingRequestsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityReservationBillingRequestsRequest` | `amazon_ec2/models/action_describe_capacity_reservation_billing_requests_request.py` |
| `ActionDescribeCapacityReservationBillingRequestsRequestDict` | `amazon_ec2/models/action_describe_capacity_reservation_billing_requests_request.py` |

### client.operations.describe_capacity_reservation_cancellation_quotes

- **Route**: `POST /?Action=DescribeCapacityReservationCancellationQuotes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_reservation_cancellation_quotes(body: ActionDescribeCapacityReservationCancellationQuotesRequest | ActionDescribeCapacityReservationCancellationQuotesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityReservationCancellationQuotesRequest` | `amazon_ec2/models/action_describe_capacity_reservation_cancellation_quotes_request.py` |
| `ActionDescribeCapacityReservationCancellationQuotesRequestDict` | `amazon_ec2/models/action_describe_capacity_reservation_cancellation_quotes_request.py` |

### client.operations.describe_capacity_reservation_date_change_quotes

- **Route**: `POST /?Action=DescribeCapacityReservationDateChangeQuotes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_reservation_date_change_quotes(body: ActionDescribeCapacityReservationDateChangeQuotesRequest | ActionDescribeCapacityReservationDateChangeQuotesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityReservationDateChangeQuotesRequest` | `amazon_ec2/models/action_describe_capacity_reservation_date_change_quotes_request.py` |
| `ActionDescribeCapacityReservationDateChangeQuotesRequestDict` | `amazon_ec2/models/action_describe_capacity_reservation_date_change_quotes_request.py` |

### client.operations.describe_capacity_reservation_topology

- **Route**: `POST /?Action=DescribeCapacityReservationTopology`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_reservation_topology(body: ActionDescribeCapacityReservationTopologyRequest | ActionDescribeCapacityReservationTopologyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityReservationTopologyRequest` | `amazon_ec2/models/action_describe_capacity_reservation_topology_request.py` |
| `ActionDescribeCapacityReservationTopologyRequestDict` | `amazon_ec2/models/action_describe_capacity_reservation_topology_request.py` |

### client.operations.describe_classic_link_instances

- **Route**: `POST /?Action=DescribeClassicLinkInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_classic_link_instances(body: ActionDescribeClassicLinkInstancesRequest | ActionDescribeClassicLinkInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeClassicLinkInstancesRequest` | `amazon_ec2/models/action_describe_classic_link_instances_request.py` |
| `ActionDescribeClassicLinkInstancesRequestDict` | `amazon_ec2/models/action_describe_classic_link_instances_request.py` |

### client.operations.describe_client_vpn_authorization_rules

- **Route**: `POST /?Action=DescribeClientVpnAuthorizationRules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_client_vpn_authorization_rules(body: ActionDescribeClientVpnAuthorizationRulesRequest | ActionDescribeClientVpnAuthorizationRulesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeClientVpnAuthorizationRulesRequest` | `amazon_ec2/models/action_describe_client_vpn_authorization_rules_request.py` |
| `ActionDescribeClientVpnAuthorizationRulesRequestDict` | `amazon_ec2/models/action_describe_client_vpn_authorization_rules_request.py` |

### client.operations.describe_client_vpn_connections

- **Route**: `POST /?Action=DescribeClientVpnConnections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_client_vpn_connections(body: ActionDescribeClientVpnConnectionsRequest | ActionDescribeClientVpnConnectionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeClientVpnConnectionsRequest` | `amazon_ec2/models/action_describe_client_vpn_connections_request.py` |
| `ActionDescribeClientVpnConnectionsRequestDict` | `amazon_ec2/models/action_describe_client_vpn_connections_request.py` |

### client.operations.describe_conversion_tasks

- **Route**: `POST /?Action=DescribeConversionTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_conversion_tasks(body: ActionDescribeConversionTasksRequest | ActionDescribeConversionTasksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeConversionTasksRequest` | `amazon_ec2/models/action_describe_conversion_tasks_request.py` |
| `ActionDescribeConversionTasksRequestDict` | `amazon_ec2/models/action_describe_conversion_tasks_request.py` |

### client.operations.describe_elastic_gpus

- **Route**: `POST /?Action=DescribeElasticGpus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_elastic_gpus(body: ActionDescribeElasticGpusRequest | ActionDescribeElasticGpusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeElasticGpusRequest` | `amazon_ec2/models/action_describe_elastic_gpus_request.py` |
| `ActionDescribeElasticGpusRequestDict` | `amazon_ec2/models/action_describe_elastic_gpus_request.py` |

### client.operations.describe_export_image_tasks

- **Route**: `POST /?Action=DescribeExportImageTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_export_image_tasks(body: ActionDescribeExportImageTasksRequest | ActionDescribeExportImageTasksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeExportImageTasksRequest` | `amazon_ec2/models/action_describe_export_image_tasks_request.py` |
| `ActionDescribeExportImageTasksRequestDict` | `amazon_ec2/models/action_describe_export_image_tasks_request.py` |

### client.operations.describe_export_tasks

- **Route**: `POST /?Action=DescribeExportTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_export_tasks(body: ActionDescribeExportTasksRequest | ActionDescribeExportTasksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeExportTasksRequest` | `amazon_ec2/models/action_describe_export_tasks_request.py` |
| `ActionDescribeExportTasksRequestDict` | `amazon_ec2/models/action_describe_export_tasks_request.py` |

### client.operations.describe_fast_launch_images

- **Route**: `POST /?Action=DescribeFastLaunchImages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fast_launch_images(body: ActionDescribeFastLaunchImagesRequest | ActionDescribeFastLaunchImagesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeFastLaunchImagesRequest` | `amazon_ec2/models/action_describe_fast_launch_images_request.py` |
| `ActionDescribeFastLaunchImagesRequestDict` | `amazon_ec2/models/action_describe_fast_launch_images_request.py` |

### client.operations.describe_fleet_history

- **Route**: `POST /?Action=DescribeFleetHistory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_history(body: ActionDescribeFleetHistoryRequest | ActionDescribeFleetHistoryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeFleetHistoryRequest` | `amazon_ec2/models/action_describe_fleet_history_request.py` |
| `ActionDescribeFleetHistoryRequestDict` | `amazon_ec2/models/action_describe_fleet_history_request.py` |

### client.operations.describe_fleet_instances

- **Route**: `POST /?Action=DescribeFleetInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_instances(body: ActionDescribeFleetInstancesRequest | ActionDescribeFleetInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeFleetInstancesRequest` | `amazon_ec2/models/action_describe_fleet_instances_request.py` |
| `ActionDescribeFleetInstancesRequestDict` | `amazon_ec2/models/action_describe_fleet_instances_request.py` |

### client.operations.describe_host_reservation_offerings

- **Route**: `POST /?Action=DescribeHostReservationOfferings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_host_reservation_offerings(body: ActionDescribeHostReservationOfferingsRequest | ActionDescribeHostReservationOfferingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeHostReservationOfferingsRequest` | `amazon_ec2/models/action_describe_host_reservation_offerings_request.py` |
| `ActionDescribeHostReservationOfferingsRequestDict` | `amazon_ec2/models/action_describe_host_reservation_offerings_request.py` |

### client.operations.describe_host_reservations

- **Route**: `POST /?Action=DescribeHostReservations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_host_reservations(body: ActionDescribeHostReservationsRequest | ActionDescribeHostReservationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeHostReservationsRequest` | `amazon_ec2/models/action_describe_host_reservations_request.py` |
| `ActionDescribeHostReservationsRequestDict` | `amazon_ec2/models/action_describe_host_reservations_request.py` |

### client.operations.describe_hosts

- **Route**: `POST /?Action=DescribeHosts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_hosts(body: ActionDescribeHostsRequest | ActionDescribeHostsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeHostsRequest` | `amazon_ec2/models/action_describe_hosts_request.py` |
| `ActionDescribeHostsRequestDict` | `amazon_ec2/models/action_describe_hosts_request.py` |

### client.operations.describe_iam_instance_profile_associations

- **Route**: `POST /?Action=DescribeIamInstanceProfileAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_iam_instance_profile_associations(body: ActionDescribeIamInstanceProfileAssociationsRequest | ActionDescribeIamInstanceProfileAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIamInstanceProfileAssociationsRequest` | `amazon_ec2/models/action_describe_iam_instance_profile_associations_request.py` |
| `ActionDescribeIamInstanceProfileAssociationsRequestDict` | `amazon_ec2/models/action_describe_iam_instance_profile_associations_request.py` |

### client.operations.describe_id_format

- **Route**: `POST /?Action=DescribeIdFormat`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_id_format(body: ActionDescribeIdFormatRequest | ActionDescribeIdFormatRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIdFormatRequest` | `amazon_ec2/models/action_describe_id_format_request.py` |
| `ActionDescribeIdFormatRequestDict` | `amazon_ec2/models/action_describe_id_format_request.py` |

### client.operations.describe_identity_id_format

- **Route**: `POST /?Action=DescribeIdentityIdFormat`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_identity_id_format(body: ActionDescribeIdentityIdFormatRequest | ActionDescribeIdentityIdFormatRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIdentityIdFormatRequest` | `amazon_ec2/models/action_describe_identity_id_format_request.py` |
| `ActionDescribeIdentityIdFormatRequestDict` | `amazon_ec2/models/action_describe_identity_id_format_request.py` |

### client.operations.describe_image_references

- **Route**: `POST /?Action=DescribeImageReferences`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_image_references(body: ActionDescribeImageReferencesRequest | ActionDescribeImageReferencesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeImageReferencesRequest` | `amazon_ec2/models/action_describe_image_references_request.py` |
| `ActionDescribeImageReferencesRequestDict` | `amazon_ec2/models/action_describe_image_references_request.py` |

### client.operations.describe_image_usage_report_entries

- **Route**: `POST /?Action=DescribeImageUsageReportEntries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_image_usage_report_entries(body: ActionDescribeImageUsageReportEntriesRequest | ActionDescribeImageUsageReportEntriesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeImageUsageReportEntriesRequest` | `amazon_ec2/models/action_describe_image_usage_report_entries_request.py` |
| `ActionDescribeImageUsageReportEntriesRequestDict` | `amazon_ec2/models/action_describe_image_usage_report_entries_request.py` |

### client.operations.describe_import_image_tasks

- **Route**: `POST /?Action=DescribeImportImageTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_import_image_tasks(body: ActionDescribeImportImageTasksRequest | ActionDescribeImportImageTasksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeImportImageTasksRequest` | `amazon_ec2/models/action_describe_import_image_tasks_request.py` |
| `ActionDescribeImportImageTasksRequestDict` | `amazon_ec2/models/action_describe_import_image_tasks_request.py` |

### client.operations.describe_import_snapshot_tasks

- **Route**: `POST /?Action=DescribeImportSnapshotTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_import_snapshot_tasks(body: ActionDescribeImportSnapshotTasksRequest | ActionDescribeImportSnapshotTasksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeImportSnapshotTasksRequest` | `amazon_ec2/models/action_describe_import_snapshot_tasks_request.py` |
| `ActionDescribeImportSnapshotTasksRequestDict` | `amazon_ec2/models/action_describe_import_snapshot_tasks_request.py` |

### client.operations.describe_instance_credit_specifications

- **Route**: `POST /?Action=DescribeInstanceCreditSpecifications`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_credit_specifications(body: ActionDescribeInstanceCreditSpecificationsRequest | ActionDescribeInstanceCreditSpecificationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceCreditSpecificationsRequest` | `amazon_ec2/models/action_describe_instance_credit_specifications_request.py` |
| `ActionDescribeInstanceCreditSpecificationsRequestDict` | `amazon_ec2/models/action_describe_instance_credit_specifications_request.py` |

### client.operations.describe_instance_image_metadata

- **Route**: `POST /?Action=DescribeInstanceImageMetadata`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_image_metadata(body: ActionDescribeInstanceImageMetadataRequest | ActionDescribeInstanceImageMetadataRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceImageMetadataRequest` | `amazon_ec2/models/action_describe_instance_image_metadata_request.py` |
| `ActionDescribeInstanceImageMetadataRequestDict` | `amazon_ec2/models/action_describe_instance_image_metadata_request.py` |

### client.operations.describe_instance_sql_ha_history_states

- **Route**: `POST /?Action=DescribeInstanceSqlHaHistoryStates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_sql_ha_history_states(body: ActionDescribeInstanceSqlHaHistoryStatesRequest | ActionDescribeInstanceSqlHaHistoryStatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceSqlHaHistoryStatesRequest` | `amazon_ec2/models/action_describe_instance_sql_ha_history_states_request.py` |
| `ActionDescribeInstanceSqlHaHistoryStatesRequestDict` | `amazon_ec2/models/action_describe_instance_sql_ha_history_states_request.py` |

### client.operations.describe_instance_sql_ha_states

- **Route**: `POST /?Action=DescribeInstanceSqlHaStates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_sql_ha_states(body: ActionDescribeInstanceSqlHaStatesRequest | ActionDescribeInstanceSqlHaStatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceSqlHaStatesRequest` | `amazon_ec2/models/action_describe_instance_sql_ha_states_request.py` |
| `ActionDescribeInstanceSqlHaStatesRequestDict` | `amazon_ec2/models/action_describe_instance_sql_ha_states_request.py` |

### client.operations.describe_instance_status2

- **Route**: `POST /?Action=DescribeInstanceStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_status2(body: ActionDescribeInstanceStatusRequest | ActionDescribeInstanceStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceStatusRequest` | `amazon_ec2/models/action_describe_instance_status_request.py` |
| `ActionDescribeInstanceStatusRequestDict` | `amazon_ec2/models/action_describe_instance_status_request.py` |

### client.operations.describe_instance_topology

- **Route**: `POST /?Action=DescribeInstanceTopology`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_topology(body: ActionDescribeInstanceTopologyRequest | ActionDescribeInstanceTopologyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceTopologyRequest` | `amazon_ec2/models/action_describe_instance_topology_request.py` |
| `ActionDescribeInstanceTopologyRequestDict` | `amazon_ec2/models/action_describe_instance_topology_request.py` |

### client.operations.describe_instance_type_offerings

- **Route**: `POST /?Action=DescribeInstanceTypeOfferings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_type_offerings(body: ActionDescribeInstanceTypeOfferingsRequest | ActionDescribeInstanceTypeOfferingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceTypeOfferingsRequest` | `amazon_ec2/models/action_describe_instance_type_offerings_request.py` |
| `ActionDescribeInstanceTypeOfferingsRequestDict` | `amazon_ec2/models/action_describe_instance_type_offerings_request.py` |

### client.operations.describe_instance_types

- **Route**: `POST /?Action=DescribeInstanceTypes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_types(body: ActionDescribeInstanceTypesRequest | ActionDescribeInstanceTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceTypesRequest` | `amazon_ec2/models/action_describe_instance_types_request.py` |
| `ActionDescribeInstanceTypesRequestDict` | `amazon_ec2/models/action_describe_instance_types_request.py` |

### client.operations.describe_ipam_resource_discovery_associations

- **Route**: `POST /?Action=DescribeIpamResourceDiscoveryAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipam_resource_discovery_associations(body: ActionDescribeIpamResourceDiscoveryAssociationsRequest | ActionDescribeIpamResourceDiscoveryAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamResourceDiscoveryAssociationsRequest` | `amazon_ec2/models/action_describe_ipam_resource_discovery_associations_request.py` |
| `ActionDescribeIpamResourceDiscoveryAssociationsRequestDict` | `amazon_ec2/models/action_describe_ipam_resource_discovery_associations_request.py` |

### client.operations.describe_ipv6_pools

- **Route**: `POST /?Action=DescribeIpv6Pools`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipv6_pools(body: ActionDescribeIpv6PoolsRequest | ActionDescribeIpv6PoolsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpv6PoolsRequest` | `amazon_ec2/models/action_describe_ipv6_pools_request.py` |
| `ActionDescribeIpv6PoolsRequestDict` | `amazon_ec2/models/action_describe_ipv6_pools_request.py` |

### client.operations.describe_local_gateways

- **Route**: `POST /?Action=DescribeLocalGateways`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_local_gateways(body: ActionDescribeLocalGatewaysRequest | ActionDescribeLocalGatewaysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeLocalGatewaysRequest` | `amazon_ec2/models/action_describe_local_gateways_request.py` |
| `ActionDescribeLocalGatewaysRequestDict` | `amazon_ec2/models/action_describe_local_gateways_request.py` |

### client.operations.describe_locked_snapshots

- **Route**: `POST /?Action=DescribeLockedSnapshots`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_locked_snapshots(body: ActionDescribeLockedSnapshotsRequest | ActionDescribeLockedSnapshotsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeLockedSnapshotsRequest` | `amazon_ec2/models/action_describe_locked_snapshots_request.py` |
| `ActionDescribeLockedSnapshotsRequestDict` | `amazon_ec2/models/action_describe_locked_snapshots_request.py` |

### client.operations.describe_mac_hosts

- **Route**: `POST /?Action=DescribeMacHosts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_mac_hosts(body: ActionDescribeMacHostsRequest | ActionDescribeMacHostsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeMacHostsRequest` | `amazon_ec2/models/action_describe_mac_hosts_request.py` |
| `ActionDescribeMacHostsRequestDict` | `amazon_ec2/models/action_describe_mac_hosts_request.py` |

### client.operations.describe_mac_modification_tasks

- **Route**: `POST /?Action=DescribeMacModificationTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_mac_modification_tasks(body: ActionDescribeMacModificationTasksRequest | ActionDescribeMacModificationTasksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeMacModificationTasksRequest` | `amazon_ec2/models/action_describe_mac_modification_tasks_request.py` |
| `ActionDescribeMacModificationTasksRequestDict` | `amazon_ec2/models/action_describe_mac_modification_tasks_request.py` |

### client.operations.describe_moving_addresses

- **Route**: `POST /?Action=DescribeMovingAddresses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_moving_addresses(body: ActionDescribeMovingAddressesRequest | ActionDescribeMovingAddressesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeMovingAddressesRequest` | `amazon_ec2/models/action_describe_moving_addresses_request.py` |
| `ActionDescribeMovingAddressesRequestDict` | `amazon_ec2/models/action_describe_moving_addresses_request.py` |

### client.operations.describe_network_insights_access_scope_analyses

- **Route**: `POST /?Action=DescribeNetworkInsightsAccessScopeAnalyses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_network_insights_access_scope_analyses(body: ActionDescribeNetworkInsightsAccessScopeAnalysesRequest | ActionDescribeNetworkInsightsAccessScopeAnalysesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeNetworkInsightsAccessScopeAnalysesRequest` | `amazon_ec2/models/action_describe_network_insights_access_scope_analyses_request.py` |
| `ActionDescribeNetworkInsightsAccessScopeAnalysesRequestDict` | `amazon_ec2/models/action_describe_network_insights_access_scope_analyses_request.py` |

### client.operations.describe_network_insights_analyses

- **Route**: `POST /?Action=DescribeNetworkInsightsAnalyses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_network_insights_analyses(body: ActionDescribeNetworkInsightsAnalysesRequest | ActionDescribeNetworkInsightsAnalysesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeNetworkInsightsAnalysesRequest` | `amazon_ec2/models/action_describe_network_insights_analyses_request.py` |
| `ActionDescribeNetworkInsightsAnalysesRequestDict` | `amazon_ec2/models/action_describe_network_insights_analyses_request.py` |

### client.operations.describe_outpost_lags

- **Route**: `POST /?Action=DescribeOutpostLags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_outpost_lags(body: ActionDescribeOutpostLagsRequest | ActionDescribeOutpostLagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeOutpostLagsRequest` | `amazon_ec2/models/action_describe_outpost_lags_request.py` |
| `ActionDescribeOutpostLagsRequestDict` | `amazon_ec2/models/action_describe_outpost_lags_request.py` |

### client.operations.describe_prefix_lists

- **Route**: `POST /?Action=DescribePrefixLists`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_prefix_lists(body: ActionDescribePrefixListsRequest | ActionDescribePrefixListsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribePrefixListsRequest` | `amazon_ec2/models/action_describe_prefix_lists_request.py` |
| `ActionDescribePrefixListsRequestDict` | `amazon_ec2/models/action_describe_prefix_lists_request.py` |

### client.operations.describe_principal_id_format

- **Route**: `POST /?Action=DescribePrincipalIdFormat`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_principal_id_format(body: ActionDescribePrincipalIdFormatRequest | ActionDescribePrincipalIdFormatRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribePrincipalIdFormatRequest` | `amazon_ec2/models/action_describe_principal_id_format_request.py` |
| `ActionDescribePrincipalIdFormatRequestDict` | `amazon_ec2/models/action_describe_principal_id_format_request.py` |

### client.operations.describe_replace_root_volume_tasks

- **Route**: `POST /?Action=DescribeReplaceRootVolumeTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_replace_root_volume_tasks(body: ActionDescribeReplaceRootVolumeTasksRequest | ActionDescribeReplaceRootVolumeTasksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeReplaceRootVolumeTasksRequest` | `amazon_ec2/models/action_describe_replace_root_volume_tasks_request.py` |
| `ActionDescribeReplaceRootVolumeTasksRequestDict` | `amazon_ec2/models/action_describe_replace_root_volume_tasks_request.py` |

### client.operations.describe_reserved_instances

- **Route**: `POST /?Action=DescribeReservedInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_reserved_instances(body: ActionDescribeReservedInstancesRequest | ActionDescribeReservedInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeReservedInstancesRequest` | `amazon_ec2/models/action_describe_reserved_instances_request.py` |
| `ActionDescribeReservedInstancesRequestDict` | `amazon_ec2/models/action_describe_reserved_instances_request.py` |

### client.operations.describe_reserved_instances_modifications

- **Route**: `POST /?Action=DescribeReservedInstancesModifications`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_reserved_instances_modifications(body: ActionDescribeReservedInstancesModificationsRequest | ActionDescribeReservedInstancesModificationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeReservedInstancesModificationsRequest` | `amazon_ec2/models/action_describe_reserved_instances_modifications_request.py` |
| `ActionDescribeReservedInstancesModificationsRequestDict` | `amazon_ec2/models/action_describe_reserved_instances_modifications_request.py` |

### client.operations.describe_reserved_instances_offerings

- **Route**: `POST /?Action=DescribeReservedInstancesOfferings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_reserved_instances_offerings(body: ActionDescribeReservedInstancesOfferingsRequest | ActionDescribeReservedInstancesOfferingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeReservedInstancesOfferingsRequest` | `amazon_ec2/models/action_describe_reserved_instances_offerings_request.py` |
| `ActionDescribeReservedInstancesOfferingsRequestDict` | `amazon_ec2/models/action_describe_reserved_instances_offerings_request.py` |

### client.operations.describe_scheduled_instance_availability

- **Route**: `POST /?Action=DescribeScheduledInstanceAvailability`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_scheduled_instance_availability(body: ActionDescribeScheduledInstanceAvailabilityRequest | ActionDescribeScheduledInstanceAvailabilityRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeScheduledInstanceAvailabilityRequest` | `amazon_ec2/models/action_describe_scheduled_instance_availability_request.py` |
| `ActionDescribeScheduledInstanceAvailabilityRequestDict` | `amazon_ec2/models/action_describe_scheduled_instance_availability_request.py` |

### client.operations.describe_scheduled_instances

- **Route**: `POST /?Action=DescribeScheduledInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_scheduled_instances(body: ActionDescribeScheduledInstancesRequest | ActionDescribeScheduledInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeScheduledInstancesRequest` | `amazon_ec2/models/action_describe_scheduled_instances_request.py` |
| `ActionDescribeScheduledInstancesRequestDict` | `amazon_ec2/models/action_describe_scheduled_instances_request.py` |

### client.operations.describe_secondary_interfaces

- **Route**: `POST /?Action=DescribeSecondaryInterfaces`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_secondary_interfaces(body: ActionDescribeSecondaryInterfacesRequest | ActionDescribeSecondaryInterfacesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSecondaryInterfacesRequest` | `amazon_ec2/models/action_describe_secondary_interfaces_request.py` |
| `ActionDescribeSecondaryInterfacesRequestDict` | `amazon_ec2/models/action_describe_secondary_interfaces_request.py` |

### client.operations.describe_security_group_references

- **Route**: `POST /?Action=DescribeSecurityGroupReferences`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_security_group_references(body: ActionDescribeSecurityGroupReferencesRequest | ActionDescribeSecurityGroupReferencesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSecurityGroupReferencesRequest` | `amazon_ec2/models/action_describe_security_group_references_request.py` |
| `ActionDescribeSecurityGroupReferencesRequestDict` | `amazon_ec2/models/action_describe_security_group_references_request.py` |

### client.operations.describe_security_group_rules

- **Route**: `POST /?Action=DescribeSecurityGroupRules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_security_group_rules(body: ActionDescribeSecurityGroupRulesRequest | ActionDescribeSecurityGroupRulesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSecurityGroupRulesRequest` | `amazon_ec2/models/action_describe_security_group_rules_request.py` |
| `ActionDescribeSecurityGroupRulesRequestDict` | `amazon_ec2/models/action_describe_security_group_rules_request.py` |

### client.operations.describe_security_group_vpc_associations

- **Route**: `POST /?Action=DescribeSecurityGroupVpcAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_security_group_vpc_associations(body: ActionDescribeSecurityGroupVpcAssociationsRequest | ActionDescribeSecurityGroupVpcAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSecurityGroupVpcAssociationsRequest` | `amazon_ec2/models/action_describe_security_group_vpc_associations_request.py` |
| `ActionDescribeSecurityGroupVpcAssociationsRequestDict` | `amazon_ec2/models/action_describe_security_group_vpc_associations_request.py` |

### client.operations.describe_service_link_virtual_interfaces

- **Route**: `POST /?Action=DescribeServiceLinkVirtualInterfaces`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_service_link_virtual_interfaces(body: ActionDescribeServiceLinkVirtualInterfacesRequest | ActionDescribeServiceLinkVirtualInterfacesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeServiceLinkVirtualInterfacesRequest` | `amazon_ec2/models/action_describe_service_link_virtual_interfaces_request.py` |
| `ActionDescribeServiceLinkVirtualInterfacesRequestDict` | `amazon_ec2/models/action_describe_service_link_virtual_interfaces_request.py` |

### client.operations.describe_snapshot_tier_status

- **Route**: `POST /?Action=DescribeSnapshotTierStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_snapshot_tier_status(body: ActionDescribeSnapshotTierStatusRequest | ActionDescribeSnapshotTierStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSnapshotTierStatusRequest` | `amazon_ec2/models/action_describe_snapshot_tier_status_request.py` |
| `ActionDescribeSnapshotTierStatusRequestDict` | `amazon_ec2/models/action_describe_snapshot_tier_status_request.py` |

### client.operations.describe_spot_fleet_instances

- **Route**: `POST /?Action=DescribeSpotFleetInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_spot_fleet_instances(body: ActionDescribeSpotFleetInstancesRequest | ActionDescribeSpotFleetInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSpotFleetInstancesRequest` | `amazon_ec2/models/action_describe_spot_fleet_instances_request.py` |
| `ActionDescribeSpotFleetInstancesRequestDict` | `amazon_ec2/models/action_describe_spot_fleet_instances_request.py` |

### client.operations.describe_spot_fleet_request_history

- **Route**: `POST /?Action=DescribeSpotFleetRequestHistory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_spot_fleet_request_history(body: ActionDescribeSpotFleetRequestHistoryRequest | ActionDescribeSpotFleetRequestHistoryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSpotFleetRequestHistoryRequest` | `amazon_ec2/models/action_describe_spot_fleet_request_history_request.py` |
| `ActionDescribeSpotFleetRequestHistoryRequestDict` | `amazon_ec2/models/action_describe_spot_fleet_request_history_request.py` |

### client.operations.describe_spot_price_history

- **Route**: `POST /?Action=DescribeSpotPriceHistory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_spot_price_history(body: ActionDescribeSpotPriceHistoryRequest | ActionDescribeSpotPriceHistoryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSpotPriceHistoryRequest` | `amazon_ec2/models/action_describe_spot_price_history_request.py` |
| `ActionDescribeSpotPriceHistoryRequestDict` | `amazon_ec2/models/action_describe_spot_price_history_request.py` |

### client.operations.describe_stale_security_groups

- **Route**: `POST /?Action=DescribeStaleSecurityGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_stale_security_groups(body: ActionDescribeStaleSecurityGroupsRequest | ActionDescribeStaleSecurityGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeStaleSecurityGroupsRequest` | `amazon_ec2/models/action_describe_stale_security_groups_request.py` |
| `ActionDescribeStaleSecurityGroupsRequestDict` | `amazon_ec2/models/action_describe_stale_security_groups_request.py` |

### client.operations.describe_store_image_tasks

- **Route**: `POST /?Action=DescribeStoreImageTasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_store_image_tasks(body: ActionDescribeStoreImageTasksRequest | ActionDescribeStoreImageTasksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeStoreImageTasksRequest` | `amazon_ec2/models/action_describe_store_image_tasks_request.py` |
| `ActionDescribeStoreImageTasksRequestDict` | `amazon_ec2/models/action_describe_store_image_tasks_request.py` |

### client.operations.describe_transit_gateway_attachments

- **Route**: `POST /?Action=DescribeTransitGatewayAttachments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_transit_gateway_attachments(body: ActionDescribeTransitGatewayAttachmentsRequest | ActionDescribeTransitGatewayAttachmentsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTransitGatewayAttachmentsRequest` | `amazon_ec2/models/action_describe_transit_gateway_attachments_request.py` |
| `ActionDescribeTransitGatewayAttachmentsRequestDict` | `amazon_ec2/models/action_describe_transit_gateway_attachments_request.py` |

### client.operations.describe_trunk_interface_associations

- **Route**: `POST /?Action=DescribeTrunkInterfaceAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_trunk_interface_associations(body: ActionDescribeTrunkInterfaceAssociationsRequest | ActionDescribeTrunkInterfaceAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTrunkInterfaceAssociationsRequest` | `amazon_ec2/models/action_describe_trunk_interface_associations_request.py` |
| `ActionDescribeTrunkInterfaceAssociationsRequestDict` | `amazon_ec2/models/action_describe_trunk_interface_associations_request.py` |

### client.operations.describe_verified_access_instance_logging_configurations

- **Route**: `POST /?Action=DescribeVerifiedAccessInstanceLoggingConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_verified_access_instance_logging_configurations(body: ActionDescribeVerifiedAccessInstanceLoggingConfigurationsRequest | ActionDescribeVerifiedAccessInstanceLoggingConfigurationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVerifiedAccessInstanceLoggingConfigurationsRequest` | `amazon_ec2/models/action_describe_verified_access_instance_logging_configurations_request.py` |
| `ActionDescribeVerifiedAccessInstanceLoggingConfigurationsRequestDict` | `amazon_ec2/models/action_describe_verified_access_instance_logging_configurations_request.py` |

### client.operations.describe_volume_attribute

- **Route**: `POST /?Action=DescribeVolumeAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_volume_attribute(body: ActionDescribeVolumeAttributeRequest | ActionDescribeVolumeAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVolumeAttributeRequest` | `amazon_ec2/models/action_describe_volume_attribute_request.py` |
| `ActionDescribeVolumeAttributeRequestDict` | `amazon_ec2/models/action_describe_volume_attribute_request.py` |

### client.operations.describe_volume_status

- **Route**: `POST /?Action=DescribeVolumeStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_volume_status(body: ActionDescribeVolumeStatusRequest | ActionDescribeVolumeStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVolumeStatusRequest` | `amazon_ec2/models/action_describe_volume_status_request.py` |
| `ActionDescribeVolumeStatusRequestDict` | `amazon_ec2/models/action_describe_volume_status_request.py` |

### client.operations.describe_volumes_modifications

- **Route**: `POST /?Action=DescribeVolumesModifications`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_volumes_modifications(body: ActionDescribeVolumesModificationsRequest | ActionDescribeVolumesModificationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVolumesModificationsRequest` | `amazon_ec2/models/action_describe_volumes_modifications_request.py` |
| `ActionDescribeVolumesModificationsRequestDict` | `amazon_ec2/models/action_describe_volumes_modifications_request.py` |

### client.operations.describe_vpc_attribute

- **Route**: `POST /?Action=DescribeVpcAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_attribute(body: ActionDescribeVpcAttributeRequest | ActionDescribeVpcAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcAttributeRequest` | `amazon_ec2/models/action_describe_vpc_attribute_request.py` |
| `ActionDescribeVpcAttributeRequestDict` | `amazon_ec2/models/action_describe_vpc_attribute_request.py` |

### client.operations.describe_vpc_block_public_access_options

- **Route**: `POST /?Action=DescribeVpcBlockPublicAccessOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_block_public_access_options(body: ActionDescribeVpcBlockPublicAccessOptionsRequest | ActionDescribeVpcBlockPublicAccessOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcBlockPublicAccessOptionsRequest` | `amazon_ec2/models/action_describe_vpc_block_public_access_options_request.py` |
| `ActionDescribeVpcBlockPublicAccessOptionsRequestDict` | `amazon_ec2/models/action_describe_vpc_block_public_access_options_request.py` |

### client.operations.describe_vpc_endpoint_associations

- **Route**: `POST /?Action=DescribeVpcEndpointAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_endpoint_associations(body: ActionDescribeVpcEndpointAssociationsRequest | ActionDescribeVpcEndpointAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcEndpointAssociationsRequest` | `amazon_ec2/models/action_describe_vpc_endpoint_associations_request.py` |
| `ActionDescribeVpcEndpointAssociationsRequestDict` | `amazon_ec2/models/action_describe_vpc_endpoint_associations_request.py` |

### client.operations.describe_vpc_endpoint_service_permissions

- **Route**: `POST /?Action=DescribeVpcEndpointServicePermissions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_endpoint_service_permissions(body: ActionDescribeVpcEndpointServicePermissionsRequest | ActionDescribeVpcEndpointServicePermissionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcEndpointServicePermissionsRequest` | `amazon_ec2/models/action_describe_vpc_endpoint_service_permissions_request.py` |
| `ActionDescribeVpcEndpointServicePermissionsRequestDict` | `amazon_ec2/models/action_describe_vpc_endpoint_service_permissions_request.py` |

### client.operations.describe_vpc_endpoint_services

- **Route**: `POST /?Action=DescribeVpcEndpointServices`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_endpoint_services(body: ActionDescribeVpcEndpointServicesRequest | ActionDescribeVpcEndpointServicesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcEndpointServicesRequest` | `amazon_ec2/models/action_describe_vpc_endpoint_services_request.py` |
| `ActionDescribeVpcEndpointServicesRequestDict` | `amazon_ec2/models/action_describe_vpc_endpoint_services_request.py` |

### client.operations.detach_classic_link_vpc

- **Route**: `POST /?Action=DetachClassicLinkVpc`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_classic_link_vpc(body: ActionDetachClassicLinkVpcRequest | ActionDetachClassicLinkVpcRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDetachClassicLinkVpcRequest` | `amazon_ec2/models/action_detach_classic_link_vpc_request.py` |
| `ActionDetachClassicLinkVpcRequestDict` | `amazon_ec2/models/action_detach_classic_link_vpc_request.py` |

### client.operations.detach_image_watermark

- **Route**: `POST /?Action=DetachImageWatermark`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_image_watermark(body: ActionDetachImageWatermarkRequest | ActionDetachImageWatermarkRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDetachImageWatermarkRequest` | `amazon_ec2/models/action_detach_image_watermark_request.py` |
| `ActionDetachImageWatermarkRequestDict` | `amazon_ec2/models/action_detach_image_watermark_request.py` |

### client.operations.disable_application_status_check_suppression

- **Route**: `POST /?Action=DisableApplicationStatusCheckSuppression`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_application_status_check_suppression(body: ActionDisableApplicationStatusCheckSuppressionRequest | ActionDisableApplicationStatusCheckSuppressionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableApplicationStatusCheckSuppressionRequest` | `amazon_ec2/models/action_disable_application_status_check_suppression_request.py` |
| `ActionDisableApplicationStatusCheckSuppressionRequestDict` | `amazon_ec2/models/action_disable_application_status_check_suppression_request.py` |

### client.operations.disable_capacity_manager

- **Route**: `POST /?Action=DisableCapacityManager`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_capacity_manager(body: ActionDisableCapacityManagerRequest | ActionDisableCapacityManagerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableCapacityManagerRequest` | `amazon_ec2/models/action_disable_capacity_manager_request.py` |
| `ActionDisableCapacityManagerRequestDict` | `amazon_ec2/models/action_disable_capacity_manager_request.py` |

### client.operations.disable_fast_launch

- **Route**: `POST /?Action=DisableFastLaunch`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_fast_launch(body: ActionDisableFastLaunchRequest | ActionDisableFastLaunchRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableFastLaunchRequest` | `amazon_ec2/models/action_disable_fast_launch_request.py` |
| `ActionDisableFastLaunchRequestDict` | `amazon_ec2/models/action_disable_fast_launch_request.py` |

### client.operations.disable_image_block_public_access

- **Route**: `POST /?Action=DisableImageBlockPublicAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_image_block_public_access(body: ActionDisableImageBlockPublicAccessRequest | ActionDisableImageBlockPublicAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableImageBlockPublicAccessRequest` | `amazon_ec2/models/action_disable_image_block_public_access_request.py` |
| `ActionDisableImageBlockPublicAccessRequestDict` | `amazon_ec2/models/action_disable_image_block_public_access_request.py` |

### client.operations.disable_image_deprecation

- **Route**: `POST /?Action=DisableImageDeprecation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_image_deprecation(body: ActionDisableImageDeprecationRequest | ActionDisableImageDeprecationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableImageDeprecationRequest` | `amazon_ec2/models/action_disable_image_deprecation_request.py` |
| `ActionDisableImageDeprecationRequestDict` | `amazon_ec2/models/action_disable_image_deprecation_request.py` |

### client.operations.disable_image_deregistration_protection

- **Route**: `POST /?Action=DisableImageDeregistrationProtection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_image_deregistration_protection(body: ActionDisableImageDeregistrationProtectionRequest | ActionDisableImageDeregistrationProtectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableImageDeregistrationProtectionRequest` | `amazon_ec2/models/action_disable_image_deregistration_protection_request.py` |
| `ActionDisableImageDeregistrationProtectionRequestDict` | `amazon_ec2/models/action_disable_image_deregistration_protection_request.py` |

### client.operations.disable_instance_sql_ha_standby_detections

- **Route**: `POST /?Action=DisableInstanceSqlHaStandbyDetections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_instance_sql_ha_standby_detections(body: ActionDisableInstanceSqlHaStandbyDetectionsRequest | ActionDisableInstanceSqlHaStandbyDetectionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableInstanceSqlHaStandbyDetectionsRequest` | `amazon_ec2/models/action_disable_instance_sql_ha_standby_detections_request.py` |
| `ActionDisableInstanceSqlHaStandbyDetectionsRequestDict` | `amazon_ec2/models/action_disable_instance_sql_ha_standby_detections_request.py` |

### client.operations.disable_ipam_organization_admin_account

- **Route**: `POST /?Action=DisableIpamOrganizationAdminAccount`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_ipam_organization_admin_account(body: ActionDisableIpamOrganizationAdminAccountRequest | ActionDisableIpamOrganizationAdminAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableIpamOrganizationAdminAccountRequest` | `amazon_ec2/models/action_disable_ipam_organization_admin_account_request.py` |
| `ActionDisableIpamOrganizationAdminAccountRequestDict` | `amazon_ec2/models/action_disable_ipam_organization_admin_account_request.py` |

### client.operations.disable_serial_console_access

- **Route**: `POST /?Action=DisableSerialConsoleAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_serial_console_access(body: ActionDisableSerialConsoleAccessRequest | ActionDisableSerialConsoleAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableSerialConsoleAccessRequest` | `amazon_ec2/models/action_disable_serial_console_access_request.py` |
| `ActionDisableSerialConsoleAccessRequestDict` | `amazon_ec2/models/action_disable_serial_console_access_request.py` |

### client.operations.disable_snapshot_block_public_access

- **Route**: `POST /?Action=DisableSnapshotBlockPublicAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_snapshot_block_public_access(body: ActionDisableSnapshotBlockPublicAccessRequest | ActionDisableSnapshotBlockPublicAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableSnapshotBlockPublicAccessRequest` | `amazon_ec2/models/action_disable_snapshot_block_public_access_request.py` |
| `ActionDisableSnapshotBlockPublicAccessRequestDict` | `amazon_ec2/models/action_disable_snapshot_block_public_access_request.py` |

### client.operations.disable_vgw_route_propagation

- **Route**: `POST /?Action=DisableVgwRoutePropagation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_vgw_route_propagation(body: ActionDisableVgwRoutePropagationRequest | ActionDisableVgwRoutePropagationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableVgwRoutePropagationRequest` | `amazon_ec2/models/action_disable_vgw_route_propagation_request.py` |
| `ActionDisableVgwRoutePropagationRequestDict` | `amazon_ec2/models/action_disable_vgw_route_propagation_request.py` |

### client.operations.disassociate_address

- **Route**: `POST /?Action=DisassociateAddress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_address(body: ActionDisassociateAddressRequest | ActionDisassociateAddressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateAddressRequest` | `amazon_ec2/models/action_disassociate_address_request.py` |
| `ActionDisassociateAddressRequestDict` | `amazon_ec2/models/action_disassociate_address_request.py` |

### client.operations.disassociate_capacity_reservation_billing_owner

- **Route**: `POST /?Action=DisassociateCapacityReservationBillingOwner`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_capacity_reservation_billing_owner(body: ActionDisassociateCapacityReservationBillingOwnerRequest | ActionDisassociateCapacityReservationBillingOwnerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateCapacityReservationBillingOwnerRequest` | `amazon_ec2/models/action_disassociate_capacity_reservation_billing_owner_request.py` |
| `ActionDisassociateCapacityReservationBillingOwnerRequestDict` | `amazon_ec2/models/action_disassociate_capacity_reservation_billing_owner_request.py` |

### client.operations.disassociate_enclave_certificate_iam_role

- **Route**: `POST /?Action=DisassociateEnclaveCertificateIamRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_enclave_certificate_iam_role(body: ActionDisassociateEnclaveCertificateIamRoleRequest | ActionDisassociateEnclaveCertificateIamRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateEnclaveCertificateIamRoleRequest` | `amazon_ec2/models/action_disassociate_enclave_certificate_iam_role_request.py` |
| `ActionDisassociateEnclaveCertificateIamRoleRequestDict` | `amazon_ec2/models/action_disassociate_enclave_certificate_iam_role_request.py` |

### client.operations.disassociate_iam_instance_profile

- **Route**: `POST /?Action=DisassociateIamInstanceProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_iam_instance_profile(body: ActionDisassociateIamInstanceProfileRequest | ActionDisassociateIamInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateIamInstanceProfileRequest` | `amazon_ec2/models/action_disassociate_iam_instance_profile_request.py` |
| `ActionDisassociateIamInstanceProfileRequestDict` | `amazon_ec2/models/action_disassociate_iam_instance_profile_request.py` |

### client.operations.disassociate_nat_gateway_address

- **Route**: `POST /?Action=DisassociateNatGatewayAddress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_nat_gateway_address(body: ActionDisassociateNatGatewayAddressRequest | ActionDisassociateNatGatewayAddressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateNatGatewayAddressRequest` | `amazon_ec2/models/action_disassociate_nat_gateway_address_request.py` |
| `ActionDisassociateNatGatewayAddressRequestDict` | `amazon_ec2/models/action_disassociate_nat_gateway_address_request.py` |

### client.operations.disassociate_security_group_vpc

- **Route**: `POST /?Action=DisassociateSecurityGroupVpc`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_security_group_vpc(body: ActionDisassociateSecurityGroupVpcRequest | ActionDisassociateSecurityGroupVpcRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateSecurityGroupVpcRequest` | `amazon_ec2/models/action_disassociate_security_group_vpc_request.py` |
| `ActionDisassociateSecurityGroupVpcRequestDict` | `amazon_ec2/models/action_disassociate_security_group_vpc_request.py` |

### client.operations.disassociate_subnet_cidr_block

- **Route**: `POST /?Action=DisassociateSubnetCidrBlock`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_subnet_cidr_block(body: ActionDisassociateSubnetCidrBlockRequest | ActionDisassociateSubnetCidrBlockRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateSubnetCidrBlockRequest` | `amazon_ec2/models/action_disassociate_subnet_cidr_block_request.py` |
| `ActionDisassociateSubnetCidrBlockRequestDict` | `amazon_ec2/models/action_disassociate_subnet_cidr_block_request.py` |

### client.operations.disassociate_trunk_interface

- **Route**: `POST /?Action=DisassociateTrunkInterface`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_trunk_interface(body: ActionDisassociateTrunkInterfaceRequest | ActionDisassociateTrunkInterfaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateTrunkInterfaceRequest` | `amazon_ec2/models/action_disassociate_trunk_interface_request.py` |
| `ActionDisassociateTrunkInterfaceRequestDict` | `amazon_ec2/models/action_disassociate_trunk_interface_request.py` |

### client.operations.disassociate_vpc_cidr_block

- **Route**: `POST /?Action=DisassociateVpcCidrBlock`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_vpc_cidr_block(body: ActionDisassociateVpcCidrBlockRequest | ActionDisassociateVpcCidrBlockRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateVpcCidrBlockRequest` | `amazon_ec2/models/action_disassociate_vpc_cidr_block_request.py` |
| `ActionDisassociateVpcCidrBlockRequestDict` | `amazon_ec2/models/action_disassociate_vpc_cidr_block_request.py` |

### client.operations.enable_application_status_check_suppression

- **Route**: `POST /?Action=EnableApplicationStatusCheckSuppression`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_application_status_check_suppression(body: ActionEnableApplicationStatusCheckSuppressionRequest | ActionEnableApplicationStatusCheckSuppressionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableApplicationStatusCheckSuppressionRequest` | `amazon_ec2/models/action_enable_application_status_check_suppression_request.py` |
| `ActionEnableApplicationStatusCheckSuppressionRequestDict` | `amazon_ec2/models/action_enable_application_status_check_suppression_request.py` |

### client.operations.enable_capacity_manager

- **Route**: `POST /?Action=EnableCapacityManager`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_capacity_manager(body: ActionEnableCapacityManagerRequest | ActionEnableCapacityManagerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableCapacityManagerRequest` | `amazon_ec2/models/action_enable_capacity_manager_request.py` |
| `ActionEnableCapacityManagerRequestDict` | `amazon_ec2/models/action_enable_capacity_manager_request.py` |

### client.operations.enable_fast_launch

- **Route**: `POST /?Action=EnableFastLaunch`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_fast_launch(body: ActionEnableFastLaunchRequest | ActionEnableFastLaunchRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableFastLaunchRequest` | `amazon_ec2/models/action_enable_fast_launch_request.py` |
| `ActionEnableFastLaunchRequestDict` | `amazon_ec2/models/action_enable_fast_launch_request.py` |

### client.operations.enable_image_block_public_access

- **Route**: `POST /?Action=EnableImageBlockPublicAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_image_block_public_access(body: ActionEnableImageBlockPublicAccessRequest | ActionEnableImageBlockPublicAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableImageBlockPublicAccessRequest` | `amazon_ec2/models/action_enable_image_block_public_access_request.py` |
| `ActionEnableImageBlockPublicAccessRequestDict` | `amazon_ec2/models/action_enable_image_block_public_access_request.py` |

### client.operations.enable_image_deprecation

- **Route**: `POST /?Action=EnableImageDeprecation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_image_deprecation(body: ActionEnableImageDeprecationRequest | ActionEnableImageDeprecationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableImageDeprecationRequest` | `amazon_ec2/models/action_enable_image_deprecation_request.py` |
| `ActionEnableImageDeprecationRequestDict` | `amazon_ec2/models/action_enable_image_deprecation_request.py` |

### client.operations.enable_image_deregistration_protection

- **Route**: `POST /?Action=EnableImageDeregistrationProtection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_image_deregistration_protection(body: ActionEnableImageDeregistrationProtectionRequest | ActionEnableImageDeregistrationProtectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableImageDeregistrationProtectionRequest` | `amazon_ec2/models/action_enable_image_deregistration_protection_request.py` |
| `ActionEnableImageDeregistrationProtectionRequestDict` | `amazon_ec2/models/action_enable_image_deregistration_protection_request.py` |

### client.operations.enable_instance_sql_ha_standby_detections

- **Route**: `POST /?Action=EnableInstanceSqlHaStandbyDetections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_instance_sql_ha_standby_detections(body: ActionEnableInstanceSqlHaStandbyDetectionsRequest | ActionEnableInstanceSqlHaStandbyDetectionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableInstanceSqlHaStandbyDetectionsRequest` | `amazon_ec2/models/action_enable_instance_sql_ha_standby_detections_request.py` |
| `ActionEnableInstanceSqlHaStandbyDetectionsRequestDict` | `amazon_ec2/models/action_enable_instance_sql_ha_standby_detections_request.py` |

### client.operations.enable_ipam_organization_admin_account

- **Route**: `POST /?Action=EnableIpamOrganizationAdminAccount`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_ipam_organization_admin_account(body: ActionEnableIpamOrganizationAdminAccountRequest | ActionEnableIpamOrganizationAdminAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableIpamOrganizationAdminAccountRequest` | `amazon_ec2/models/action_enable_ipam_organization_admin_account_request.py` |
| `ActionEnableIpamOrganizationAdminAccountRequestDict` | `amazon_ec2/models/action_enable_ipam_organization_admin_account_request.py` |

### client.operations.enable_reachability_analyzer_organization_sharing

- **Route**: `POST /?Action=EnableReachabilityAnalyzerOrganizationSharing`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_reachability_analyzer_organization_sharing(body: ActionEnableReachabilityAnalyzerOrganizationSharingRequest | ActionEnableReachabilityAnalyzerOrganizationSharingRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableReachabilityAnalyzerOrganizationSharingRequest` | `amazon_ec2/models/action_enable_reachability_analyzer_organization_sharing_request.py` |
| `ActionEnableReachabilityAnalyzerOrganizationSharingRequestDict` | `amazon_ec2/models/action_enable_reachability_analyzer_organization_sharing_request.py` |

### client.operations.enable_serial_console_access

- **Route**: `POST /?Action=EnableSerialConsoleAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_serial_console_access(body: ActionEnableSerialConsoleAccessRequest | ActionEnableSerialConsoleAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableSerialConsoleAccessRequest` | `amazon_ec2/models/action_enable_serial_console_access_request.py` |
| `ActionEnableSerialConsoleAccessRequestDict` | `amazon_ec2/models/action_enable_serial_console_access_request.py` |

### client.operations.enable_snapshot_block_public_access

- **Route**: `POST /?Action=EnableSnapshotBlockPublicAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_snapshot_block_public_access(body: ActionEnableSnapshotBlockPublicAccessRequest | ActionEnableSnapshotBlockPublicAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableSnapshotBlockPublicAccessRequest` | `amazon_ec2/models/action_enable_snapshot_block_public_access_request.py` |
| `ActionEnableSnapshotBlockPublicAccessRequestDict` | `amazon_ec2/models/action_enable_snapshot_block_public_access_request.py` |

### client.operations.enable_vgw_route_propagation

- **Route**: `POST /?Action=EnableVgwRoutePropagation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_vgw_route_propagation(body: ActionEnableVgwRoutePropagationRequest | ActionEnableVgwRoutePropagationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableVgwRoutePropagationRequest` | `amazon_ec2/models/action_enable_vgw_route_propagation_request.py` |
| `ActionEnableVgwRoutePropagationRequestDict` | `amazon_ec2/models/action_enable_vgw_route_propagation_request.py` |

### client.operations.enable_volume_io

- **Route**: `POST /?Action=EnableVolumeIO`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_volume_io(body: ActionEnableVolumeIoRequest | ActionEnableVolumeIoRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableVolumeIoRequest` | `amazon_ec2/models/action_enable_volume_io_request.py` |
| `ActionEnableVolumeIoRequestDict` | `amazon_ec2/models/action_enable_volume_io_request.py` |

### client.operations.export_client_vpn_client_certificate_revocation_list

- **Route**: `POST /?Action=ExportClientVpnClientCertificateRevocationList`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def export_client_vpn_client_certificate_revocation_list(body: ActionExportClientVpnClientCertificateRevocationListRequest | ActionExportClientVpnClientCertificateRevocationListRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionExportClientVpnClientCertificateRevocationListRequest` | `amazon_ec2/models/action_export_client_vpn_client_certificate_revocation_list_request.py` |
| `ActionExportClientVpnClientCertificateRevocationListRequestDict` | `amazon_ec2/models/action_export_client_vpn_client_certificate_revocation_list_request.py` |

### client.operations.export_client_vpn_client_configuration

- **Route**: `POST /?Action=ExportClientVpnClientConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def export_client_vpn_client_configuration(body: ActionExportClientVpnClientConfigurationRequest | ActionExportClientVpnClientConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionExportClientVpnClientConfigurationRequest` | `amazon_ec2/models/action_export_client_vpn_client_configuration_request.py` |
| `ActionExportClientVpnClientConfigurationRequestDict` | `amazon_ec2/models/action_export_client_vpn_client_configuration_request.py` |

### client.operations.export_verified_access_instance_client_configuration

- **Route**: `POST /?Action=ExportVerifiedAccessInstanceClientConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def export_verified_access_instance_client_configuration(body: ActionExportVerifiedAccessInstanceClientConfigurationRequest | ActionExportVerifiedAccessInstanceClientConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionExportVerifiedAccessInstanceClientConfigurationRequest` | `amazon_ec2/models/action_export_verified_access_instance_client_configuration_request.py` |
| `ActionExportVerifiedAccessInstanceClientConfigurationRequestDict` | `amazon_ec2/models/action_export_verified_access_instance_client_configuration_request.py` |

### client.operations.get_active_vpn_tunnel_status

- **Route**: `POST /?Action=GetActiveVpnTunnelStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_active_vpn_tunnel_status(body: ActionGetActiveVpnTunnelStatusRequest | ActionGetActiveVpnTunnelStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetActiveVpnTunnelStatusRequest` | `amazon_ec2/models/action_get_active_vpn_tunnel_status_request.py` |
| `ActionGetActiveVpnTunnelStatusRequestDict` | `amazon_ec2/models/action_get_active_vpn_tunnel_status_request.py` |

### client.operations.get_associated_enclave_certificate_iam_roles

- **Route**: `POST /?Action=GetAssociatedEnclaveCertificateIamRoles`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_associated_enclave_certificate_iam_roles(body: ActionGetAssociatedEnclaveCertificateIamRolesRequest | ActionGetAssociatedEnclaveCertificateIamRolesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetAssociatedEnclaveCertificateIamRolesRequest` | `amazon_ec2/models/action_get_associated_enclave_certificate_iam_roles_request.py` |
| `ActionGetAssociatedEnclaveCertificateIamRolesRequestDict` | `amazon_ec2/models/action_get_associated_enclave_certificate_iam_roles_request.py` |

### client.operations.get_associated_ipv6_pool_cidrs

- **Route**: `POST /?Action=GetAssociatedIpv6PoolCidrs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_associated_ipv6_pool_cidrs(body: ActionGetAssociatedIpv6PoolCidrsRequest | ActionGetAssociatedIpv6PoolCidrsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetAssociatedIpv6PoolCidrsRequest` | `amazon_ec2/models/action_get_associated_ipv6_pool_cidrs_request.py` |
| `ActionGetAssociatedIpv6PoolCidrsRequestDict` | `amazon_ec2/models/action_get_associated_ipv6_pool_cidrs_request.py` |

### client.operations.get_aws_network_performance_data

- **Route**: `POST /?Action=GetAwsNetworkPerformanceData`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_aws_network_performance_data(body: ActionGetAwsNetworkPerformanceDataRequest | ActionGetAwsNetworkPerformanceDataRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetAwsNetworkPerformanceDataRequest` | `amazon_ec2/models/action_get_aws_network_performance_data_request.py` |
| `ActionGetAwsNetworkPerformanceDataRequestDict` | `amazon_ec2/models/action_get_aws_network_performance_data_request.py` |

### client.operations.get_capacity_manager_attributes

- **Route**: `POST /?Action=GetCapacityManagerAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_capacity_manager_attributes(body: ActionGetCapacityManagerAttributesRequest | ActionGetCapacityManagerAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetCapacityManagerAttributesRequest` | `amazon_ec2/models/action_get_capacity_manager_attributes_request.py` |
| `ActionGetCapacityManagerAttributesRequestDict` | `amazon_ec2/models/action_get_capacity_manager_attributes_request.py` |

### client.operations.get_capacity_manager_metric_data

- **Route**: `POST /?Action=GetCapacityManagerMetricData`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_capacity_manager_metric_data(body: ActionGetCapacityManagerMetricDataRequest | ActionGetCapacityManagerMetricDataRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetCapacityManagerMetricDataRequest` | `amazon_ec2/models/action_get_capacity_manager_metric_data_request.py` |
| `ActionGetCapacityManagerMetricDataRequestDict` | `amazon_ec2/models/action_get_capacity_manager_metric_data_request.py` |

### client.operations.get_capacity_manager_metric_dimensions

- **Route**: `POST /?Action=GetCapacityManagerMetricDimensions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_capacity_manager_metric_dimensions(body: ActionGetCapacityManagerMetricDimensionsRequest | ActionGetCapacityManagerMetricDimensionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetCapacityManagerMetricDimensionsRequest` | `amazon_ec2/models/action_get_capacity_manager_metric_dimensions_request.py` |
| `ActionGetCapacityManagerMetricDimensionsRequestDict` | `amazon_ec2/models/action_get_capacity_manager_metric_dimensions_request.py` |

### client.operations.get_capacity_manager_monitored_tag_keys

- **Route**: `POST /?Action=GetCapacityManagerMonitoredTagKeys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_capacity_manager_monitored_tag_keys(body: ActionGetCapacityManagerMonitoredTagKeysRequest | ActionGetCapacityManagerMonitoredTagKeysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetCapacityManagerMonitoredTagKeysRequest` | `amazon_ec2/models/action_get_capacity_manager_monitored_tag_keys_request.py` |
| `ActionGetCapacityManagerMonitoredTagKeysRequestDict` | `amazon_ec2/models/action_get_capacity_manager_monitored_tag_keys_request.py` |

### client.operations.get_capacity_manager_supportability_scores

- **Route**: `POST /?Action=GetCapacityManagerSupportabilityScores`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_capacity_manager_supportability_scores(body: ActionGetCapacityManagerSupportabilityScoresRequest | ActionGetCapacityManagerSupportabilityScoresRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetCapacityManagerSupportabilityScoresRequest` | `amazon_ec2/models/action_get_capacity_manager_supportability_scores_request.py` |
| `ActionGetCapacityManagerSupportabilityScoresRequestDict` | `amazon_ec2/models/action_get_capacity_manager_supportability_scores_request.py` |

### client.operations.get_capacity_reservation_usage

- **Route**: `POST /?Action=GetCapacityReservationUsage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_capacity_reservation_usage(body: ActionGetCapacityReservationUsageRequest | ActionGetCapacityReservationUsageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetCapacityReservationUsageRequest` | `amazon_ec2/models/action_get_capacity_reservation_usage_request.py` |
| `ActionGetCapacityReservationUsageRequestDict` | `amazon_ec2/models/action_get_capacity_reservation_usage_request.py` |

### client.operations.get_coip_pool_usage

- **Route**: `POST /?Action=GetCoipPoolUsage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_coip_pool_usage(body: ActionGetCoipPoolUsageRequest | ActionGetCoipPoolUsageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetCoipPoolUsageRequest` | `amazon_ec2/models/action_get_coip_pool_usage_request.py` |
| `ActionGetCoipPoolUsageRequestDict` | `amazon_ec2/models/action_get_coip_pool_usage_request.py` |

### client.operations.get_console_output

- **Route**: `POST /?Action=GetConsoleOutput`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_console_output(body: ActionGetConsoleOutputRequest | ActionGetConsoleOutputRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetConsoleOutputRequest` | `amazon_ec2/models/action_get_console_output_request.py` |
| `ActionGetConsoleOutputRequestDict` | `amazon_ec2/models/action_get_console_output_request.py` |

### client.operations.get_console_screenshot

- **Route**: `POST /?Action=GetConsoleScreenshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_console_screenshot(body: ActionGetConsoleScreenshotRequest | ActionGetConsoleScreenshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetConsoleScreenshotRequest` | `amazon_ec2/models/action_get_console_screenshot_request.py` |
| `ActionGetConsoleScreenshotRequestDict` | `amazon_ec2/models/action_get_console_screenshot_request.py` |

### client.operations.get_declarative_policies_report_summary

- **Route**: `POST /?Action=GetDeclarativePoliciesReportSummary`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_declarative_policies_report_summary(body: ActionGetDeclarativePoliciesReportSummaryRequest | ActionGetDeclarativePoliciesReportSummaryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetDeclarativePoliciesReportSummaryRequest` | `amazon_ec2/models/action_get_declarative_policies_report_summary_request.py` |
| `ActionGetDeclarativePoliciesReportSummaryRequestDict` | `amazon_ec2/models/action_get_declarative_policies_report_summary_request.py` |

### client.operations.get_default_credit_specification

- **Route**: `POST /?Action=GetDefaultCreditSpecification`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_default_credit_specification(body: ActionGetDefaultCreditSpecificationRequest | ActionGetDefaultCreditSpecificationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetDefaultCreditSpecificationRequest` | `amazon_ec2/models/action_get_default_credit_specification_request.py` |
| `ActionGetDefaultCreditSpecificationRequestDict` | `amazon_ec2/models/action_get_default_credit_specification_request.py` |

### client.operations.get_enabled_ipam_policy

- **Route**: `POST /?Action=GetEnabledIpamPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_enabled_ipam_policy(body: ActionGetEnabledIpamPolicyRequest | ActionGetEnabledIpamPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetEnabledIpamPolicyRequest` | `amazon_ec2/models/action_get_enabled_ipam_policy_request.py` |
| `ActionGetEnabledIpamPolicyRequestDict` | `amazon_ec2/models/action_get_enabled_ipam_policy_request.py` |

### client.operations.get_flow_logs_integration_template

- **Route**: `POST /?Action=GetFlowLogsIntegrationTemplate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_flow_logs_integration_template(body: ActionGetFlowLogsIntegrationTemplateRequest | ActionGetFlowLogsIntegrationTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetFlowLogsIntegrationTemplateRequest` | `amazon_ec2/models/action_get_flow_logs_integration_template_request.py` |
| `ActionGetFlowLogsIntegrationTemplateRequestDict` | `amazon_ec2/models/action_get_flow_logs_integration_template_request.py` |

### client.operations.get_groups_for_capacity_reservation

- **Route**: `POST /?Action=GetGroupsForCapacityReservation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_groups_for_capacity_reservation(body: ActionGetGroupsForCapacityReservationRequest | ActionGetGroupsForCapacityReservationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetGroupsForCapacityReservationRequest` | `amazon_ec2/models/action_get_groups_for_capacity_reservation_request.py` |
| `ActionGetGroupsForCapacityReservationRequestDict` | `amazon_ec2/models/action_get_groups_for_capacity_reservation_request.py` |

### client.operations.get_host_reservation_purchase_preview

- **Route**: `POST /?Action=GetHostReservationPurchasePreview`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_host_reservation_purchase_preview(body: ActionGetHostReservationPurchasePreviewRequest | ActionGetHostReservationPurchasePreviewRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetHostReservationPurchasePreviewRequest` | `amazon_ec2/models/action_get_host_reservation_purchase_preview_request.py` |
| `ActionGetHostReservationPurchasePreviewRequestDict` | `amazon_ec2/models/action_get_host_reservation_purchase_preview_request.py` |

### client.operations.get_image_ancestry

- **Route**: `POST /?Action=GetImageAncestry`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_image_ancestry(body: ActionGetImageAncestryRequest | ActionGetImageAncestryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetImageAncestryRequest` | `amazon_ec2/models/action_get_image_ancestry_request.py` |
| `ActionGetImageAncestryRequestDict` | `amazon_ec2/models/action_get_image_ancestry_request.py` |

### client.operations.get_image_block_public_access_state

- **Route**: `POST /?Action=GetImageBlockPublicAccessState`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_image_block_public_access_state(body: ActionGetImageBlockPublicAccessStateRequest | ActionGetImageBlockPublicAccessStateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetImageBlockPublicAccessStateRequest` | `amazon_ec2/models/action_get_image_block_public_access_state_request.py` |
| `ActionGetImageBlockPublicAccessStateRequestDict` | `amazon_ec2/models/action_get_image_block_public_access_state_request.py` |

### client.operations.get_image_findings

- **Route**: `POST /?Action=GetImageFindings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_image_findings(body: ActionGetImageFindingsRequest | ActionGetImageFindingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetImageFindingsRequest` | `amazon_ec2/models/action_get_image_findings_request.py` |
| `ActionGetImageFindingsRequestDict` | `amazon_ec2/models/action_get_image_findings_request.py` |

### client.operations.get_instance_metadata_defaults

- **Route**: `POST /?Action=GetInstanceMetadataDefaults`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_instance_metadata_defaults(body: ActionGetInstanceMetadataDefaultsRequest | ActionGetInstanceMetadataDefaultsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetInstanceMetadataDefaultsRequest` | `amazon_ec2/models/action_get_instance_metadata_defaults_request.py` |
| `ActionGetInstanceMetadataDefaultsRequestDict` | `amazon_ec2/models/action_get_instance_metadata_defaults_request.py` |

### client.operations.get_instance_tpm_ek_pub

- **Route**: `POST /?Action=GetInstanceTpmEkPub`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_instance_tpm_ek_pub(body: ActionGetInstanceTpmEkPubRequest | ActionGetInstanceTpmEkPubRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetInstanceTpmEkPubRequest` | `amazon_ec2/models/action_get_instance_tpm_ek_pub_request.py` |
| `ActionGetInstanceTpmEkPubRequestDict` | `amazon_ec2/models/action_get_instance_tpm_ek_pub_request.py` |

### client.operations.get_instance_types_from_instance_requirements

- **Route**: `POST /?Action=GetInstanceTypesFromInstanceRequirements`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_instance_types_from_instance_requirements(body: ActionGetInstanceTypesFromInstanceRequirementsRequest | ActionGetInstanceTypesFromInstanceRequirementsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetInstanceTypesFromInstanceRequirementsRequest` | `amazon_ec2/models/action_get_instance_types_from_instance_requirements_request.py` |
| `ActionGetInstanceTypesFromInstanceRequirementsRequestDict` | `amazon_ec2/models/action_get_instance_types_from_instance_requirements_request.py` |

### client.operations.get_instance_uefi_data

- **Route**: `POST /?Action=GetInstanceUefiData`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_instance_uefi_data(body: ActionGetInstanceUefiDataRequest | ActionGetInstanceUefiDataRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetInstanceUefiDataRequest` | `amazon_ec2/models/action_get_instance_uefi_data_request.py` |
| `ActionGetInstanceUefiDataRequestDict` | `amazon_ec2/models/action_get_instance_uefi_data_request.py` |

### client.operations.get_ipam_address_history

- **Route**: `POST /?Action=GetIpamAddressHistory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_address_history(body: ActionGetIpamAddressHistoryRequest | ActionGetIpamAddressHistoryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamAddressHistoryRequest` | `amazon_ec2/models/action_get_ipam_address_history_request.py` |
| `ActionGetIpamAddressHistoryRequestDict` | `amazon_ec2/models/action_get_ipam_address_history_request.py` |

### client.operations.get_ipam_discovered_accounts

- **Route**: `POST /?Action=GetIpamDiscoveredAccounts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_discovered_accounts(body: ActionGetIpamDiscoveredAccountsRequest | ActionGetIpamDiscoveredAccountsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamDiscoveredAccountsRequest` | `amazon_ec2/models/action_get_ipam_discovered_accounts_request.py` |
| `ActionGetIpamDiscoveredAccountsRequestDict` | `amazon_ec2/models/action_get_ipam_discovered_accounts_request.py` |

### client.operations.get_ipam_discovered_public_addresses

- **Route**: `POST /?Action=GetIpamDiscoveredPublicAddresses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_discovered_public_addresses(body: ActionGetIpamDiscoveredPublicAddressesRequest | ActionGetIpamDiscoveredPublicAddressesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamDiscoveredPublicAddressesRequest` | `amazon_ec2/models/action_get_ipam_discovered_public_addresses_request.py` |
| `ActionGetIpamDiscoveredPublicAddressesRequestDict` | `amazon_ec2/models/action_get_ipam_discovered_public_addresses_request.py` |

### client.operations.get_ipam_discovered_resource_cidrs

- **Route**: `POST /?Action=GetIpamDiscoveredResourceCidrs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_discovered_resource_cidrs(body: ActionGetIpamDiscoveredResourceCidrsRequest | ActionGetIpamDiscoveredResourceCidrsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamDiscoveredResourceCidrsRequest` | `amazon_ec2/models/action_get_ipam_discovered_resource_cidrs_request.py` |
| `ActionGetIpamDiscoveredResourceCidrsRequestDict` | `amazon_ec2/models/action_get_ipam_discovered_resource_cidrs_request.py` |

### client.operations.get_ipam_discovered_routes

- **Route**: `POST /?Action=GetIpamDiscoveredRoutes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_discovered_routes(body: ActionGetIpamDiscoveredRoutesRequest | ActionGetIpamDiscoveredRoutesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamDiscoveredRoutesRequest` | `amazon_ec2/models/action_get_ipam_discovered_routes_request.py` |
| `ActionGetIpamDiscoveredRoutesRequestDict` | `amazon_ec2/models/action_get_ipam_discovered_routes_request.py` |

### client.operations.get_ipam_internet_registry_association_asns

- **Route**: `POST /?Action=GetIpamInternetRegistryAssociationAsns`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_internet_registry_association_asns(body: ActionGetIpamInternetRegistryAssociationAsnsRequest | ActionGetIpamInternetRegistryAssociationAsnsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamInternetRegistryAssociationAsnsRequest` | `amazon_ec2/models/action_get_ipam_internet_registry_association_asns_request.py` |
| `ActionGetIpamInternetRegistryAssociationAsnsRequestDict` | `amazon_ec2/models/action_get_ipam_internet_registry_association_asns_request.py` |

### client.operations.get_ipam_internet_registry_association_cidrs

- **Route**: `POST /?Action=GetIpamInternetRegistryAssociationCidrs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_internet_registry_association_cidrs(body: ActionGetIpamInternetRegistryAssociationCidrsRequest | ActionGetIpamInternetRegistryAssociationCidrsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamInternetRegistryAssociationCidrsRequest` | `amazon_ec2/models/action_get_ipam_internet_registry_association_cidrs_request.py` |
| `ActionGetIpamInternetRegistryAssociationCidrsRequestDict` | `amazon_ec2/models/action_get_ipam_internet_registry_association_cidrs_request.py` |

### client.operations.get_ipam_policy_allocation_rules

- **Route**: `POST /?Action=GetIpamPolicyAllocationRules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_policy_allocation_rules(body: ActionGetIpamPolicyAllocationRulesRequest | ActionGetIpamPolicyAllocationRulesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamPolicyAllocationRulesRequest` | `amazon_ec2/models/action_get_ipam_policy_allocation_rules_request.py` |
| `ActionGetIpamPolicyAllocationRulesRequestDict` | `amazon_ec2/models/action_get_ipam_policy_allocation_rules_request.py` |

### client.operations.get_ipam_policy_organization_targets

- **Route**: `POST /?Action=GetIpamPolicyOrganizationTargets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_policy_organization_targets(body: ActionGetIpamPolicyOrganizationTargetsRequest | ActionGetIpamPolicyOrganizationTargetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamPolicyOrganizationTargetsRequest` | `amazon_ec2/models/action_get_ipam_policy_organization_targets_request.py` |
| `ActionGetIpamPolicyOrganizationTargetsRequestDict` | `amazon_ec2/models/action_get_ipam_policy_organization_targets_request.py` |

### client.operations.get_ipam_pool_cidrs

- **Route**: `POST /?Action=GetIpamPoolCidrs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_pool_cidrs(body: ActionGetIpamPoolCidrsRequest | ActionGetIpamPoolCidrsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamPoolCidrsRequest` | `amazon_ec2/models/action_get_ipam_pool_cidrs_request.py` |
| `ActionGetIpamPoolCidrsRequestDict` | `amazon_ec2/models/action_get_ipam_pool_cidrs_request.py` |

### client.operations.get_ipam_prefix_list_resolver_rules

- **Route**: `POST /?Action=GetIpamPrefixListResolverRules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_prefix_list_resolver_rules(body: ActionGetIpamPrefixListResolverRulesRequest | ActionGetIpamPrefixListResolverRulesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamPrefixListResolverRulesRequest` | `amazon_ec2/models/action_get_ipam_prefix_list_resolver_rules_request.py` |
| `ActionGetIpamPrefixListResolverRulesRequestDict` | `amazon_ec2/models/action_get_ipam_prefix_list_resolver_rules_request.py` |

### client.operations.get_ipam_prefix_list_resolver_version_entries

- **Route**: `POST /?Action=GetIpamPrefixListResolverVersionEntries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_prefix_list_resolver_version_entries(body: ActionGetIpamPrefixListResolverVersionEntriesRequest | ActionGetIpamPrefixListResolverVersionEntriesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamPrefixListResolverVersionEntriesRequest` | `amazon_ec2/models/action_get_ipam_prefix_list_resolver_version_entries_request.py` |
| `ActionGetIpamPrefixListResolverVersionEntriesRequestDict` | `amazon_ec2/models/action_get_ipam_prefix_list_resolver_version_entries_request.py` |

### client.operations.get_ipam_prefix_list_resolver_versions

- **Route**: `POST /?Action=GetIpamPrefixListResolverVersions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_prefix_list_resolver_versions(body: ActionGetIpamPrefixListResolverVersionsRequest | ActionGetIpamPrefixListResolverVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamPrefixListResolverVersionsRequest` | `amazon_ec2/models/action_get_ipam_prefix_list_resolver_versions_request.py` |
| `ActionGetIpamPrefixListResolverVersionsRequestDict` | `amazon_ec2/models/action_get_ipam_prefix_list_resolver_versions_request.py` |

### client.operations.get_ipam_resource_cidrs

- **Route**: `POST /?Action=GetIpamResourceCidrs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_resource_cidrs(body: ActionGetIpamResourceCidrsRequest | ActionGetIpamResourceCidrsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamResourceCidrsRequest` | `amazon_ec2/models/action_get_ipam_resource_cidrs_request.py` |
| `ActionGetIpamResourceCidrsRequestDict` | `amazon_ec2/models/action_get_ipam_resource_cidrs_request.py` |

### client.operations.get_ipam_route_origin_authorizations

- **Route**: `POST /?Action=GetIpamRouteOriginAuthorizations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_route_origin_authorizations(body: ActionGetIpamRouteOriginAuthorizationsRequest | ActionGetIpamRouteOriginAuthorizationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamRouteOriginAuthorizationsRequest` | `amazon_ec2/models/action_get_ipam_route_origin_authorizations_request.py` |
| `ActionGetIpamRouteOriginAuthorizationsRequestDict` | `amazon_ec2/models/action_get_ipam_route_origin_authorizations_request.py` |

### client.operations.get_ipam_route_protection_findings

- **Route**: `POST /?Action=GetIpamRouteProtectionFindings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_route_protection_findings(body: ActionGetIpamRouteProtectionFindingsRequest | ActionGetIpamRouteProtectionFindingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamRouteProtectionFindingsRequest` | `amazon_ec2/models/action_get_ipam_route_protection_findings_request.py` |
| `ActionGetIpamRouteProtectionFindingsRequestDict` | `amazon_ec2/models/action_get_ipam_route_protection_findings_request.py` |

### client.operations.get_ipam_routing_policy_registration_deltas

- **Route**: `POST /?Action=GetIpamRoutingPolicyRegistrationDeltas`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_routing_policy_registration_deltas(body: ActionGetIpamRoutingPolicyRegistrationDeltasRequest | ActionGetIpamRoutingPolicyRegistrationDeltasRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamRoutingPolicyRegistrationDeltasRequest` | `amazon_ec2/models/action_get_ipam_routing_policy_registration_deltas_request.py` |
| `ActionGetIpamRoutingPolicyRegistrationDeltasRequestDict` | `amazon_ec2/models/action_get_ipam_routing_policy_registration_deltas_request.py` |

### client.operations.get_launch_template_data

- **Route**: `POST /?Action=GetLaunchTemplateData`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_launch_template_data(body: ActionGetLaunchTemplateDataRequest | ActionGetLaunchTemplateDataRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetLaunchTemplateDataRequest` | `amazon_ec2/models/action_get_launch_template_data_request.py` |
| `ActionGetLaunchTemplateDataRequestDict` | `amazon_ec2/models/action_get_launch_template_data_request.py` |

### client.operations.get_managed_prefix_list_associations

- **Route**: `POST /?Action=GetManagedPrefixListAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_managed_prefix_list_associations(body: ActionGetManagedPrefixListAssociationsRequest | ActionGetManagedPrefixListAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetManagedPrefixListAssociationsRequest` | `amazon_ec2/models/action_get_managed_prefix_list_associations_request.py` |
| `ActionGetManagedPrefixListAssociationsRequestDict` | `amazon_ec2/models/action_get_managed_prefix_list_associations_request.py` |

### client.operations.get_managed_prefix_list_entries

- **Route**: `POST /?Action=GetManagedPrefixListEntries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_managed_prefix_list_entries(body: ActionGetManagedPrefixListEntriesRequest | ActionGetManagedPrefixListEntriesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetManagedPrefixListEntriesRequest` | `amazon_ec2/models/action_get_managed_prefix_list_entries_request.py` |
| `ActionGetManagedPrefixListEntriesRequestDict` | `amazon_ec2/models/action_get_managed_prefix_list_entries_request.py` |

### client.operations.get_managed_resource_visibility

- **Route**: `POST /?Action=GetManagedResourceVisibility`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_managed_resource_visibility(body: ActionGetManagedResourceVisibilityRequest | ActionGetManagedResourceVisibilityRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetManagedResourceVisibilityRequest` | `amazon_ec2/models/action_get_managed_resource_visibility_request.py` |
| `ActionGetManagedResourceVisibilityRequestDict` | `amazon_ec2/models/action_get_managed_resource_visibility_request.py` |

### client.operations.get_network_insights_access_scope_analysis_findings

- **Route**: `POST /?Action=GetNetworkInsightsAccessScopeAnalysisFindings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_network_insights_access_scope_analysis_findings(body: ActionGetNetworkInsightsAccessScopeAnalysisFindingsRequest | ActionGetNetworkInsightsAccessScopeAnalysisFindingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetNetworkInsightsAccessScopeAnalysisFindingsRequest` | `amazon_ec2/models/action_get_network_insights_access_scope_analysis_findings_request.py` |
| `ActionGetNetworkInsightsAccessScopeAnalysisFindingsRequestDict` | `amazon_ec2/models/action_get_network_insights_access_scope_analysis_findings_request.py` |

### client.operations.get_network_insights_access_scope_content

- **Route**: `POST /?Action=GetNetworkInsightsAccessScopeContent`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_network_insights_access_scope_content(body: ActionGetNetworkInsightsAccessScopeContentRequest | ActionGetNetworkInsightsAccessScopeContentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetNetworkInsightsAccessScopeContentRequest` | `amazon_ec2/models/action_get_network_insights_access_scope_content_request.py` |
| `ActionGetNetworkInsightsAccessScopeContentRequestDict` | `amazon_ec2/models/action_get_network_insights_access_scope_content_request.py` |

### client.operations.get_password_data

- **Route**: `POST /?Action=GetPasswordData`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_password_data(body: ActionGetPasswordDataRequest | ActionGetPasswordDataRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetPasswordDataRequest` | `amazon_ec2/models/action_get_password_data_request.py` |
| `ActionGetPasswordDataRequestDict` | `amazon_ec2/models/action_get_password_data_request.py` |

### client.operations.get_reserved_instances_exchange_quote

- **Route**: `POST /?Action=GetReservedInstancesExchangeQuote`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_reserved_instances_exchange_quote(body: ActionGetReservedInstancesExchangeQuoteRequest | ActionGetReservedInstancesExchangeQuoteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetReservedInstancesExchangeQuoteRequest` | `amazon_ec2/models/action_get_reserved_instances_exchange_quote_request.py` |
| `ActionGetReservedInstancesExchangeQuoteRequestDict` | `amazon_ec2/models/action_get_reserved_instances_exchange_quote_request.py` |

### client.operations.get_route_server_associations

- **Route**: `POST /?Action=GetRouteServerAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_route_server_associations(body: ActionGetRouteServerAssociationsRequest | ActionGetRouteServerAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetRouteServerAssociationsRequest` | `amazon_ec2/models/action_get_route_server_associations_request.py` |
| `ActionGetRouteServerAssociationsRequestDict` | `amazon_ec2/models/action_get_route_server_associations_request.py` |

### client.operations.get_route_server_routing_database

- **Route**: `POST /?Action=GetRouteServerRoutingDatabase`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_route_server_routing_database(body: ActionGetRouteServerRoutingDatabaseRequest | ActionGetRouteServerRoutingDatabaseRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetRouteServerRoutingDatabaseRequest` | `amazon_ec2/models/action_get_route_server_routing_database_request.py` |
| `ActionGetRouteServerRoutingDatabaseRequestDict` | `amazon_ec2/models/action_get_route_server_routing_database_request.py` |

### client.operations.get_serial_console_access_status

- **Route**: `POST /?Action=GetSerialConsoleAccessStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_serial_console_access_status(body: ActionGetSerialConsoleAccessStatusRequest | ActionGetSerialConsoleAccessStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetSerialConsoleAccessStatusRequest` | `amazon_ec2/models/action_get_serial_console_access_status_request.py` |
| `ActionGetSerialConsoleAccessStatusRequestDict` | `amazon_ec2/models/action_get_serial_console_access_status_request.py` |

### client.operations.get_snapshot_block_public_access_state

- **Route**: `POST /?Action=GetSnapshotBlockPublicAccessState`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_snapshot_block_public_access_state(body: ActionGetSnapshotBlockPublicAccessStateRequest | ActionGetSnapshotBlockPublicAccessStateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetSnapshotBlockPublicAccessStateRequest` | `amazon_ec2/models/action_get_snapshot_block_public_access_state_request.py` |
| `ActionGetSnapshotBlockPublicAccessStateRequestDict` | `amazon_ec2/models/action_get_snapshot_block_public_access_state_request.py` |

### client.operations.get_spot_placement_scores

- **Route**: `POST /?Action=GetSpotPlacementScores`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_spot_placement_scores(body: ActionGetSpotPlacementScoresRequest | ActionGetSpotPlacementScoresRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetSpotPlacementScoresRequest` | `amazon_ec2/models/action_get_spot_placement_scores_request.py` |
| `ActionGetSpotPlacementScoresRequestDict` | `amazon_ec2/models/action_get_spot_placement_scores_request.py` |

### client.operations.get_transit_gateway_attachment_nat_configuration

- **Route**: `POST /?Action=GetTransitGatewayAttachmentNatConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_transit_gateway_attachment_nat_configuration(body: ActionGetTransitGatewayAttachmentNatConfigurationRequest | ActionGetTransitGatewayAttachmentNatConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetTransitGatewayAttachmentNatConfigurationRequest` | `amazon_ec2/models/action_get_transit_gateway_attachment_nat_configuration_request.py` |
| `ActionGetTransitGatewayAttachmentNatConfigurationRequestDict` | `amazon_ec2/models/action_get_transit_gateway_attachment_nat_configuration_request.py` |

### client.operations.get_transit_gateway_attachment_propagations

- **Route**: `POST /?Action=GetTransitGatewayAttachmentPropagations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_transit_gateway_attachment_propagations(body: ActionGetTransitGatewayAttachmentPropagationsRequest | ActionGetTransitGatewayAttachmentPropagationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetTransitGatewayAttachmentPropagationsRequest` | `amazon_ec2/models/action_get_transit_gateway_attachment_propagations_request.py` |
| `ActionGetTransitGatewayAttachmentPropagationsRequestDict` | `amazon_ec2/models/action_get_transit_gateway_attachment_propagations_request.py` |

### client.operations.get_transit_gateway_policy_table_associations

- **Route**: `POST /?Action=GetTransitGatewayPolicyTableAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_transit_gateway_policy_table_associations(body: ActionGetTransitGatewayPolicyTableAssociationsRequest | ActionGetTransitGatewayPolicyTableAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetTransitGatewayPolicyTableAssociationsRequest` | `amazon_ec2/models/action_get_transit_gateway_policy_table_associations_request.py` |
| `ActionGetTransitGatewayPolicyTableAssociationsRequestDict` | `amazon_ec2/models/action_get_transit_gateway_policy_table_associations_request.py` |

### client.operations.get_transit_gateway_route_table_associations

- **Route**: `POST /?Action=GetTransitGatewayRouteTableAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_transit_gateway_route_table_associations(body: ActionGetTransitGatewayRouteTableAssociationsRequest | ActionGetTransitGatewayRouteTableAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetTransitGatewayRouteTableAssociationsRequest` | `amazon_ec2/models/action_get_transit_gateway_route_table_associations_request.py` |
| `ActionGetTransitGatewayRouteTableAssociationsRequestDict` | `amazon_ec2/models/action_get_transit_gateway_route_table_associations_request.py` |

### client.operations.get_verified_access_endpoint_policy

- **Route**: `POST /?Action=GetVerifiedAccessEndpointPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_verified_access_endpoint_policy(body: ActionGetVerifiedAccessEndpointPolicyRequest | ActionGetVerifiedAccessEndpointPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetVerifiedAccessEndpointPolicyRequest` | `amazon_ec2/models/action_get_verified_access_endpoint_policy_request.py` |
| `ActionGetVerifiedAccessEndpointPolicyRequestDict` | `amazon_ec2/models/action_get_verified_access_endpoint_policy_request.py` |

### client.operations.get_verified_access_endpoint_targets

- **Route**: `POST /?Action=GetVerifiedAccessEndpointTargets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_verified_access_endpoint_targets(body: ActionGetVerifiedAccessEndpointTargetsRequest | ActionGetVerifiedAccessEndpointTargetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetVerifiedAccessEndpointTargetsRequest` | `amazon_ec2/models/action_get_verified_access_endpoint_targets_request.py` |
| `ActionGetVerifiedAccessEndpointTargetsRequestDict` | `amazon_ec2/models/action_get_verified_access_endpoint_targets_request.py` |

### client.operations.get_verified_access_group_policy

- **Route**: `POST /?Action=GetVerifiedAccessGroupPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_verified_access_group_policy(body: ActionGetVerifiedAccessGroupPolicyRequest | ActionGetVerifiedAccessGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetVerifiedAccessGroupPolicyRequest` | `amazon_ec2/models/action_get_verified_access_group_policy_request.py` |
| `ActionGetVerifiedAccessGroupPolicyRequestDict` | `amazon_ec2/models/action_get_verified_access_group_policy_request.py` |

### client.operations.get_vpc_resources_blocking_encryption_enforcement

- **Route**: `POST /?Action=GetVpcResourcesBlockingEncryptionEnforcement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_vpc_resources_blocking_encryption_enforcement(body: ActionGetVpcResourcesBlockingEncryptionEnforcementRequest | ActionGetVpcResourcesBlockingEncryptionEnforcementRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetVpcResourcesBlockingEncryptionEnforcementRequest` | `amazon_ec2/models/action_get_vpc_resources_blocking_encryption_enforcement_request.py` |
| `ActionGetVpcResourcesBlockingEncryptionEnforcementRequestDict` | `amazon_ec2/models/action_get_vpc_resources_blocking_encryption_enforcement_request.py` |

### client.operations.get_vpn_connection_device_sample_configuration

- **Route**: `POST /?Action=GetVpnConnectionDeviceSampleConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_vpn_connection_device_sample_configuration(body: ActionGetVpnConnectionDeviceSampleConfigurationRequest | ActionGetVpnConnectionDeviceSampleConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetVpnConnectionDeviceSampleConfigurationRequest` | `amazon_ec2/models/action_get_vpn_connection_device_sample_configuration_request.py` |
| `ActionGetVpnConnectionDeviceSampleConfigurationRequestDict` | `amazon_ec2/models/action_get_vpn_connection_device_sample_configuration_request.py` |

### client.operations.get_vpn_connection_device_types

- **Route**: `POST /?Action=GetVpnConnectionDeviceTypes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_vpn_connection_device_types(body: ActionGetVpnConnectionDeviceTypesRequest | ActionGetVpnConnectionDeviceTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetVpnConnectionDeviceTypesRequest` | `amazon_ec2/models/action_get_vpn_connection_device_types_request.py` |
| `ActionGetVpnConnectionDeviceTypesRequestDict` | `amazon_ec2/models/action_get_vpn_connection_device_types_request.py` |

### client.operations.get_vpn_tunnel_replacement_status

- **Route**: `POST /?Action=GetVpnTunnelReplacementStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_vpn_tunnel_replacement_status(body: ActionGetVpnTunnelReplacementStatusRequest | ActionGetVpnTunnelReplacementStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetVpnTunnelReplacementStatusRequest` | `amazon_ec2/models/action_get_vpn_tunnel_replacement_status_request.py` |
| `ActionGetVpnTunnelReplacementStatusRequestDict` | `amazon_ec2/models/action_get_vpn_tunnel_replacement_status_request.py` |

### client.operations.import_client_vpn_client_certificate_revocation_list

- **Route**: `POST /?Action=ImportClientVpnClientCertificateRevocationList`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_client_vpn_client_certificate_revocation_list(body: ActionImportClientVpnClientCertificateRevocationListRequest | ActionImportClientVpnClientCertificateRevocationListRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionImportClientVpnClientCertificateRevocationListRequest` | `amazon_ec2/models/action_import_client_vpn_client_certificate_revocation_list_request.py` |
| `ActionImportClientVpnClientCertificateRevocationListRequestDict` | `amazon_ec2/models/action_import_client_vpn_client_certificate_revocation_list_request.py` |

### client.operations.lock_snapshot

- **Route**: `POST /?Action=LockSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def lock_snapshot(body: ActionLockSnapshotRequest | ActionLockSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionLockSnapshotRequest` | `amazon_ec2/models/action_lock_snapshot_request.py` |
| `ActionLockSnapshotRequestDict` | `amazon_ec2/models/action_lock_snapshot_request.py` |

### client.operations.modify_account_vpc_encryption_control

- **Route**: `POST /?Action=ModifyAccountVpcEncryptionControl`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_account_vpc_encryption_control(body: ActionModifyAccountVpcEncryptionControlRequest | ActionModifyAccountVpcEncryptionControlRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyAccountVpcEncryptionControlRequest` | `amazon_ec2/models/action_modify_account_vpc_encryption_control_request.py` |
| `ActionModifyAccountVpcEncryptionControlRequestDict` | `amazon_ec2/models/action_modify_account_vpc_encryption_control_request.py` |

### client.operations.modify_address_attribute

- **Route**: `POST /?Action=ModifyAddressAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_address_attribute(body: ActionModifyAddressAttributeRequest | ActionModifyAddressAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyAddressAttributeRequest` | `amazon_ec2/models/action_modify_address_attribute_request.py` |
| `ActionModifyAddressAttributeRequestDict` | `amazon_ec2/models/action_modify_address_attribute_request.py` |

### client.operations.modify_availability_zone_group

- **Route**: `POST /?Action=ModifyAvailabilityZoneGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_availability_zone_group(body: ActionModifyAvailabilityZoneGroupRequest | ActionModifyAvailabilityZoneGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyAvailabilityZoneGroupRequest` | `amazon_ec2/models/action_modify_availability_zone_group_request.py` |
| `ActionModifyAvailabilityZoneGroupRequestDict` | `amazon_ec2/models/action_modify_availability_zone_group_request.py` |

### client.operations.modify_default_credit_specification

- **Route**: `POST /?Action=ModifyDefaultCreditSpecification`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_default_credit_specification(body: ActionModifyDefaultCreditSpecificationRequest | ActionModifyDefaultCreditSpecificationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyDefaultCreditSpecificationRequest` | `amazon_ec2/models/action_modify_default_credit_specification_request.py` |
| `ActionModifyDefaultCreditSpecificationRequestDict` | `amazon_ec2/models/action_modify_default_credit_specification_request.py` |

### client.operations.modify_hosts

- **Route**: `POST /?Action=ModifyHosts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_hosts(body: ActionModifyHostsRequest | ActionModifyHostsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyHostsRequest` | `amazon_ec2/models/action_modify_hosts_request.py` |
| `ActionModifyHostsRequestDict` | `amazon_ec2/models/action_modify_hosts_request.py` |

### client.operations.modify_id_format

- **Route**: `POST /?Action=ModifyIdFormat`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_id_format(body: ActionModifyIdFormatRequest | ActionModifyIdFormatRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIdFormatRequest` | `amazon_ec2/models/action_modify_id_format_request.py` |
| `ActionModifyIdFormatRequestDict` | `amazon_ec2/models/action_modify_id_format_request.py` |

### client.operations.modify_identity_id_format

- **Route**: `POST /?Action=ModifyIdentityIdFormat`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_identity_id_format(body: ActionModifyIdentityIdFormatRequest | ActionModifyIdentityIdFormatRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIdentityIdFormatRequest` | `amazon_ec2/models/action_modify_identity_id_format_request.py` |
| `ActionModifyIdentityIdFormatRequestDict` | `amazon_ec2/models/action_modify_identity_id_format_request.py` |

### client.operations.modify_instance_capacity_reservation_attributes

- **Route**: `POST /?Action=ModifyInstanceCapacityReservationAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_capacity_reservation_attributes(body: ActionModifyInstanceCapacityReservationAttributesRequest | ActionModifyInstanceCapacityReservationAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstanceCapacityReservationAttributesRequest` | `amazon_ec2/models/action_modify_instance_capacity_reservation_attributes_request.py` |
| `ActionModifyInstanceCapacityReservationAttributesRequestDict` | `amazon_ec2/models/action_modify_instance_capacity_reservation_attributes_request.py` |

### client.operations.modify_instance_cpu_options

- **Route**: `POST /?Action=ModifyInstanceCpuOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_cpu_options(body: ActionModifyInstanceCpuOptionsRequest | ActionModifyInstanceCpuOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstanceCpuOptionsRequest` | `amazon_ec2/models/action_modify_instance_cpu_options_request.py` |
| `ActionModifyInstanceCpuOptionsRequestDict` | `amazon_ec2/models/action_modify_instance_cpu_options_request.py` |

### client.operations.modify_instance_credit_specification

- **Route**: `POST /?Action=ModifyInstanceCreditSpecification`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_credit_specification(body: ActionModifyInstanceCreditSpecificationRequest | ActionModifyInstanceCreditSpecificationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstanceCreditSpecificationRequest` | `amazon_ec2/models/action_modify_instance_credit_specification_request.py` |
| `ActionModifyInstanceCreditSpecificationRequestDict` | `amazon_ec2/models/action_modify_instance_credit_specification_request.py` |

### client.operations.modify_instance_event_start_time

- **Route**: `POST /?Action=ModifyInstanceEventStartTime`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_event_start_time(body: ActionModifyInstanceEventStartTimeRequest | ActionModifyInstanceEventStartTimeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstanceEventStartTimeRequest` | `amazon_ec2/models/action_modify_instance_event_start_time_request.py` |
| `ActionModifyInstanceEventStartTimeRequestDict` | `amazon_ec2/models/action_modify_instance_event_start_time_request.py` |

### client.operations.modify_instance_maintenance_options

- **Route**: `POST /?Action=ModifyInstanceMaintenanceOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_maintenance_options(body: ActionModifyInstanceMaintenanceOptionsRequest | ActionModifyInstanceMaintenanceOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstanceMaintenanceOptionsRequest` | `amazon_ec2/models/action_modify_instance_maintenance_options_request.py` |
| `ActionModifyInstanceMaintenanceOptionsRequestDict` | `amazon_ec2/models/action_modify_instance_maintenance_options_request.py` |

### client.operations.modify_instance_metadata_defaults

- **Route**: `POST /?Action=ModifyInstanceMetadataDefaults`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_metadata_defaults(body: ActionModifyInstanceMetadataDefaultsRequest | ActionModifyInstanceMetadataDefaultsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstanceMetadataDefaultsRequest` | `amazon_ec2/models/action_modify_instance_metadata_defaults_request.py` |
| `ActionModifyInstanceMetadataDefaultsRequestDict` | `amazon_ec2/models/action_modify_instance_metadata_defaults_request.py` |

### client.operations.modify_instance_metadata_options

- **Route**: `POST /?Action=ModifyInstanceMetadataOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_metadata_options(body: ActionModifyInstanceMetadataOptionsRequest | ActionModifyInstanceMetadataOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstanceMetadataOptionsRequest` | `amazon_ec2/models/action_modify_instance_metadata_options_request.py` |
| `ActionModifyInstanceMetadataOptionsRequestDict` | `amazon_ec2/models/action_modify_instance_metadata_options_request.py` |

### client.operations.modify_instance_network_performance_options

- **Route**: `POST /?Action=ModifyInstanceNetworkPerformanceOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_network_performance_options(body: ActionModifyInstanceNetworkPerformanceOptionsRequest | ActionModifyInstanceNetworkPerformanceOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstanceNetworkPerformanceOptionsRequest` | `amazon_ec2/models/action_modify_instance_network_performance_options_request.py` |
| `ActionModifyInstanceNetworkPerformanceOptionsRequestDict` | `amazon_ec2/models/action_modify_instance_network_performance_options_request.py` |

### client.operations.modify_instance_placement

- **Route**: `POST /?Action=ModifyInstancePlacement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_placement(body: ActionModifyInstancePlacementRequest | ActionModifyInstancePlacementRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstancePlacementRequest` | `amazon_ec2/models/action_modify_instance_placement_request.py` |
| `ActionModifyInstancePlacementRequestDict` | `amazon_ec2/models/action_modify_instance_placement_request.py` |

### client.operations.modify_ipam_policy_allocation_rules

- **Route**: `POST /?Action=ModifyIpamPolicyAllocationRules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_ipam_policy_allocation_rules(body: ActionModifyIpamPolicyAllocationRulesRequest | ActionModifyIpamPolicyAllocationRulesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIpamPolicyAllocationRulesRequest` | `amazon_ec2/models/action_modify_ipam_policy_allocation_rules_request.py` |
| `ActionModifyIpamPolicyAllocationRulesRequestDict` | `amazon_ec2/models/action_modify_ipam_policy_allocation_rules_request.py` |

### client.operations.modify_ipam_resource_cidr

- **Route**: `POST /?Action=ModifyIpamResourceCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_ipam_resource_cidr(body: ActionModifyIpamResourceCidrRequest | ActionModifyIpamResourceCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIpamResourceCidrRequest` | `amazon_ec2/models/action_modify_ipam_resource_cidr_request.py` |
| `ActionModifyIpamResourceCidrRequestDict` | `amazon_ec2/models/action_modify_ipam_resource_cidr_request.py` |

### client.operations.modify_managed_resource_visibility

- **Route**: `POST /?Action=ModifyManagedResourceVisibility`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_managed_resource_visibility(body: ActionModifyManagedResourceVisibilityRequest | ActionModifyManagedResourceVisibilityRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyManagedResourceVisibilityRequest` | `amazon_ec2/models/action_modify_managed_resource_visibility_request.py` |
| `ActionModifyManagedResourceVisibilityRequestDict` | `amazon_ec2/models/action_modify_managed_resource_visibility_request.py` |

### client.operations.modify_private_dns_name_options

- **Route**: `POST /?Action=ModifyPrivateDnsNameOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_private_dns_name_options(body: ActionModifyPrivateDnsNameOptionsRequest | ActionModifyPrivateDnsNameOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyPrivateDnsNameOptionsRequest` | `amazon_ec2/models/action_modify_private_dns_name_options_request.py` |
| `ActionModifyPrivateDnsNameOptionsRequestDict` | `amazon_ec2/models/action_modify_private_dns_name_options_request.py` |

### client.operations.modify_public_ip_dns_name_options

- **Route**: `POST /?Action=ModifyPublicIpDnsNameOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_public_ip_dns_name_options(body: ActionModifyPublicIpDnsNameOptionsRequest | ActionModifyPublicIpDnsNameOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyPublicIpDnsNameOptionsRequest` | `amazon_ec2/models/action_modify_public_ip_dns_name_options_request.py` |
| `ActionModifyPublicIpDnsNameOptionsRequestDict` | `amazon_ec2/models/action_modify_public_ip_dns_name_options_request.py` |

### client.operations.modify_reserved_instances

- **Route**: `POST /?Action=ModifyReservedInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_reserved_instances(body: ActionModifyReservedInstancesRequest | ActionModifyReservedInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyReservedInstancesRequest` | `amazon_ec2/models/action_modify_reserved_instances_request.py` |
| `ActionModifyReservedInstancesRequestDict` | `amazon_ec2/models/action_modify_reserved_instances_request.py` |

### client.operations.modify_security_group_rules

- **Route**: `POST /?Action=ModifySecurityGroupRules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_security_group_rules(body: ActionModifySecurityGroupRulesRequest | ActionModifySecurityGroupRulesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifySecurityGroupRulesRequest` | `amazon_ec2/models/action_modify_security_group_rules_request.py` |
| `ActionModifySecurityGroupRulesRequestDict` | `amazon_ec2/models/action_modify_security_group_rules_request.py` |

### client.operations.modify_snapshot_tier

- **Route**: `POST /?Action=ModifySnapshotTier`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_snapshot_tier(body: ActionModifySnapshotTierRequest | ActionModifySnapshotTierRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifySnapshotTierRequest` | `amazon_ec2/models/action_modify_snapshot_tier_request.py` |
| `ActionModifySnapshotTierRequestDict` | `amazon_ec2/models/action_modify_snapshot_tier_request.py` |

### client.operations.modify_subnet_attribute

- **Route**: `POST /?Action=ModifySubnetAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_subnet_attribute(body: ActionModifySubnetAttributeRequest | ActionModifySubnetAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifySubnetAttributeRequest` | `amazon_ec2/models/action_modify_subnet_attribute_request.py` |
| `ActionModifySubnetAttributeRequestDict` | `amazon_ec2/models/action_modify_subnet_attribute_request.py` |

### client.operations.modify_traffic_mirror_filter_network_services

- **Route**: `POST /?Action=ModifyTrafficMirrorFilterNetworkServices`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_traffic_mirror_filter_network_services(body: ActionModifyTrafficMirrorFilterNetworkServicesRequest | ActionModifyTrafficMirrorFilterNetworkServicesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyTrafficMirrorFilterNetworkServicesRequest` | `amazon_ec2/models/action_modify_traffic_mirror_filter_network_services_request.py` |
| `ActionModifyTrafficMirrorFilterNetworkServicesRequestDict` | `amazon_ec2/models/action_modify_traffic_mirror_filter_network_services_request.py` |

### client.operations.modify_transit_gateway_attachment_nat_configuration

- **Route**: `POST /?Action=ModifyTransitGatewayAttachmentNatConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_transit_gateway_attachment_nat_configuration(body: ActionModifyTransitGatewayAttachmentNatConfigurationRequest | ActionModifyTransitGatewayAttachmentNatConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyTransitGatewayAttachmentNatConfigurationRequest` | `amazon_ec2/models/action_modify_transit_gateway_attachment_nat_configuration_request.py` |
| `ActionModifyTransitGatewayAttachmentNatConfigurationRequestDict` | `amazon_ec2/models/action_modify_transit_gateway_attachment_nat_configuration_request.py` |

### client.operations.modify_verified_access_endpoint_policy

- **Route**: `POST /?Action=ModifyVerifiedAccessEndpointPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_verified_access_endpoint_policy(body: ActionModifyVerifiedAccessEndpointPolicyRequest | ActionModifyVerifiedAccessEndpointPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVerifiedAccessEndpointPolicyRequest` | `amazon_ec2/models/action_modify_verified_access_endpoint_policy_request.py` |
| `ActionModifyVerifiedAccessEndpointPolicyRequestDict` | `amazon_ec2/models/action_modify_verified_access_endpoint_policy_request.py` |

### client.operations.modify_verified_access_group_policy

- **Route**: `POST /?Action=ModifyVerifiedAccessGroupPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_verified_access_group_policy(body: ActionModifyVerifiedAccessGroupPolicyRequest | ActionModifyVerifiedAccessGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVerifiedAccessGroupPolicyRequest` | `amazon_ec2/models/action_modify_verified_access_group_policy_request.py` |
| `ActionModifyVerifiedAccessGroupPolicyRequestDict` | `amazon_ec2/models/action_modify_verified_access_group_policy_request.py` |

### client.operations.modify_verified_access_instance_logging_configuration

- **Route**: `POST /?Action=ModifyVerifiedAccessInstanceLoggingConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_verified_access_instance_logging_configuration(body: ActionModifyVerifiedAccessInstanceLoggingConfigurationRequest | ActionModifyVerifiedAccessInstanceLoggingConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVerifiedAccessInstanceLoggingConfigurationRequest` | `amazon_ec2/models/action_modify_verified_access_instance_logging_configuration_request.py` |
| `ActionModifyVerifiedAccessInstanceLoggingConfigurationRequestDict` | `amazon_ec2/models/action_modify_verified_access_instance_logging_configuration_request.py` |

### client.operations.modify_volume_attribute

- **Route**: `POST /?Action=ModifyVolumeAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_volume_attribute(body: ActionModifyVolumeAttributeRequest | ActionModifyVolumeAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVolumeAttributeRequest` | `amazon_ec2/models/action_modify_volume_attribute_request.py` |
| `ActionModifyVolumeAttributeRequestDict` | `amazon_ec2/models/action_modify_volume_attribute_request.py` |

### client.operations.modify_vpc_attribute

- **Route**: `POST /?Action=ModifyVpcAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_attribute(body: ActionModifyVpcAttributeRequest | ActionModifyVpcAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcAttributeRequest` | `amazon_ec2/models/action_modify_vpc_attribute_request.py` |
| `ActionModifyVpcAttributeRequestDict` | `amazon_ec2/models/action_modify_vpc_attribute_request.py` |

### client.operations.modify_vpc_block_public_access_options

- **Route**: `POST /?Action=ModifyVpcBlockPublicAccessOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_block_public_access_options(body: ActionModifyVpcBlockPublicAccessOptionsRequest | ActionModifyVpcBlockPublicAccessOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcBlockPublicAccessOptionsRequest` | `amazon_ec2/models/action_modify_vpc_block_public_access_options_request.py` |
| `ActionModifyVpcBlockPublicAccessOptionsRequestDict` | `amazon_ec2/models/action_modify_vpc_block_public_access_options_request.py` |

### client.operations.modify_vpc_endpoint_payer_responsibility

- **Route**: `POST /?Action=ModifyVpcEndpointPayerResponsibility`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_endpoint_payer_responsibility(body: ActionModifyVpcEndpointPayerResponsibilityRequest | ActionModifyVpcEndpointPayerResponsibilityRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcEndpointPayerResponsibilityRequest` | `amazon_ec2/models/action_modify_vpc_endpoint_payer_responsibility_request.py` |
| `ActionModifyVpcEndpointPayerResponsibilityRequestDict` | `amazon_ec2/models/action_modify_vpc_endpoint_payer_responsibility_request.py` |

### client.operations.modify_vpc_endpoint_service_payer_responsibility

- **Route**: `POST /?Action=ModifyVpcEndpointServicePayerResponsibility`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_endpoint_service_payer_responsibility(body: ActionModifyVpcEndpointServicePayerResponsibilityRequest | ActionModifyVpcEndpointServicePayerResponsibilityRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcEndpointServicePayerResponsibilityRequest` | `amazon_ec2/models/action_modify_vpc_endpoint_service_payer_responsibility_request.py` |
| `ActionModifyVpcEndpointServicePayerResponsibilityRequestDict` | `amazon_ec2/models/action_modify_vpc_endpoint_service_payer_responsibility_request.py` |

### client.operations.modify_vpc_endpoint_service_permissions

- **Route**: `POST /?Action=ModifyVpcEndpointServicePermissions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_endpoint_service_permissions(body: ActionModifyVpcEndpointServicePermissionsRequest | ActionModifyVpcEndpointServicePermissionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcEndpointServicePermissionsRequest` | `amazon_ec2/models/action_modify_vpc_endpoint_service_permissions_request.py` |
| `ActionModifyVpcEndpointServicePermissionsRequestDict` | `amazon_ec2/models/action_modify_vpc_endpoint_service_permissions_request.py` |

### client.operations.modify_vpc_peering_connection_options

- **Route**: `POST /?Action=ModifyVpcPeeringConnectionOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_peering_connection_options(body: ActionModifyVpcPeeringConnectionOptionsRequest | ActionModifyVpcPeeringConnectionOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcPeeringConnectionOptionsRequest` | `amazon_ec2/models/action_modify_vpc_peering_connection_options_request.py` |
| `ActionModifyVpcPeeringConnectionOptionsRequestDict` | `amazon_ec2/models/action_modify_vpc_peering_connection_options_request.py` |

### client.operations.modify_vpc_tenancy

- **Route**: `POST /?Action=ModifyVpcTenancy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_tenancy(body: ActionModifyVpcTenancyRequest | ActionModifyVpcTenancyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcTenancyRequest` | `amazon_ec2/models/action_modify_vpc_tenancy_request.py` |
| `ActionModifyVpcTenancyRequestDict` | `amazon_ec2/models/action_modify_vpc_tenancy_request.py` |

### client.operations.modify_vpn_connection_options

- **Route**: `POST /?Action=ModifyVpnConnectionOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpn_connection_options(body: ActionModifyVpnConnectionOptionsRequest | ActionModifyVpnConnectionOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpnConnectionOptionsRequest` | `amazon_ec2/models/action_modify_vpn_connection_options_request.py` |
| `ActionModifyVpnConnectionOptionsRequestDict` | `amazon_ec2/models/action_modify_vpn_connection_options_request.py` |

### client.operations.modify_vpn_tunnel_certificate

- **Route**: `POST /?Action=ModifyVpnTunnelCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpn_tunnel_certificate(body: ActionModifyVpnTunnelCertificateRequest | ActionModifyVpnTunnelCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpnTunnelCertificateRequest` | `amazon_ec2/models/action_modify_vpn_tunnel_certificate_request.py` |
| `ActionModifyVpnTunnelCertificateRequestDict` | `amazon_ec2/models/action_modify_vpn_tunnel_certificate_request.py` |

### client.operations.modify_vpn_tunnel_options

- **Route**: `POST /?Action=ModifyVpnTunnelOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpn_tunnel_options(body: ActionModifyVpnTunnelOptionsRequest | ActionModifyVpnTunnelOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpnTunnelOptionsRequest` | `amazon_ec2/models/action_modify_vpn_tunnel_options_request.py` |
| `ActionModifyVpnTunnelOptionsRequestDict` | `amazon_ec2/models/action_modify_vpn_tunnel_options_request.py` |

### client.operations.monitor_instances

- **Route**: `POST /?Action=MonitorInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def monitor_instances(body: ActionMonitorInstancesRequest | ActionMonitorInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionMonitorInstancesRequest` | `amazon_ec2/models/action_monitor_instances_request.py` |
| `ActionMonitorInstancesRequestDict` | `amazon_ec2/models/action_monitor_instances_request.py` |

### client.operations.move_address_to_vpc

- **Route**: `POST /?Action=MoveAddressToVpc`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def move_address_to_vpc(body: ActionMoveAddressToVpcRequest | ActionMoveAddressToVpcRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionMoveAddressToVpcRequest` | `amazon_ec2/models/action_move_address_to_vpc_request.py` |
| `ActionMoveAddressToVpcRequestDict` | `amazon_ec2/models/action_move_address_to_vpc_request.py` |

### client.operations.move_byoip_cidr_to_ipam

- **Route**: `POST /?Action=MoveByoipCidrToIpam`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def move_byoip_cidr_to_ipam(body: ActionMoveByoipCidrToIpamRequest | ActionMoveByoipCidrToIpamRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionMoveByoipCidrToIpamRequest` | `amazon_ec2/models/action_move_byoip_cidr_to_ipam_request.py` |
| `ActionMoveByoipCidrToIpamRequestDict` | `amazon_ec2/models/action_move_byoip_cidr_to_ipam_request.py` |

### client.operations.move_capacity_reservation_instances

- **Route**: `POST /?Action=MoveCapacityReservationInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def move_capacity_reservation_instances(body: ActionMoveCapacityReservationInstancesRequest | ActionMoveCapacityReservationInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionMoveCapacityReservationInstancesRequest` | `amazon_ec2/models/action_move_capacity_reservation_instances_request.py` |
| `ActionMoveCapacityReservationInstancesRequestDict` | `amazon_ec2/models/action_move_capacity_reservation_instances_request.py` |

### client.operations.provision_byoip_cidr

- **Route**: `POST /?Action=ProvisionByoipCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def provision_byoip_cidr(body: ActionProvisionByoipCidrRequest | ActionProvisionByoipCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionProvisionByoipCidrRequest` | `amazon_ec2/models/action_provision_byoip_cidr_request.py` |
| `ActionProvisionByoipCidrRequestDict` | `amazon_ec2/models/action_provision_byoip_cidr_request.py` |

### client.operations.provision_ipam_byoasn

- **Route**: `POST /?Action=ProvisionIpamByoasn`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def provision_ipam_byoasn(body: ActionProvisionIpamByoasnRequest | ActionProvisionIpamByoasnRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionProvisionIpamByoasnRequest` | `amazon_ec2/models/action_provision_ipam_byoasn_request.py` |
| `ActionProvisionIpamByoasnRequestDict` | `amazon_ec2/models/action_provision_ipam_byoasn_request.py` |

### client.operations.provision_ipam_pool_cidr

- **Route**: `POST /?Action=ProvisionIpamPoolCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def provision_ipam_pool_cidr(body: ActionProvisionIpamPoolCidrRequest | ActionProvisionIpamPoolCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionProvisionIpamPoolCidrRequest` | `amazon_ec2/models/action_provision_ipam_pool_cidr_request.py` |
| `ActionProvisionIpamPoolCidrRequestDict` | `amazon_ec2/models/action_provision_ipam_pool_cidr_request.py` |

### client.operations.provision_public_ipv4_pool_cidr

- **Route**: `POST /?Action=ProvisionPublicIpv4PoolCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def provision_public_ipv4_pool_cidr(body: ActionProvisionPublicIpv4PoolCidrRequest | ActionProvisionPublicIpv4PoolCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionProvisionPublicIpv4PoolCidrRequest` | `amazon_ec2/models/action_provision_public_ipv4_pool_cidr_request.py` |
| `ActionProvisionPublicIpv4PoolCidrRequestDict` | `amazon_ec2/models/action_provision_public_ipv4_pool_cidr_request.py` |

### client.operations.purchase_capacity_block

- **Route**: `POST /?Action=PurchaseCapacityBlock`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def purchase_capacity_block(body: ActionPurchaseCapacityBlockRequest | ActionPurchaseCapacityBlockRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionPurchaseCapacityBlockRequest` | `amazon_ec2/models/action_purchase_capacity_block_request.py` |
| `ActionPurchaseCapacityBlockRequestDict` | `amazon_ec2/models/action_purchase_capacity_block_request.py` |

### client.operations.purchase_capacity_block_extension

- **Route**: `POST /?Action=PurchaseCapacityBlockExtension`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def purchase_capacity_block_extension(body: ActionPurchaseCapacityBlockExtensionRequest | ActionPurchaseCapacityBlockExtensionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionPurchaseCapacityBlockExtensionRequest` | `amazon_ec2/models/action_purchase_capacity_block_extension_request.py` |
| `ActionPurchaseCapacityBlockExtensionRequestDict` | `amazon_ec2/models/action_purchase_capacity_block_extension_request.py` |

### client.operations.purchase_host_reservation

- **Route**: `POST /?Action=PurchaseHostReservation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def purchase_host_reservation(body: ActionPurchaseHostReservationRequest | ActionPurchaseHostReservationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionPurchaseHostReservationRequest` | `amazon_ec2/models/action_purchase_host_reservation_request.py` |
| `ActionPurchaseHostReservationRequestDict` | `amazon_ec2/models/action_purchase_host_reservation_request.py` |

### client.operations.purchase_reserved_instances_offering

- **Route**: `POST /?Action=PurchaseReservedInstancesOffering`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def purchase_reserved_instances_offering(body: ActionPurchaseReservedInstancesOfferingRequest | ActionPurchaseReservedInstancesOfferingRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionPurchaseReservedInstancesOfferingRequest` | `amazon_ec2/models/action_purchase_reserved_instances_offering_request.py` |
| `ActionPurchaseReservedInstancesOfferingRequestDict` | `amazon_ec2/models/action_purchase_reserved_instances_offering_request.py` |

### client.operations.purchase_scheduled_instances

- **Route**: `POST /?Action=PurchaseScheduledInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def purchase_scheduled_instances(body: ActionPurchaseScheduledInstancesRequest | ActionPurchaseScheduledInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionPurchaseScheduledInstancesRequest` | `amazon_ec2/models/action_purchase_scheduled_instances_request.py` |
| `ActionPurchaseScheduledInstancesRequestDict` | `amazon_ec2/models/action_purchase_scheduled_instances_request.py` |

### client.operations.reboot_instances2

- **Route**: `POST /?Action=RebootInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reboot_instances2(body: ActionRebootInstancesRequest | ActionRebootInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRebootInstancesRequest` | `amazon_ec2/models/action_reboot_instances_request.py` |
| `ActionRebootInstancesRequestDict` | `amazon_ec2/models/action_reboot_instances_request.py` |

### client.operations.register_transit_gateway_multicast_group_members

- **Route**: `POST /?Action=RegisterTransitGatewayMulticastGroupMembers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_transit_gateway_multicast_group_members(body: ActionRegisterTransitGatewayMulticastGroupMembersRequest | ActionRegisterTransitGatewayMulticastGroupMembersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRegisterTransitGatewayMulticastGroupMembersRequest` | `amazon_ec2/models/action_register_transit_gateway_multicast_group_members_request.py` |
| `ActionRegisterTransitGatewayMulticastGroupMembersRequestDict` | `amazon_ec2/models/action_register_transit_gateway_multicast_group_members_request.py` |

### client.operations.register_transit_gateway_multicast_group_sources

- **Route**: `POST /?Action=RegisterTransitGatewayMulticastGroupSources`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_transit_gateway_multicast_group_sources(body: ActionRegisterTransitGatewayMulticastGroupSourcesRequest | ActionRegisterTransitGatewayMulticastGroupSourcesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRegisterTransitGatewayMulticastGroupSourcesRequest` | `amazon_ec2/models/action_register_transit_gateway_multicast_group_sources_request.py` |
| `ActionRegisterTransitGatewayMulticastGroupSourcesRequestDict` | `amazon_ec2/models/action_register_transit_gateway_multicast_group_sources_request.py` |

### client.operations.reject_capacity_reservation_billing_ownership

- **Route**: `POST /?Action=RejectCapacityReservationBillingOwnership`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_capacity_reservation_billing_ownership(body: ActionRejectCapacityReservationBillingOwnershipRequest | ActionRejectCapacityReservationBillingOwnershipRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRejectCapacityReservationBillingOwnershipRequest` | `amazon_ec2/models/action_reject_capacity_reservation_billing_ownership_request.py` |
| `ActionRejectCapacityReservationBillingOwnershipRequestDict` | `amazon_ec2/models/action_reject_capacity_reservation_billing_ownership_request.py` |

### client.operations.release_address2

- **Route**: `POST /?Action=ReleaseAddress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def release_address2(body: ActionReleaseAddressRequest | ActionReleaseAddressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReleaseAddressRequest` | `amazon_ec2/models/action_release_address_request.py` |
| `ActionReleaseAddressRequestDict` | `amazon_ec2/models/action_release_address_request.py` |

### client.operations.release_hosts

- **Route**: `POST /?Action=ReleaseHosts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def release_hosts(body: ActionReleaseHostsRequest | ActionReleaseHostsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReleaseHostsRequest` | `amazon_ec2/models/action_release_hosts_request.py` |
| `ActionReleaseHostsRequestDict` | `amazon_ec2/models/action_release_hosts_request.py` |

### client.operations.release_ipam_pool_allocation

- **Route**: `POST /?Action=ReleaseIpamPoolAllocation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def release_ipam_pool_allocation(body: ActionReleaseIpamPoolAllocationRequest | ActionReleaseIpamPoolAllocationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReleaseIpamPoolAllocationRequest` | `amazon_ec2/models/action_release_ipam_pool_allocation_request.py` |
| `ActionReleaseIpamPoolAllocationRequestDict` | `amazon_ec2/models/action_release_ipam_pool_allocation_request.py` |

### client.operations.replace_iam_instance_profile_association

- **Route**: `POST /?Action=ReplaceIamInstanceProfileAssociation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def replace_iam_instance_profile_association(body: ActionReplaceIamInstanceProfileAssociationRequest | ActionReplaceIamInstanceProfileAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReplaceIamInstanceProfileAssociationRequest` | `amazon_ec2/models/action_replace_iam_instance_profile_association_request.py` |
| `ActionReplaceIamInstanceProfileAssociationRequestDict` | `amazon_ec2/models/action_replace_iam_instance_profile_association_request.py` |

### client.operations.replace_image_criteria_in_allowed_images_settings

- **Route**: `POST /?Action=ReplaceImageCriteriaInAllowedImagesSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def replace_image_criteria_in_allowed_images_settings(body: ActionReplaceImageCriteriaInAllowedImagesSettingsRequest | ActionReplaceImageCriteriaInAllowedImagesSettingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReplaceImageCriteriaInAllowedImagesSettingsRequest` | `amazon_ec2/models/action_replace_image_criteria_in_allowed_images_settings_request.py` |
| `ActionReplaceImageCriteriaInAllowedImagesSettingsRequestDict` | `amazon_ec2/models/action_replace_image_criteria_in_allowed_images_settings_request.py` |

### client.operations.replace_image_instance_type_specification

- **Route**: `POST /?Action=ReplaceImageInstanceTypeSpecification`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def replace_image_instance_type_specification(body: ActionReplaceImageInstanceTypeSpecificationRequest | ActionReplaceImageInstanceTypeSpecificationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReplaceImageInstanceTypeSpecificationRequest` | `amazon_ec2/models/action_replace_image_instance_type_specification_request.py` |
| `ActionReplaceImageInstanceTypeSpecificationRequestDict` | `amazon_ec2/models/action_replace_image_instance_type_specification_request.py` |

### client.operations.replace_network_acl_association

- **Route**: `POST /?Action=ReplaceNetworkAclAssociation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def replace_network_acl_association(body: ActionReplaceNetworkAclAssociationRequest | ActionReplaceNetworkAclAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReplaceNetworkAclAssociationRequest` | `amazon_ec2/models/action_replace_network_acl_association_request.py` |
| `ActionReplaceNetworkAclAssociationRequestDict` | `amazon_ec2/models/action_replace_network_acl_association_request.py` |

### client.operations.replace_network_acl_entry

- **Route**: `POST /?Action=ReplaceNetworkAclEntry`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def replace_network_acl_entry(body: ActionReplaceNetworkAclEntryRequest | ActionReplaceNetworkAclEntryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReplaceNetworkAclEntryRequest` | `amazon_ec2/models/action_replace_network_acl_entry_request.py` |
| `ActionReplaceNetworkAclEntryRequestDict` | `amazon_ec2/models/action_replace_network_acl_entry_request.py` |

### client.operations.replace_route

- **Route**: `POST /?Action=ReplaceRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def replace_route(body: ActionReplaceRouteRequest | ActionReplaceRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReplaceRouteRequest` | `amazon_ec2/models/action_replace_route_request.py` |
| `ActionReplaceRouteRequestDict` | `amazon_ec2/models/action_replace_route_request.py` |

### client.operations.replace_route_table_association

- **Route**: `POST /?Action=ReplaceRouteTableAssociation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def replace_route_table_association(body: ActionReplaceRouteTableAssociationRequest | ActionReplaceRouteTableAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReplaceRouteTableAssociationRequest` | `amazon_ec2/models/action_replace_route_table_association_request.py` |
| `ActionReplaceRouteTableAssociationRequestDict` | `amazon_ec2/models/action_replace_route_table_association_request.py` |

### client.operations.replace_transit_gateway_route

- **Route**: `POST /?Action=ReplaceTransitGatewayRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def replace_transit_gateway_route(body: ActionReplaceTransitGatewayRouteRequest | ActionReplaceTransitGatewayRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReplaceTransitGatewayRouteRequest` | `amazon_ec2/models/action_replace_transit_gateway_route_request.py` |
| `ActionReplaceTransitGatewayRouteRequestDict` | `amazon_ec2/models/action_replace_transit_gateway_route_request.py` |

### client.operations.replace_vpn_tunnel

- **Route**: `POST /?Action=ReplaceVpnTunnel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def replace_vpn_tunnel(body: ActionReplaceVpnTunnelRequest | ActionReplaceVpnTunnelRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReplaceVpnTunnelRequest` | `amazon_ec2/models/action_replace_vpn_tunnel_request.py` |
| `ActionReplaceVpnTunnelRequestDict` | `amazon_ec2/models/action_replace_vpn_tunnel_request.py` |

### client.operations.report_instance_status

- **Route**: `POST /?Action=ReportInstanceStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def report_instance_status(body: ActionReportInstanceStatusRequest | ActionReportInstanceStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReportInstanceStatusRequest` | `amazon_ec2/models/action_report_instance_status_request.py` |
| `ActionReportInstanceStatusRequestDict` | `amazon_ec2/models/action_report_instance_status_request.py` |

### client.operations.request_spot_fleet

- **Route**: `POST /?Action=RequestSpotFleet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def request_spot_fleet(body: ActionRequestSpotFleetRequest | ActionRequestSpotFleetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRequestSpotFleetRequest` | `amazon_ec2/models/action_request_spot_fleet_request.py` |
| `ActionRequestSpotFleetRequestDict` | `amazon_ec2/models/action_request_spot_fleet_request.py` |

### client.operations.request_spot_instances

- **Route**: `POST /?Action=RequestSpotInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def request_spot_instances(body: ActionRequestSpotInstancesRequest | ActionRequestSpotInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRequestSpotInstancesRequest` | `amazon_ec2/models/action_request_spot_instances_request.py` |
| `ActionRequestSpotInstancesRequestDict` | `amazon_ec2/models/action_request_spot_instances_request.py` |

### client.operations.reset_address_attribute

- **Route**: `POST /?Action=ResetAddressAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_address_attribute(body: ActionResetAddressAttributeRequest | ActionResetAddressAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionResetAddressAttributeRequest` | `amazon_ec2/models/action_reset_address_attribute_request.py` |
| `ActionResetAddressAttributeRequestDict` | `amazon_ec2/models/action_reset_address_attribute_request.py` |

### client.operations.restore_address_to_classic

- **Route**: `POST /?Action=RestoreAddressToClassic`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_address_to_classic(body: ActionRestoreAddressToClassicRequest | ActionRestoreAddressToClassicRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRestoreAddressToClassicRequest` | `amazon_ec2/models/action_restore_address_to_classic_request.py` |
| `ActionRestoreAddressToClassicRequestDict` | `amazon_ec2/models/action_restore_address_to_classic_request.py` |

### client.operations.restore_managed_prefix_list_version

- **Route**: `POST /?Action=RestoreManagedPrefixListVersion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_managed_prefix_list_version(body: ActionRestoreManagedPrefixListVersionRequest | ActionRestoreManagedPrefixListVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRestoreManagedPrefixListVersionRequest` | `amazon_ec2/models/action_restore_managed_prefix_list_version_request.py` |
| `ActionRestoreManagedPrefixListVersionRequestDict` | `amazon_ec2/models/action_restore_managed_prefix_list_version_request.py` |

### client.operations.restore_snapshot_tier

- **Route**: `POST /?Action=RestoreSnapshotTier`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_snapshot_tier(body: ActionRestoreSnapshotTierRequest | ActionRestoreSnapshotTierRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRestoreSnapshotTierRequest` | `amazon_ec2/models/action_restore_snapshot_tier_request.py` |
| `ActionRestoreSnapshotTierRequestDict` | `amazon_ec2/models/action_restore_snapshot_tier_request.py` |

### client.operations.revoke_client_vpn_ingress

- **Route**: `POST /?Action=RevokeClientVpnIngress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def revoke_client_vpn_ingress(body: ActionRevokeClientVpnIngressRequest | ActionRevokeClientVpnIngressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRevokeClientVpnIngressRequest` | `amazon_ec2/models/action_revoke_client_vpn_ingress_request.py` |
| `ActionRevokeClientVpnIngressRequestDict` | `amazon_ec2/models/action_revoke_client_vpn_ingress_request.py` |

### client.operations.revoke_security_group_egress

- **Route**: `POST /?Action=RevokeSecurityGroupEgress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def revoke_security_group_egress(body: ActionRevokeSecurityGroupEgressRequest | ActionRevokeSecurityGroupEgressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRevokeSecurityGroupEgressRequest` | `amazon_ec2/models/action_revoke_security_group_egress_request.py` |
| `ActionRevokeSecurityGroupEgressRequestDict` | `amazon_ec2/models/action_revoke_security_group_egress_request.py` |

### client.operations.revoke_security_group_ingress

- **Route**: `POST /?Action=RevokeSecurityGroupIngress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def revoke_security_group_ingress(body: ActionRevokeSecurityGroupIngressRequest | ActionRevokeSecurityGroupIngressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRevokeSecurityGroupIngressRequest` | `amazon_ec2/models/action_revoke_security_group_ingress_request.py` |
| `ActionRevokeSecurityGroupIngressRequestDict` | `amazon_ec2/models/action_revoke_security_group_ingress_request.py` |

### client.operations.run_scheduled_instances

- **Route**: `POST /?Action=RunScheduledInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def run_scheduled_instances(body: ActionRunScheduledInstancesRequest | ActionRunScheduledInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRunScheduledInstancesRequest` | `amazon_ec2/models/action_run_scheduled_instances_request.py` |
| `ActionRunScheduledInstancesRequestDict` | `amazon_ec2/models/action_run_scheduled_instances_request.py` |

### client.operations.search_transit_gateway_multicast_groups

- **Route**: `POST /?Action=SearchTransitGatewayMulticastGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_transit_gateway_multicast_groups(body: ActionSearchTransitGatewayMulticastGroupsRequest | ActionSearchTransitGatewayMulticastGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionSearchTransitGatewayMulticastGroupsRequest` | `amazon_ec2/models/action_search_transit_gateway_multicast_groups_request.py` |
| `ActionSearchTransitGatewayMulticastGroupsRequestDict` | `amazon_ec2/models/action_search_transit_gateway_multicast_groups_request.py` |

### client.operations.send_diagnostic_interrupt

- **Route**: `POST /?Action=SendDiagnosticInterrupt`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def send_diagnostic_interrupt(body: ActionSendDiagnosticInterruptRequest | ActionSendDiagnosticInterruptRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionSendDiagnosticInterruptRequest` | `amazon_ec2/models/action_send_diagnostic_interrupt_request.py` |
| `ActionSendDiagnosticInterruptRequestDict` | `amazon_ec2/models/action_send_diagnostic_interrupt_request.py` |

### client.operations.send_ssh_public_key

- **Route**: `POST /#SendSSHPublicKey`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def send_ssh_public_key(x_amz_target: XAmzTargetSendSshPublicKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SendSshPublicKeyErrorBody]`
- **Error**: `SendSshPublicKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSendSshPublicKeyOrStr` | `amazon_ec2/models/enums/x_amz_target_send_ssh_public_key.py` |
| `SendSshPublicKeyErrorBody` | `amazon_ec2/errors/send_ssh_public_key_error.py` |

### client.operations.send_serial_console_ssh_public_key

- **Route**: `POST /#SendSerialConsoleSSHPublicKey`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def send_serial_console_ssh_public_key(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SendSerialConsoleSshPublicKeyErrorBody]`
- **Error**: `SendSerialConsoleSshPublicKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_ec2/models/enums/x_amz_target.py` |
| `SendSerialConsoleSshPublicKeyErrorBody` | `amazon_ec2/errors/send_serial_console_ssh_public_key_error.py` |

### client.operations.start_network_insights_access_scope_analysis

- **Route**: `POST /?Action=StartNetworkInsightsAccessScopeAnalysis`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_network_insights_access_scope_analysis(body: ActionStartNetworkInsightsAccessScopeAnalysisRequest | ActionStartNetworkInsightsAccessScopeAnalysisRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionStartNetworkInsightsAccessScopeAnalysisRequest` | `amazon_ec2/models/action_start_network_insights_access_scope_analysis_request.py` |
| `ActionStartNetworkInsightsAccessScopeAnalysisRequestDict` | `amazon_ec2/models/action_start_network_insights_access_scope_analysis_request.py` |

### client.operations.start_network_insights_analysis

- **Route**: `POST /?Action=StartNetworkInsightsAnalysis`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_network_insights_analysis(body: ActionStartNetworkInsightsAnalysisRequest | ActionStartNetworkInsightsAnalysisRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionStartNetworkInsightsAnalysisRequest` | `amazon_ec2/models/action_start_network_insights_analysis_request.py` |
| `ActionStartNetworkInsightsAnalysisRequestDict` | `amazon_ec2/models/action_start_network_insights_analysis_request.py` |

### client.operations.start_vpc_endpoint_service_private_dns_verification

- **Route**: `POST /?Action=StartVpcEndpointServicePrivateDnsVerification`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_vpc_endpoint_service_private_dns_verification(body: ActionStartVpcEndpointServicePrivateDnsVerificationRequest | ActionStartVpcEndpointServicePrivateDnsVerificationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionStartVpcEndpointServicePrivateDnsVerificationRequest` | `amazon_ec2/models/action_start_vpc_endpoint_service_private_dns_verification_request.py` |
| `ActionStartVpcEndpointServicePrivateDnsVerificationRequestDict` | `amazon_ec2/models/action_start_vpc_endpoint_service_private_dns_verification_request.py` |

### client.operations.terminate_client_vpn_connections

- **Route**: `POST /?Action=TerminateClientVpnConnections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def terminate_client_vpn_connections(body: ActionTerminateClientVpnConnectionsRequest | ActionTerminateClientVpnConnectionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionTerminateClientVpnConnectionsRequest` | `amazon_ec2/models/action_terminate_client_vpn_connections_request.py` |
| `ActionTerminateClientVpnConnectionsRequestDict` | `amazon_ec2/models/action_terminate_client_vpn_connections_request.py` |

### client.operations.terminate_instances2

- **Route**: `POST /?Action=TerminateInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def terminate_instances2(body: ActionTerminateInstancesRequest | ActionTerminateInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionTerminateInstancesRequest` | `amazon_ec2/models/action_terminate_instances_request.py` |
| `ActionTerminateInstancesRequestDict` | `amazon_ec2/models/action_terminate_instances_request.py` |

### client.operations.unassign_ipv6_addresses

- **Route**: `POST /?Action=UnassignIpv6Addresses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def unassign_ipv6_addresses(body: ActionUnassignIpv6AddressesRequest | ActionUnassignIpv6AddressesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionUnassignIpv6AddressesRequest` | `amazon_ec2/models/action_unassign_ipv6_addresses_request.py` |
| `ActionUnassignIpv6AddressesRequestDict` | `amazon_ec2/models/action_unassign_ipv6_addresses_request.py` |

### client.operations.unassign_private_ip_addresses

- **Route**: `POST /?Action=UnassignPrivateIpAddresses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def unassign_private_ip_addresses(body: ActionUnassignPrivateIpAddressesRequest | ActionUnassignPrivateIpAddressesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionUnassignPrivateIpAddressesRequest` | `amazon_ec2/models/action_unassign_private_ip_addresses_request.py` |
| `ActionUnassignPrivateIpAddressesRequestDict` | `amazon_ec2/models/action_unassign_private_ip_addresses_request.py` |

### client.operations.unassign_private_nat_gateway_address

- **Route**: `POST /?Action=UnassignPrivateNatGatewayAddress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def unassign_private_nat_gateway_address(body: ActionUnassignPrivateNatGatewayAddressRequest | ActionUnassignPrivateNatGatewayAddressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionUnassignPrivateNatGatewayAddressRequest` | `amazon_ec2/models/action_unassign_private_nat_gateway_address_request.py` |
| `ActionUnassignPrivateNatGatewayAddressRequestDict` | `amazon_ec2/models/action_unassign_private_nat_gateway_address_request.py` |

### client.operations.unlock_snapshot

- **Route**: `POST /?Action=UnlockSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def unlock_snapshot(body: ActionUnlockSnapshotRequest | ActionUnlockSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionUnlockSnapshotRequest` | `amazon_ec2/models/action_unlock_snapshot_request.py` |
| `ActionUnlockSnapshotRequestDict` | `amazon_ec2/models/action_unlock_snapshot_request.py` |

### client.operations.unmonitor_instances

- **Route**: `POST /?Action=UnmonitorInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def unmonitor_instances(body: ActionUnmonitorInstancesRequest | ActionUnmonitorInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionUnmonitorInstancesRequest` | `amazon_ec2/models/action_unmonitor_instances_request.py` |
| `ActionUnmonitorInstancesRequestDict` | `amazon_ec2/models/action_unmonitor_instances_request.py` |

### client.operations.update_capacity_manager_monitored_tag_keys

- **Route**: `POST /?Action=UpdateCapacityManagerMonitoredTagKeys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_capacity_manager_monitored_tag_keys(body: ActionUpdateCapacityManagerMonitoredTagKeysRequest | ActionUpdateCapacityManagerMonitoredTagKeysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionUpdateCapacityManagerMonitoredTagKeysRequest` | `amazon_ec2/models/action_update_capacity_manager_monitored_tag_keys_request.py` |
| `ActionUpdateCapacityManagerMonitoredTagKeysRequestDict` | `amazon_ec2/models/action_update_capacity_manager_monitored_tag_keys_request.py` |

### client.operations.update_capacity_manager_organizations_access

- **Route**: `POST /?Action=UpdateCapacityManagerOrganizationsAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_capacity_manager_organizations_access(body: ActionUpdateCapacityManagerOrganizationsAccessRequest | ActionUpdateCapacityManagerOrganizationsAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionUpdateCapacityManagerOrganizationsAccessRequest` | `amazon_ec2/models/action_update_capacity_manager_organizations_access_request.py` |
| `ActionUpdateCapacityManagerOrganizationsAccessRequestDict` | `amazon_ec2/models/action_update_capacity_manager_organizations_access_request.py` |

### client.operations.update_interruptible_capacity_reservation_allocation

- **Route**: `POST /?Action=UpdateInterruptibleCapacityReservationAllocation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_interruptible_capacity_reservation_allocation(body: ActionUpdateInterruptibleCapacityReservationAllocationRequest | ActionUpdateInterruptibleCapacityReservationAllocationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionUpdateInterruptibleCapacityReservationAllocationRequest` | `amazon_ec2/models/action_update_interruptible_capacity_reservation_allocation_request.py` |
| `ActionUpdateInterruptibleCapacityReservationAllocationRequestDict` | `amazon_ec2/models/action_update_interruptible_capacity_reservation_allocation_request.py` |

### client.operations.update_security_group_rule_descriptions_egress

- **Route**: `POST /?Action=UpdateSecurityGroupRuleDescriptionsEgress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_security_group_rule_descriptions_egress(body: ActionUpdateSecurityGroupRuleDescriptionsEgressRequest | ActionUpdateSecurityGroupRuleDescriptionsEgressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionUpdateSecurityGroupRuleDescriptionsEgressRequest` | `amazon_ec2/models/action_update_security_group_rule_descriptions_egress_request.py` |
| `ActionUpdateSecurityGroupRuleDescriptionsEgressRequestDict` | `amazon_ec2/models/action_update_security_group_rule_descriptions_egress_request.py` |

### client.operations.update_security_group_rule_descriptions_ingress

- **Route**: `POST /?Action=UpdateSecurityGroupRuleDescriptionsIngress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_security_group_rule_descriptions_ingress(body: ActionUpdateSecurityGroupRuleDescriptionsIngressRequest | ActionUpdateSecurityGroupRuleDescriptionsIngressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionUpdateSecurityGroupRuleDescriptionsIngressRequest` | `amazon_ec2/models/action_update_security_group_rule_descriptions_ingress_request.py` |
| `ActionUpdateSecurityGroupRuleDescriptionsIngressRequestDict` | `amazon_ec2/models/action_update_security_group_rule_descriptions_ingress_request.py` |

### client.operations.validate_security_group_quotas_for_interface

- **Route**: `POST /?Action=ValidateSecurityGroupQuotasForInterface`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def validate_security_group_quotas_for_interface(body: ActionValidateSecurityGroupQuotasForInterfaceRequest | ActionValidateSecurityGroupQuotasForInterfaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionValidateSecurityGroupQuotasForInterfaceRequest` | `amazon_ec2/models/action_validate_security_group_quotas_for_interface_request.py` |
| `ActionValidateSecurityGroupQuotasForInterfaceRequestDict` | `amazon_ec2/models/action_validate_security_group_quotas_for_interface_request.py` |

### client.operations.withdraw_byoip_cidr

- **Route**: `POST /?Action=WithdrawByoipCidr`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def withdraw_byoip_cidr(body: ActionWithdrawByoipCidrRequest | ActionWithdrawByoipCidrRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionWithdrawByoipCidrRequest` | `amazon_ec2/models/action_withdraw_byoip_cidr_request.py` |
| `ActionWithdrawByoipCidrRequestDict` | `amazon_ec2/models/action_withdraw_byoip_cidr_request.py` |

