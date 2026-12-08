<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayRouteTableApi — operations

Accessor: `client.transit_gateway_route_table_api` · Source: `amazon_ec2/apis/transit_gateway_route_table_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_route_table_api.associate_transit_gateway_route_table

- **Route**: `POST /?Action=AssociateTransitGatewayRouteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_transit_gateway_route_table(body: ActionAssociateTransitGatewayRouteTableRequest | ActionAssociateTransitGatewayRouteTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateTransitGatewayRouteTableRequest` | `amazon_ec2/models/action_associate_transit_gateway_route_table_request.py` |
| `ActionAssociateTransitGatewayRouteTableRequestDict` | `amazon_ec2/models/action_associate_transit_gateway_route_table_request.py` |

### client.transit_gateway_route_table_api.create_transit_gateway_route_table

- **Route**: `POST /?Action=CreateTransitGatewayRouteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_route_table(body: ActionCreateTransitGatewayRouteTableRequest | ActionCreateTransitGatewayRouteTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayRouteTableRequest` | `amazon_ec2/models/action_create_transit_gateway_route_table_request.py` |
| `ActionCreateTransitGatewayRouteTableRequestDict` | `amazon_ec2/models/action_create_transit_gateway_route_table_request.py` |

### client.transit_gateway_route_table_api.delete_transit_gateway_route_table

- **Route**: `POST /?Action=DeleteTransitGatewayRouteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_route_table(body: ActionDeleteTransitGatewayRouteTableRequest | ActionDeleteTransitGatewayRouteTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayRouteTableRequest` | `amazon_ec2/models/action_delete_transit_gateway_route_table_request.py` |
| `ActionDeleteTransitGatewayRouteTableRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_route_table_request.py` |

### client.transit_gateway_route_table_api.describe_transit_gateway_route_tables

- **Route**: `POST /?Action=DescribeTransitGatewayRouteTables`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_transit_gateway_route_tables(body: ActionDescribeTransitGatewayRouteTablesRequest | ActionDescribeTransitGatewayRouteTablesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTransitGatewayRouteTablesRequest` | `amazon_ec2/models/action_describe_transit_gateway_route_tables_request.py` |
| `ActionDescribeTransitGatewayRouteTablesRequestDict` | `amazon_ec2/models/action_describe_transit_gateway_route_tables_request.py` |

### client.transit_gateway_route_table_api.disassociate_transit_gateway_route_table

- **Route**: `POST /?Action=DisassociateTransitGatewayRouteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_transit_gateway_route_table(body: ActionDisassociateTransitGatewayRouteTableRequest | ActionDisassociateTransitGatewayRouteTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateTransitGatewayRouteTableRequest` | `amazon_ec2/models/action_disassociate_transit_gateway_route_table_request.py` |
| `ActionDisassociateTransitGatewayRouteTableRequestDict` | `amazon_ec2/models/action_disassociate_transit_gateway_route_table_request.py` |

