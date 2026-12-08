<!-- Generated file — do not edit; regenerated with the SDK. -->

# InternetGatewayApi — operations

Accessor: `client.internet_gateway_api` · Source: `amazon_ec2/apis/internet_gateway_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.internet_gateway_api.attach_internet_gateway

- **Route**: `POST /?Action=AttachInternetGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_internet_gateway(body: ActionAttachInternetGatewayRequest | ActionAttachInternetGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAttachInternetGatewayRequest` | `amazon_ec2/models/action_attach_internet_gateway_request.py` |
| `ActionAttachInternetGatewayRequestDict` | `amazon_ec2/models/action_attach_internet_gateway_request.py` |

### client.internet_gateway_api.create_internet_gateway

- **Route**: `POST /?Action=CreateInternetGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_internet_gateway(body: ActionCreateInternetGatewayRequest | ActionCreateInternetGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateInternetGatewayRequest` | `amazon_ec2/models/action_create_internet_gateway_request.py` |
| `ActionCreateInternetGatewayRequestDict` | `amazon_ec2/models/action_create_internet_gateway_request.py` |

### client.internet_gateway_api.delete_internet_gateway

- **Route**: `POST /?Action=DeleteInternetGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_internet_gateway(body: ActionDeleteInternetGatewayRequest | ActionDeleteInternetGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteInternetGatewayRequest` | `amazon_ec2/models/action_delete_internet_gateway_request.py` |
| `ActionDeleteInternetGatewayRequestDict` | `amazon_ec2/models/action_delete_internet_gateway_request.py` |

### client.internet_gateway_api.describe_internet_gateways

- **Route**: `POST /?Action=DescribeInternetGateways`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_internet_gateways(body: ActionDescribeInternetGatewaysRequest | ActionDescribeInternetGatewaysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInternetGatewaysRequest` | `amazon_ec2/models/action_describe_internet_gateways_request.py` |
| `ActionDescribeInternetGatewaysRequestDict` | `amazon_ec2/models/action_describe_internet_gateways_request.py` |

### client.internet_gateway_api.detach_internet_gateway

- **Route**: `POST /?Action=DetachInternetGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_internet_gateway(body: ActionDetachInternetGatewayRequest | ActionDetachInternetGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDetachInternetGatewayRequest` | `amazon_ec2/models/action_detach_internet_gateway_request.py` |
| `ActionDetachInternetGatewayRequestDict` | `amazon_ec2/models/action_detach_internet_gateway_request.py` |

