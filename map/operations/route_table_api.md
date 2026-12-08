<!-- Generated file — do not edit; regenerated with the SDK. -->

# RouteTableApi — operations

Accessor: `client.route_table_api` · Source: `amazon_ec2/apis/route_table_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.route_table_api.associate_route_table

- **Route**: `POST /?Action=AssociateRouteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_route_table(body: ActionAssociateRouteTableRequest | ActionAssociateRouteTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateRouteTableRequest` | `amazon_ec2/models/action_associate_route_table_request.py` |
| `ActionAssociateRouteTableRequestDict` | `amazon_ec2/models/action_associate_route_table_request.py` |

### client.route_table_api.create_route_table

- **Route**: `POST /?Action=CreateRouteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_route_table(body: ActionCreateRouteTableRequest | ActionCreateRouteTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateRouteTableRequest` | `amazon_ec2/models/action_create_route_table_request.py` |
| `ActionCreateRouteTableRequestDict` | `amazon_ec2/models/action_create_route_table_request.py` |

### client.route_table_api.delete_route_table

- **Route**: `POST /?Action=DeleteRouteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_route_table(body: ActionDeleteRouteTableRequest | ActionDeleteRouteTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteRouteTableRequest` | `amazon_ec2/models/action_delete_route_table_request.py` |
| `ActionDeleteRouteTableRequestDict` | `amazon_ec2/models/action_delete_route_table_request.py` |

### client.route_table_api.describe_route_tables

- **Route**: `POST /?Action=DescribeRouteTables`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_route_tables(body: ActionDescribeRouteTablesRequest | ActionDescribeRouteTablesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeRouteTablesRequest` | `amazon_ec2/models/action_describe_route_tables_request.py` |
| `ActionDescribeRouteTablesRequestDict` | `amazon_ec2/models/action_describe_route_tables_request.py` |

### client.route_table_api.disassociate_route_table

- **Route**: `POST /?Action=DisassociateRouteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_route_table(body: ActionDisassociateRouteTableRequest | ActionDisassociateRouteTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateRouteTableRequest` | `amazon_ec2/models/action_disassociate_route_table_request.py` |
| `ActionDisassociateRouteTableRequestDict` | `amazon_ec2/models/action_disassociate_route_table_request.py` |

