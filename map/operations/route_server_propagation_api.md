<!-- Generated file — do not edit; regenerated with the SDK. -->

# RouteServerPropagationApi — operations

Accessor: `client.route_server_propagation_api` · Source: `amazon_ec2/apis/route_server_propagation_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.route_server_propagation_api.disable_route_server_propagation

- **Route**: `POST /?Action=DisableRouteServerPropagation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_route_server_propagation(body: ActionDisableRouteServerPropagationRequest | ActionDisableRouteServerPropagationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableRouteServerPropagationRequest` | `amazon_ec2/models/action_disable_route_server_propagation_request.py` |
| `ActionDisableRouteServerPropagationRequestDict` | `amazon_ec2/models/action_disable_route_server_propagation_request.py` |

### client.route_server_propagation_api.enable_route_server_propagation

- **Route**: `POST /?Action=EnableRouteServerPropagation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_route_server_propagation(body: ActionEnableRouteServerPropagationRequest | ActionEnableRouteServerPropagationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableRouteServerPropagationRequest` | `amazon_ec2/models/action_enable_route_server_propagation_request.py` |
| `ActionEnableRouteServerPropagationRequestDict` | `amazon_ec2/models/action_enable_route_server_propagation_request.py` |

### client.route_server_propagation_api.get_route_server_propagations

- **Route**: `POST /?Action=GetRouteServerPropagations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_route_server_propagations(body: ActionGetRouteServerPropagationsRequest | ActionGetRouteServerPropagationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetRouteServerPropagationsRequest` | `amazon_ec2/models/action_get_route_server_propagations_request.py` |
| `ActionGetRouteServerPropagationsRequestDict` | `amazon_ec2/models/action_get_route_server_propagations_request.py` |

