<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcEndpointApi — operations

Accessor: `client.vpc_endpoint_api` · Source: `amazon_ec2/apis/vpc_endpoint_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_endpoint_api.create_vpc_endpoint

- **Route**: `POST /?Action=CreateVpcEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpc_endpoint(body: ActionCreateVpcEndpointRequest | ActionCreateVpcEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVpcEndpointRequest` | `amazon_ec2/models/action_create_vpc_endpoint_request.py` |
| `ActionCreateVpcEndpointRequestDict` | `amazon_ec2/models/action_create_vpc_endpoint_request.py` |

### client.vpc_endpoint_api.delete_vpc_endpoints

- **Route**: `POST /?Action=DeleteVpcEndpoints`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpc_endpoints(body: ActionDeleteVpcEndpointsRequest | ActionDeleteVpcEndpointsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVpcEndpointsRequest` | `amazon_ec2/models/action_delete_vpc_endpoints_request.py` |
| `ActionDeleteVpcEndpointsRequestDict` | `amazon_ec2/models/action_delete_vpc_endpoints_request.py` |

### client.vpc_endpoint_api.describe_vpc_endpoints

- **Route**: `POST /?Action=DescribeVpcEndpoints`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_endpoints(body: ActionDescribeVpcEndpointsRequest | ActionDescribeVpcEndpointsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcEndpointsRequest` | `amazon_ec2/models/action_describe_vpc_endpoints_request.py` |
| `ActionDescribeVpcEndpointsRequestDict` | `amazon_ec2/models/action_describe_vpc_endpoints_request.py` |

### client.vpc_endpoint_api.modify_vpc_endpoint

- **Route**: `POST /?Action=ModifyVpcEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_endpoint(body: ActionModifyVpcEndpointRequest | ActionModifyVpcEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcEndpointRequest` | `amazon_ec2/models/action_modify_vpc_endpoint_request.py` |
| `ActionModifyVpcEndpointRequestDict` | `amazon_ec2/models/action_modify_vpc_endpoint_request.py` |

