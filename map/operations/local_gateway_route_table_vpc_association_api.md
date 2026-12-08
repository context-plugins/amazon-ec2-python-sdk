<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocalGatewayRouteTableVpcAssociationApi — operations

Accessor: `client.local_gateway_route_table_vpc_association_api` · Source: `amazon_ec2/apis/local_gateway_route_table_vpc_association_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.local_gateway_route_table_vpc_association_api.create_local_gateway_route_table_vpc_association

- **Route**: `POST /?Action=CreateLocalGatewayRouteTableVpcAssociation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_local_gateway_route_table_vpc_association(body: ActionCreateLocalGatewayRouteTableVpcAssociationRequest | ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateLocalGatewayRouteTableVpcAssociationRequest` | `amazon_ec2/models/action_create_local_gateway_route_table_vpc_association_request.py` |
| `ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict` | `amazon_ec2/models/action_create_local_gateway_route_table_vpc_association_request.py` |

### client.local_gateway_route_table_vpc_association_api.delete_local_gateway_route_table_vpc_association

- **Route**: `POST /?Action=DeleteLocalGatewayRouteTableVpcAssociation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_local_gateway_route_table_vpc_association(body: ActionDeleteLocalGatewayRouteTableVpcAssociationRequest | ActionDeleteLocalGatewayRouteTableVpcAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteLocalGatewayRouteTableVpcAssociationRequest` | `amazon_ec2/models/action_delete_local_gateway_route_table_vpc_association_request.py` |
| `ActionDeleteLocalGatewayRouteTableVpcAssociationRequestDict` | `amazon_ec2/models/action_delete_local_gateway_route_table_vpc_association_request.py` |

### client.local_gateway_route_table_vpc_association_api.describe_local_gateway_route_table_vpc_associations

- **Route**: `POST /?Action=DescribeLocalGatewayRouteTableVpcAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_local_gateway_route_table_vpc_associations(body: ActionDescribeLocalGatewayRouteTableVpcAssociationsRequest | ActionDescribeLocalGatewayRouteTableVpcAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeLocalGatewayRouteTableVpcAssociationsRequest` | `amazon_ec2/models/action_describe_local_gateway_route_table_vpc_associations_request.py` |
| `ActionDescribeLocalGatewayRouteTableVpcAssociationsRequestDict` | `amazon_ec2/models/action_describe_local_gateway_route_table_vpc_associations_request.py` |

