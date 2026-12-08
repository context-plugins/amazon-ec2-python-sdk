<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClientVpnRouteApi — operations

Accessor: `client.client_vpn_route_api` · Source: `amazon_ec2/apis/client_vpn_route_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.client_vpn_route_api.create_client_vpn_route

- **Route**: `POST /?Action=CreateClientVpnRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_client_vpn_route(body: ActionCreateClientVpnRouteRequest | ActionCreateClientVpnRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateClientVpnRouteRequest` | `amazon_ec2/models/action_create_client_vpn_route_request.py` |
| `ActionCreateClientVpnRouteRequestDict` | `amazon_ec2/models/action_create_client_vpn_route_request.py` |

### client.client_vpn_route_api.delete_client_vpn_route

- **Route**: `POST /?Action=DeleteClientVpnRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_client_vpn_route(body: ActionDeleteClientVpnRouteRequest | ActionDeleteClientVpnRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteClientVpnRouteRequest` | `amazon_ec2/models/action_delete_client_vpn_route_request.py` |
| `ActionDeleteClientVpnRouteRequestDict` | `amazon_ec2/models/action_delete_client_vpn_route_request.py` |

### client.client_vpn_route_api.describe_client_vpn_routes

- **Route**: `POST /?Action=DescribeClientVpnRoutes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_client_vpn_routes(body: ActionDescribeClientVpnRoutesRequest | ActionDescribeClientVpnRoutesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeClientVpnRoutesRequest` | `amazon_ec2/models/action_describe_client_vpn_routes_request.py` |
| `ActionDescribeClientVpnRoutesRequestDict` | `amazon_ec2/models/action_describe_client_vpn_routes_request.py` |

