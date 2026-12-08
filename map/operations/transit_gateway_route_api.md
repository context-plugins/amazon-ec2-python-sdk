<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayRouteApi — operations

Accessor: `client.transit_gateway_route_api` · Source: `amazon_ec2/apis/transit_gateway_route_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_route_api.create_transit_gateway_route

- **Route**: `POST /?Action=CreateTransitGatewayRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_route(body: ActionCreateTransitGatewayRouteRequest | ActionCreateTransitGatewayRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayRouteRequest` | `amazon_ec2/models/action_create_transit_gateway_route_request.py` |
| `ActionCreateTransitGatewayRouteRequestDict` | `amazon_ec2/models/action_create_transit_gateway_route_request.py` |

### client.transit_gateway_route_api.delete_transit_gateway_route

- **Route**: `POST /?Action=DeleteTransitGatewayRoute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_route(body: ActionDeleteTransitGatewayRouteRequest | ActionDeleteTransitGatewayRouteRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayRouteRequest` | `amazon_ec2/models/action_delete_transit_gateway_route_request.py` |
| `ActionDeleteTransitGatewayRouteRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_route_request.py` |

### client.transit_gateway_route_api.export_transit_gateway_routes

- **Route**: `POST /?Action=ExportTransitGatewayRoutes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def export_transit_gateway_routes(body: ActionExportTransitGatewayRoutesRequest | ActionExportTransitGatewayRoutesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionExportTransitGatewayRoutesRequest` | `amazon_ec2/models/action_export_transit_gateway_routes_request.py` |
| `ActionExportTransitGatewayRoutesRequestDict` | `amazon_ec2/models/action_export_transit_gateway_routes_request.py` |

### client.transit_gateway_route_api.search_transit_gateway_routes

- **Route**: `POST /?Action=SearchTransitGatewayRoutes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_transit_gateway_routes(body: ActionSearchTransitGatewayRoutesRequest | ActionSearchTransitGatewayRoutesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionSearchTransitGatewayRoutesRequest` | `amazon_ec2/models/action_search_transit_gateway_routes_request.py` |
| `ActionSearchTransitGatewayRoutesRequestDict` | `amazon_ec2/models/action_search_transit_gateway_routes_request.py` |

