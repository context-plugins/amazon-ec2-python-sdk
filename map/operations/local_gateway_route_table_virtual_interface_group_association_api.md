<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocalGatewayRouteTableVirtualInterfaceGroupAssociationApi — operations

Accessor: `client.local_gateway_route_table_virtual_interface_group_association_api` · Source: `amazon_ec2/apis/local_gateway_route_table_virtual_interface_group_association_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.local_gateway_route_table_virtual_interface_group_association_api.create_local_gateway_route_table_virtual_interface_group_association

- **Route**: `POST /?Action=CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_local_gateway_route_table_virtual_interface_group_association(body: ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest | ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest` | `amazon_ec2/models/action_create_local_gateway_route_table_virtual_interface_group_association_request.py` |
| `ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict` | `amazon_ec2/models/action_create_local_gateway_route_table_virtual_interface_group_association_request.py` |

### client.local_gateway_route_table_virtual_interface_group_association_api.delete_local_gateway_route_table_virtual_interface_group_association

- **Route**: `POST /?Action=DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_local_gateway_route_table_virtual_interface_group_association(body: ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest | ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest` | `amazon_ec2/models/action_delete_local_gateway_route_table_virtual_interface_group_association_request.py` |
| `ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict` | `amazon_ec2/models/action_delete_local_gateway_route_table_virtual_interface_group_association_request.py` |

### client.local_gateway_route_table_virtual_interface_group_association_api.describe_local_gateway_route_table_virtual_interface_group_associations

- **Route**: `POST /?Action=DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_local_gateway_route_table_virtual_interface_group_associations(body: ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest | ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest` | `amazon_ec2/models/action_describe_local_gateway_route_table_virtual_interface_group_associations_request.py` |
| `ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict` | `amazon_ec2/models/action_describe_local_gateway_route_table_virtual_interface_group_associations_request.py` |

