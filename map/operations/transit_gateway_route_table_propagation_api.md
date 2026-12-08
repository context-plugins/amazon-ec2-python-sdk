<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayRouteTablePropagationApi — operations

Accessor: `client.transit_gateway_route_table_propagation_api` · Source: `amazon_ec2/apis/transit_gateway_route_table_propagation_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_route_table_propagation_api.disable_transit_gateway_route_table_propagation

- **Route**: `POST /?Action=DisableTransitGatewayRouteTablePropagation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_transit_gateway_route_table_propagation(body: ActionDisableTransitGatewayRouteTablePropagationRequest | ActionDisableTransitGatewayRouteTablePropagationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableTransitGatewayRouteTablePropagationRequest` | `amazon_ec2/models/action_disable_transit_gateway_route_table_propagation_request.py` |
| `ActionDisableTransitGatewayRouteTablePropagationRequestDict` | `amazon_ec2/models/action_disable_transit_gateway_route_table_propagation_request.py` |

### client.transit_gateway_route_table_propagation_api.enable_transit_gateway_route_table_propagation

- **Route**: `POST /?Action=EnableTransitGatewayRouteTablePropagation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_transit_gateway_route_table_propagation(body: ActionEnableTransitGatewayRouteTablePropagationRequest | ActionEnableTransitGatewayRouteTablePropagationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableTransitGatewayRouteTablePropagationRequest` | `amazon_ec2/models/action_enable_transit_gateway_route_table_propagation_request.py` |
| `ActionEnableTransitGatewayRouteTablePropagationRequestDict` | `amazon_ec2/models/action_enable_transit_gateway_route_table_propagation_request.py` |

### client.transit_gateway_route_table_propagation_api.get_transit_gateway_route_table_propagations

- **Route**: `POST /?Action=GetTransitGatewayRouteTablePropagations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_transit_gateway_route_table_propagations(body: ActionGetTransitGatewayRouteTablePropagationsRequest | ActionGetTransitGatewayRouteTablePropagationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetTransitGatewayRouteTablePropagationsRequest` | `amazon_ec2/models/action_get_transit_gateway_route_table_propagations_request.py` |
| `ActionGetTransitGatewayRouteTablePropagationsRequestDict` | `amazon_ec2/models/action_get_transit_gateway_route_table_propagations_request.py` |

