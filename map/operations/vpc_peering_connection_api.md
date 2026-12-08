<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcPeeringConnectionApi — operations

Accessor: `client.vpc_peering_connection_api` · Source: `amazon_ec2/apis/vpc_peering_connection_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_peering_connection_api.accept_vpc_peering_connection

- **Route**: `POST /?Action=AcceptVpcPeeringConnection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_vpc_peering_connection(body: ActionAcceptVpcPeeringConnectionRequest | ActionAcceptVpcPeeringConnectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAcceptVpcPeeringConnectionRequest` | `amazon_ec2/models/action_accept_vpc_peering_connection_request.py` |
| `ActionAcceptVpcPeeringConnectionRequestDict` | `amazon_ec2/models/action_accept_vpc_peering_connection_request.py` |

### client.vpc_peering_connection_api.create_vpc_peering_connection

- **Route**: `POST /?Action=CreateVpcPeeringConnection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpc_peering_connection(body: ActionCreateVpcPeeringConnectionRequest | ActionCreateVpcPeeringConnectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVpcPeeringConnectionRequest` | `amazon_ec2/models/action_create_vpc_peering_connection_request.py` |
| `ActionCreateVpcPeeringConnectionRequestDict` | `amazon_ec2/models/action_create_vpc_peering_connection_request.py` |

### client.vpc_peering_connection_api.delete_vpc_peering_connection

- **Route**: `POST /?Action=DeleteVpcPeeringConnection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpc_peering_connection(body: ActionDeleteVpcPeeringConnectionRequest | ActionDeleteVpcPeeringConnectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVpcPeeringConnectionRequest` | `amazon_ec2/models/action_delete_vpc_peering_connection_request.py` |
| `ActionDeleteVpcPeeringConnectionRequestDict` | `amazon_ec2/models/action_delete_vpc_peering_connection_request.py` |

### client.vpc_peering_connection_api.describe_vpc_peering_connections

- **Route**: `POST /?Action=DescribeVpcPeeringConnections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_peering_connections(body: ActionDescribeVpcPeeringConnectionsRequest | ActionDescribeVpcPeeringConnectionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcPeeringConnectionsRequest` | `amazon_ec2/models/action_describe_vpc_peering_connections_request.py` |
| `ActionDescribeVpcPeeringConnectionsRequestDict` | `amazon_ec2/models/action_describe_vpc_peering_connections_request.py` |

### client.vpc_peering_connection_api.reject_vpc_peering_connection

- **Route**: `POST /?Action=RejectVpcPeeringConnection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_vpc_peering_connection(body: ActionRejectVpcPeeringConnectionRequest | ActionRejectVpcPeeringConnectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRejectVpcPeeringConnectionRequest` | `amazon_ec2/models/action_reject_vpc_peering_connection_request.py` |
| `ActionRejectVpcPeeringConnectionRequestDict` | `amazon_ec2/models/action_reject_vpc_peering_connection_request.py` |

