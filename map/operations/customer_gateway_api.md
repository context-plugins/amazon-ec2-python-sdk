<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomerGatewayApi — operations

Accessor: `client.customer_gateway_api` · Source: `amazon_ec2/apis/customer_gateway_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.customer_gateway_api.create_customer_gateway

- **Route**: `POST /?Action=CreateCustomerGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_customer_gateway(body: ActionCreateCustomerGatewayRequest | ActionCreateCustomerGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateCustomerGatewayRequest` | `amazon_ec2/models/action_create_customer_gateway_request.py` |
| `ActionCreateCustomerGatewayRequestDict` | `amazon_ec2/models/action_create_customer_gateway_request.py` |

### client.customer_gateway_api.delete_customer_gateway

- **Route**: `POST /?Action=DeleteCustomerGateway`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_customer_gateway(body: ActionDeleteCustomerGatewayRequest | ActionDeleteCustomerGatewayRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteCustomerGatewayRequest` | `amazon_ec2/models/action_delete_customer_gateway_request.py` |
| `ActionDeleteCustomerGatewayRequestDict` | `amazon_ec2/models/action_delete_customer_gateway_request.py` |

### client.customer_gateway_api.describe_customer_gateways

- **Route**: `POST /?Action=DescribeCustomerGateways`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_customer_gateways(body: ActionDescribeCustomerGatewaysRequest | ActionDescribeCustomerGatewaysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCustomerGatewaysRequest` | `amazon_ec2/models/action_describe_customer_gateways_request.py` |
| `ActionDescribeCustomerGatewaysRequestDict` | `amazon_ec2/models/action_describe_customer_gateways_request.py` |

