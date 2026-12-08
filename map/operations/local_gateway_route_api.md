<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocalGatewayRouteApi — operations

Accessor: `client.local_gateway_route_api` · Source: `amazon_ec2/apis/local_gateway_route_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.local_gateway_route_api.create_local_gateway_route

- **Route**: `POST /?Action=CreateLocalGatewayRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_local_gateway_route(body: ActionCreateLocalGatewayRouteRequest | ActionCreateLocalGatewayRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateLocalGatewayRouteRequest` | `amazon_ec2/models/action_create_local_gateway_route_request.py` |
| `ActionCreateLocalGatewayRouteRequestDict` | `amazon_ec2/models/action_create_local_gateway_route_request.py` |

### client.local_gateway_route_api.delete_local_gateway_route

- **Route**: `POST /?Action=DeleteLocalGatewayRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_local_gateway_route(body: ActionDeleteLocalGatewayRouteRequest | ActionDeleteLocalGatewayRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteLocalGatewayRouteRequest` | `amazon_ec2/models/action_delete_local_gateway_route_request.py` |
| `ActionDeleteLocalGatewayRouteRequestDict` | `amazon_ec2/models/action_delete_local_gateway_route_request.py` |

### client.local_gateway_route_api.modify_local_gateway_route

- **Route**: `POST /?Action=ModifyLocalGatewayRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_local_gateway_route(body: ActionModifyLocalGatewayRouteRequest | ActionModifyLocalGatewayRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyLocalGatewayRouteRequest` | `amazon_ec2/models/action_modify_local_gateway_route_request.py` |
| `ActionModifyLocalGatewayRouteRequestDict` | `amazon_ec2/models/action_modify_local_gateway_route_request.py` |

### client.local_gateway_route_api.search_local_gateway_routes

- **Route**: `POST /?Action=SearchLocalGatewayRoutes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_local_gateway_routes(body: ActionSearchLocalGatewayRoutesRequest | ActionSearchLocalGatewayRoutesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionSearchLocalGatewayRoutesRequest` | `amazon_ec2/models/action_search_local_gateway_routes_request.py` |
| `ActionSearchLocalGatewayRoutesRequestDict` | `amazon_ec2/models/action_search_local_gateway_routes_request.py` |

