<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamPoolApi — operations

Accessor: `client.ipam_pool_api` · Source: `amazon_ec2/apis/ipam_pool_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_pool_api.create_ipam_pool

- **Route**: `POST /?Action=CreateIpamPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ipam_pool(body: ActionCreateIpamPoolRequest | ActionCreateIpamPoolRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateIpamPoolRequest` | `amazon_ec2/models/action_create_ipam_pool_request.py` |
| `ActionCreateIpamPoolRequestDict` | `amazon_ec2/models/action_create_ipam_pool_request.py` |

### client.ipam_pool_api.delete_ipam_pool

- **Route**: `POST /?Action=DeleteIpamPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ipam_pool(body: ActionDeleteIpamPoolRequest | ActionDeleteIpamPoolRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteIpamPoolRequest` | `amazon_ec2/models/action_delete_ipam_pool_request.py` |
| `ActionDeleteIpamPoolRequestDict` | `amazon_ec2/models/action_delete_ipam_pool_request.py` |

### client.ipam_pool_api.describe_ipam_pools

- **Route**: `POST /?Action=DescribeIpamPools`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipam_pools(body: ActionDescribeIpamPoolsRequest | ActionDescribeIpamPoolsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamPoolsRequest` | `amazon_ec2/models/action_describe_ipam_pools_request.py` |
| `ActionDescribeIpamPoolsRequestDict` | `amazon_ec2/models/action_describe_ipam_pools_request.py` |

### client.ipam_pool_api.modify_ipam_pool

- **Route**: `POST /?Action=ModifyIpamPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_ipam_pool(body: ActionModifyIpamPoolRequest | ActionModifyIpamPoolRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIpamPoolRequest` | `amazon_ec2/models/action_modify_ipam_pool_request.py` |
| `ActionModifyIpamPoolRequestDict` | `amazon_ec2/models/action_modify_ipam_pool_request.py` |

