<!-- Generated file — do not edit; regenerated with the SDK. -->

# InstanceConnectEndpoint — operations

Accessor: `client.instance_connect_endpoint` · Source: `amazon_ec2/apis/instance_connect_endpoint.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instance_connect_endpoint.create_instance_connect_endpoint

- **Route**: `POST /?Action=CreateInstanceConnectEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_instance_connect_endpoint(body: ActionCreateInstanceConnectEndpointRequest | ActionCreateInstanceConnectEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateInstanceConnectEndpointRequest` | `amazon_ec2/models/action_create_instance_connect_endpoint_request.py` |
| `ActionCreateInstanceConnectEndpointRequestDict` | `amazon_ec2/models/action_create_instance_connect_endpoint_request.py` |

### client.instance_connect_endpoint.delete_instance_connect_endpoint

- **Route**: `POST /?Action=DeleteInstanceConnectEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_instance_connect_endpoint(body: ActionDeleteInstanceConnectEndpointRequest | ActionDeleteInstanceConnectEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteInstanceConnectEndpointRequest` | `amazon_ec2/models/action_delete_instance_connect_endpoint_request.py` |
| `ActionDeleteInstanceConnectEndpointRequestDict` | `amazon_ec2/models/action_delete_instance_connect_endpoint_request.py` |

### client.instance_connect_endpoint.describe_instance_connect_endpoints

- **Route**: `POST /?Action=DescribeInstanceConnectEndpoints`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_connect_endpoints(body: ActionDescribeInstanceConnectEndpointsRequest | ActionDescribeInstanceConnectEndpointsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceConnectEndpointsRequest` | `amazon_ec2/models/action_describe_instance_connect_endpoints_request.py` |
| `ActionDescribeInstanceConnectEndpointsRequestDict` | `amazon_ec2/models/action_describe_instance_connect_endpoints_request.py` |

### client.instance_connect_endpoint.modify_instance_connect_endpoint

- **Route**: `POST /?Action=ModifyInstanceConnectEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_connect_endpoint(body: ActionModifyInstanceConnectEndpointRequest | ActionModifyInstanceConnectEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstanceConnectEndpointRequest` | `amazon_ec2/models/action_modify_instance_connect_endpoint_request.py` |
| `ActionModifyInstanceConnectEndpointRequestDict` | `amazon_ec2/models/action_modify_instance_connect_endpoint_request.py` |

