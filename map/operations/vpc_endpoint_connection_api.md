<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcEndpointConnectionApi — operations

Accessor: `client.vpc_endpoint_connection_api` · Source: `amazon_ec2/apis/vpc_endpoint_connection_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_endpoint_connection_api.accept_vpc_endpoint_connections

- **Route**: `POST /?Action=AcceptVpcEndpointConnections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_vpc_endpoint_connections(body: ActionAcceptVpcEndpointConnectionsRequest | ActionAcceptVpcEndpointConnectionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAcceptVpcEndpointConnectionsRequest` | `amazon_ec2/models/action_accept_vpc_endpoint_connections_request.py` |
| `ActionAcceptVpcEndpointConnectionsRequestDict` | `amazon_ec2/models/action_accept_vpc_endpoint_connections_request.py` |

### client.vpc_endpoint_connection_api.describe_vpc_endpoint_connections

- **Route**: `POST /?Action=DescribeVpcEndpointConnections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_endpoint_connections(body: ActionDescribeVpcEndpointConnectionsRequest | ActionDescribeVpcEndpointConnectionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcEndpointConnectionsRequest` | `amazon_ec2/models/action_describe_vpc_endpoint_connections_request.py` |
| `ActionDescribeVpcEndpointConnectionsRequestDict` | `amazon_ec2/models/action_describe_vpc_endpoint_connections_request.py` |

### client.vpc_endpoint_connection_api.reject_vpc_endpoint_connections

- **Route**: `POST /?Action=RejectVpcEndpointConnections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_vpc_endpoint_connections(body: ActionRejectVpcEndpointConnectionsRequest | ActionRejectVpcEndpointConnectionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRejectVpcEndpointConnectionsRequest` | `amazon_ec2/models/action_reject_vpc_endpoint_connections_request.py` |
| `ActionRejectVpcEndpointConnectionsRequestDict` | `amazon_ec2/models/action_reject_vpc_endpoint_connections_request.py` |

