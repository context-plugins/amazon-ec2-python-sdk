<!-- Generated file — do not edit; regenerated with the SDK. -->

# CarrierGatewayApi — operations

Accessor: `client.carrier_gateway_api` · Source: `amazon_ec2/apis/carrier_gateway_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.carrier_gateway_api.create_carrier_gateway

- **Route**: `POST /?Action=CreateCarrierGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_carrier_gateway(body: ActionCreateCarrierGatewayRequest | ActionCreateCarrierGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateCarrierGatewayRequest` | `amazon_ec2/models/action_create_carrier_gateway_request.py` |
| `ActionCreateCarrierGatewayRequestDict` | `amazon_ec2/models/action_create_carrier_gateway_request.py` |

### client.carrier_gateway_api.delete_carrier_gateway

- **Route**: `POST /?Action=DeleteCarrierGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_carrier_gateway(body: ActionDeleteCarrierGatewayRequest | ActionDeleteCarrierGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteCarrierGatewayRequest` | `amazon_ec2/models/action_delete_carrier_gateway_request.py` |
| `ActionDeleteCarrierGatewayRequestDict` | `amazon_ec2/models/action_delete_carrier_gateway_request.py` |

### client.carrier_gateway_api.describe_carrier_gateways

- **Route**: `POST /?Action=DescribeCarrierGateways`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_carrier_gateways(body: ActionDescribeCarrierGatewaysRequest | ActionDescribeCarrierGatewaysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCarrierGatewaysRequest` | `amazon_ec2/models/action_describe_carrier_gateways_request.py` |
| `ActionDescribeCarrierGatewaysRequestDict` | `amazon_ec2/models/action_describe_carrier_gateways_request.py` |

