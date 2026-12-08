<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClientVpnEndpointApi — operations

Accessor: `client.client_vpn_endpoint_api` · Source: `amazon_ec2/apis/client_vpn_endpoint_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.client_vpn_endpoint_api.create_client_vpn_endpoint

- **Route**: `POST /?Action=CreateClientVpnEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_client_vpn_endpoint(body: ActionCreateClientVpnEndpointRequest | ActionCreateClientVpnEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateClientVpnEndpointRequest` | `amazon_ec2/models/action_create_client_vpn_endpoint_request.py` |
| `ActionCreateClientVpnEndpointRequestDict` | `amazon_ec2/models/action_create_client_vpn_endpoint_request.py` |

### client.client_vpn_endpoint_api.delete_client_vpn_endpoint

- **Route**: `POST /?Action=DeleteClientVpnEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_client_vpn_endpoint(body: ActionDeleteClientVpnEndpointRequest | ActionDeleteClientVpnEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteClientVpnEndpointRequest` | `amazon_ec2/models/action_delete_client_vpn_endpoint_request.py` |
| `ActionDeleteClientVpnEndpointRequestDict` | `amazon_ec2/models/action_delete_client_vpn_endpoint_request.py` |

### client.client_vpn_endpoint_api.describe_client_vpn_endpoints

- **Route**: `POST /?Action=DescribeClientVpnEndpoints`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_client_vpn_endpoints(body: ActionDescribeClientVpnEndpointsRequest | ActionDescribeClientVpnEndpointsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeClientVpnEndpointsRequest` | `amazon_ec2/models/action_describe_client_vpn_endpoints_request.py` |
| `ActionDescribeClientVpnEndpointsRequestDict` | `amazon_ec2/models/action_describe_client_vpn_endpoints_request.py` |

### client.client_vpn_endpoint_api.modify_client_vpn_endpoint

- **Route**: `POST /?Action=ModifyClientVpnEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_client_vpn_endpoint(body: ActionModifyClientVpnEndpointRequest | ActionModifyClientVpnEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyClientVpnEndpointRequest` | `amazon_ec2/models/action_modify_client_vpn_endpoint_request.py` |
| `ActionModifyClientVpnEndpointRequestDict` | `amazon_ec2/models/action_modify_client_vpn_endpoint_request.py` |

