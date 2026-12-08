<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocalGatewayRouteTableApi — operations

Accessor: `client.local_gateway_route_table_api` · Source: `amazon_ec2/apis/local_gateway_route_table_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.local_gateway_route_table_api.create_local_gateway_route_table

- **Route**: `POST /?Action=CreateLocalGatewayRouteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_local_gateway_route_table(body: ActionCreateLocalGatewayRouteTableRequest | ActionCreateLocalGatewayRouteTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateLocalGatewayRouteTableRequest` | `amazon_ec2/models/action_create_local_gateway_route_table_request.py` |
| `ActionCreateLocalGatewayRouteTableRequestDict` | `amazon_ec2/models/action_create_local_gateway_route_table_request.py` |

### client.local_gateway_route_table_api.delete_local_gateway_route_table

- **Route**: `POST /?Action=DeleteLocalGatewayRouteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_local_gateway_route_table(body: ActionDeleteLocalGatewayRouteTableRequest | ActionDeleteLocalGatewayRouteTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteLocalGatewayRouteTableRequest` | `amazon_ec2/models/action_delete_local_gateway_route_table_request.py` |
| `ActionDeleteLocalGatewayRouteTableRequestDict` | `amazon_ec2/models/action_delete_local_gateway_route_table_request.py` |

### client.local_gateway_route_table_api.describe_local_gateway_route_tables

- **Route**: `POST /?Action=DescribeLocalGatewayRouteTables`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_local_gateway_route_tables(body: ActionDescribeLocalGatewayRouteTablesRequest | ActionDescribeLocalGatewayRouteTablesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeLocalGatewayRouteTablesRequest` | `amazon_ec2/models/action_describe_local_gateway_route_tables_request.py` |
| `ActionDescribeLocalGatewayRouteTablesRequestDict` | `amazon_ec2/models/action_describe_local_gateway_route_tables_request.py` |

