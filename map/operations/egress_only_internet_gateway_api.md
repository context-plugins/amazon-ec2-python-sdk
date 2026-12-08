<!-- Generated file — do not edit; regenerated with the SDK. -->

# EgressOnlyInternetGatewayApi — operations

Accessor: `client.egress_only_internet_gateway_api` · Source: `amazon_ec2/apis/egress_only_internet_gateway_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.egress_only_internet_gateway_api.create_egress_only_internet_gateway

- **Route**: `POST /?Action=CreateEgressOnlyInternetGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_egress_only_internet_gateway(body: ActionCreateEgressOnlyInternetGatewayRequest | ActionCreateEgressOnlyInternetGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateEgressOnlyInternetGatewayRequest` | `amazon_ec2/models/action_create_egress_only_internet_gateway_request.py` |
| `ActionCreateEgressOnlyInternetGatewayRequestDict` | `amazon_ec2/models/action_create_egress_only_internet_gateway_request.py` |

### client.egress_only_internet_gateway_api.delete_egress_only_internet_gateway

- **Route**: `POST /?Action=DeleteEgressOnlyInternetGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_egress_only_internet_gateway(body: ActionDeleteEgressOnlyInternetGatewayRequest | ActionDeleteEgressOnlyInternetGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteEgressOnlyInternetGatewayRequest` | `amazon_ec2/models/action_delete_egress_only_internet_gateway_request.py` |
| `ActionDeleteEgressOnlyInternetGatewayRequestDict` | `amazon_ec2/models/action_delete_egress_only_internet_gateway_request.py` |

### client.egress_only_internet_gateway_api.describe_egress_only_internet_gateways

- **Route**: `POST /?Action=DescribeEgressOnlyInternetGateways`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_egress_only_internet_gateways(body: ActionDescribeEgressOnlyInternetGatewaysRequest | ActionDescribeEgressOnlyInternetGatewaysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeEgressOnlyInternetGatewaysRequest` | `amazon_ec2/models/action_describe_egress_only_internet_gateways_request.py` |
| `ActionDescribeEgressOnlyInternetGatewaysRequestDict` | `amazon_ec2/models/action_describe_egress_only_internet_gateways_request.py` |

