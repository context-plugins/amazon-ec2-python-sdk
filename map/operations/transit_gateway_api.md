<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayApi — operations

Accessor: `client.transit_gateway_api` · Source: `amazon_ec2/apis/transit_gateway_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_api.create_transit_gateway

- **Route**: `POST /?Action=CreateTransitGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway(body: ActionCreateTransitGatewayRequest | ActionCreateTransitGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayRequest` | `amazon_ec2/models/action_create_transit_gateway_request.py` |
| `ActionCreateTransitGatewayRequestDict` | `amazon_ec2/models/action_create_transit_gateway_request.py` |

### client.transit_gateway_api.delete_transit_gateway

- **Route**: `POST /?Action=DeleteTransitGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway(body: ActionDeleteTransitGatewayRequest | ActionDeleteTransitGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayRequest` | `amazon_ec2/models/action_delete_transit_gateway_request.py` |
| `ActionDeleteTransitGatewayRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_request.py` |

### client.transit_gateway_api.describe_transit_gateways

- **Route**: `POST /?Action=DescribeTransitGateways`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_transit_gateways(body: ActionDescribeTransitGatewaysRequest | ActionDescribeTransitGatewaysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTransitGatewaysRequest` | `amazon_ec2/models/action_describe_transit_gateways_request.py` |
| `ActionDescribeTransitGatewaysRequestDict` | `amazon_ec2/models/action_describe_transit_gateways_request.py` |

### client.transit_gateway_api.modify_transit_gateway

- **Route**: `POST /?Action=ModifyTransitGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_transit_gateway(body: ActionModifyTransitGatewayRequest | ActionModifyTransitGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyTransitGatewayRequest` | `amazon_ec2/models/action_modify_transit_gateway_request.py` |
| `ActionModifyTransitGatewayRequestDict` | `amazon_ec2/models/action_modify_transit_gateway_request.py` |

