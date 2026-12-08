<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpnGatewayApi — operations

Accessor: `client.vpn_gateway_api` · Source: `amazon_ec2/apis/vpn_gateway_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpn_gateway_api.attach_vpn_gateway

- **Route**: `POST /?Action=AttachVpnGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_vpn_gateway(body: ActionAttachVpnGatewayRequest | ActionAttachVpnGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAttachVpnGatewayRequest` | `amazon_ec2/models/action_attach_vpn_gateway_request.py` |
| `ActionAttachVpnGatewayRequestDict` | `amazon_ec2/models/action_attach_vpn_gateway_request.py` |

### client.vpn_gateway_api.create_vpn_gateway

- **Route**: `POST /?Action=CreateVpnGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpn_gateway(body: ActionCreateVpnGatewayRequest | ActionCreateVpnGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVpnGatewayRequest` | `amazon_ec2/models/action_create_vpn_gateway_request.py` |
| `ActionCreateVpnGatewayRequestDict` | `amazon_ec2/models/action_create_vpn_gateway_request.py` |

### client.vpn_gateway_api.delete_vpn_gateway

- **Route**: `POST /?Action=DeleteVpnGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpn_gateway(body: ActionDeleteVpnGatewayRequest | ActionDeleteVpnGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVpnGatewayRequest` | `amazon_ec2/models/action_delete_vpn_gateway_request.py` |
| `ActionDeleteVpnGatewayRequestDict` | `amazon_ec2/models/action_delete_vpn_gateway_request.py` |

### client.vpn_gateway_api.describe_vpn_gateways

- **Route**: `POST /?Action=DescribeVpnGateways`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpn_gateways(body: ActionDescribeVpnGatewaysRequest | ActionDescribeVpnGatewaysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpnGatewaysRequest` | `amazon_ec2/models/action_describe_vpn_gateways_request.py` |
| `ActionDescribeVpnGatewaysRequestDict` | `amazon_ec2/models/action_describe_vpn_gateways_request.py` |

### client.vpn_gateway_api.detach_vpn_gateway

- **Route**: `POST /?Action=DetachVpnGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_vpn_gateway(body: ActionDetachVpnGatewayRequest | ActionDetachVpnGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDetachVpnGatewayRequest` | `amazon_ec2/models/action_detach_vpn_gateway_request.py` |
| `ActionDetachVpnGatewayRequestDict` | `amazon_ec2/models/action_detach_vpn_gateway_request.py` |

