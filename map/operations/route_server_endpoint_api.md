<!-- Generated file — do not edit; regenerated with the SDK. -->

# RouteServerEndpointApi — operations

Accessor: `client.route_server_endpoint_api` · Source: `amazon_ec2/apis/route_server_endpoint_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.route_server_endpoint_api.create_route_server_endpoint

- **Route**: `POST /?Action=CreateRouteServerEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_route_server_endpoint(body: ActionCreateRouteServerEndpointRequest | ActionCreateRouteServerEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateRouteServerEndpointRequest` | `amazon_ec2/models/action_create_route_server_endpoint_request.py` |
| `ActionCreateRouteServerEndpointRequestDict` | `amazon_ec2/models/action_create_route_server_endpoint_request.py` |

### client.route_server_endpoint_api.delete_route_server_endpoint

- **Route**: `POST /?Action=DeleteRouteServerEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_route_server_endpoint(body: ActionDeleteRouteServerEndpointRequest | ActionDeleteRouteServerEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteRouteServerEndpointRequest` | `amazon_ec2/models/action_delete_route_server_endpoint_request.py` |
| `ActionDeleteRouteServerEndpointRequestDict` | `amazon_ec2/models/action_delete_route_server_endpoint_request.py` |

### client.route_server_endpoint_api.describe_route_server_endpoints

- **Route**: `POST /?Action=DescribeRouteServerEndpoints`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_route_server_endpoints(body: ActionDescribeRouteServerEndpointsRequest | ActionDescribeRouteServerEndpointsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeRouteServerEndpointsRequest` | `amazon_ec2/models/action_describe_route_server_endpoints_request.py` |
| `ActionDescribeRouteServerEndpointsRequestDict` | `amazon_ec2/models/action_describe_route_server_endpoints_request.py` |

