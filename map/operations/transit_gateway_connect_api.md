<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayConnectApi — operations

Accessor: `client.transit_gateway_connect_api` · Source: `amazon_ec2/apis/transit_gateway_connect_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_connect_api.create_transit_gateway_connect

- **Route**: `POST /?Action=CreateTransitGatewayConnect`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_connect(body: ActionCreateTransitGatewayConnectRequest | ActionCreateTransitGatewayConnectRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayConnectRequest` | `amazon_ec2/models/action_create_transit_gateway_connect_request.py` |
| `ActionCreateTransitGatewayConnectRequestDict` | `amazon_ec2/models/action_create_transit_gateway_connect_request.py` |

### client.transit_gateway_connect_api.delete_transit_gateway_connect

- **Route**: `POST /?Action=DeleteTransitGatewayConnect`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_connect(body: ActionDeleteTransitGatewayConnectRequest | ActionDeleteTransitGatewayConnectRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayConnectRequest` | `amazon_ec2/models/action_delete_transit_gateway_connect_request.py` |
| `ActionDeleteTransitGatewayConnectRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_connect_request.py` |

### client.transit_gateway_connect_api.describe_transit_gateway_connects

- **Route**: `POST /?Action=DescribeTransitGatewayConnects`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_transit_gateway_connects(body: ActionDescribeTransitGatewayConnectsRequest | ActionDescribeTransitGatewayConnectsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTransitGatewayConnectsRequest` | `amazon_ec2/models/action_describe_transit_gateway_connects_request.py` |
| `ActionDescribeTransitGatewayConnectsRequestDict` | `amazon_ec2/models/action_describe_transit_gateway_connects_request.py` |

