<!-- Generated file — do not edit; regenerated with the SDK. -->

# NatGatewayApi — operations

Accessor: `client.nat_gateway_api` · Source: `amazon_ec2/apis/nat_gateway_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.nat_gateway_api.create_nat_gateway

- **Route**: `POST /?Action=CreateNatGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_nat_gateway(body: ActionCreateNatGatewayRequest | ActionCreateNatGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateNatGatewayRequest` | `amazon_ec2/models/action_create_nat_gateway_request.py` |
| `ActionCreateNatGatewayRequestDict` | `amazon_ec2/models/action_create_nat_gateway_request.py` |

### client.nat_gateway_api.delete_nat_gateway

- **Route**: `POST /?Action=DeleteNatGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_nat_gateway(body: ActionDeleteNatGatewayRequest | ActionDeleteNatGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteNatGatewayRequest` | `amazon_ec2/models/action_delete_nat_gateway_request.py` |
| `ActionDeleteNatGatewayRequestDict` | `amazon_ec2/models/action_delete_nat_gateway_request.py` |

### client.nat_gateway_api.describe_nat_gateways

- **Route**: `POST /?Action=DescribeNatGateways`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_nat_gateways(body: ActionDescribeNatGatewaysRequest | ActionDescribeNatGatewaysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeNatGatewaysRequest` | `amazon_ec2/models/action_describe_nat_gateways_request.py` |
| `ActionDescribeNatGatewaysRequestDict` | `amazon_ec2/models/action_describe_nat_gateways_request.py` |

