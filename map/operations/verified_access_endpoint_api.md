<!-- Generated file — do not edit; regenerated with the SDK. -->

# VerifiedAccessEndpointApi — operations

Accessor: `client.verified_access_endpoint_api` · Source: `amazon_ec2/apis/verified_access_endpoint_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.verified_access_endpoint_api.create_verified_access_endpoint

- **Route**: `POST /?Action=CreateVerifiedAccessEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_verified_access_endpoint(body: ActionCreateVerifiedAccessEndpointRequest | ActionCreateVerifiedAccessEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVerifiedAccessEndpointRequest` | `amazon_ec2/models/action_create_verified_access_endpoint_request.py` |
| `ActionCreateVerifiedAccessEndpointRequestDict` | `amazon_ec2/models/action_create_verified_access_endpoint_request.py` |

### client.verified_access_endpoint_api.delete_verified_access_endpoint

- **Route**: `POST /?Action=DeleteVerifiedAccessEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_verified_access_endpoint(body: ActionDeleteVerifiedAccessEndpointRequest | ActionDeleteVerifiedAccessEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVerifiedAccessEndpointRequest` | `amazon_ec2/models/action_delete_verified_access_endpoint_request.py` |
| `ActionDeleteVerifiedAccessEndpointRequestDict` | `amazon_ec2/models/action_delete_verified_access_endpoint_request.py` |

### client.verified_access_endpoint_api.describe_verified_access_endpoints

- **Route**: `POST /?Action=DescribeVerifiedAccessEndpoints`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_verified_access_endpoints(body: ActionDescribeVerifiedAccessEndpointsRequest | ActionDescribeVerifiedAccessEndpointsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVerifiedAccessEndpointsRequest` | `amazon_ec2/models/action_describe_verified_access_endpoints_request.py` |
| `ActionDescribeVerifiedAccessEndpointsRequestDict` | `amazon_ec2/models/action_describe_verified_access_endpoints_request.py` |

### client.verified_access_endpoint_api.modify_verified_access_endpoint

- **Route**: `POST /?Action=ModifyVerifiedAccessEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_verified_access_endpoint(body: ActionModifyVerifiedAccessEndpointRequest | ActionModifyVerifiedAccessEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVerifiedAccessEndpointRequest` | `amazon_ec2/models/action_modify_verified_access_endpoint_request.py` |
| `ActionModifyVerifiedAccessEndpointRequestDict` | `amazon_ec2/models/action_modify_verified_access_endpoint_request.py` |

