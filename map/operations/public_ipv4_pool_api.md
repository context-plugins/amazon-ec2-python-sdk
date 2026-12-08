<!-- Generated file — do not edit; regenerated with the SDK. -->

# PublicIpv4PoolApi — operations

Accessor: `client.public_ipv4_pool_api` · Source: `amazon_ec2/apis/public_ipv4_pool_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.public_ipv4_pool_api.create_public_ipv4_pool

- **Route**: `POST /?Action=CreatePublicIpv4Pool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_public_ipv4_pool(body: ActionCreatePublicIpv4PoolRequest | ActionCreatePublicIpv4PoolRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreatePublicIpv4PoolRequest` | `amazon_ec2/models/action_create_public_ipv4_pool_request.py` |
| `ActionCreatePublicIpv4PoolRequestDict` | `amazon_ec2/models/action_create_public_ipv4_pool_request.py` |

### client.public_ipv4_pool_api.delete_public_ipv4_pool

- **Route**: `POST /?Action=DeletePublicIpv4Pool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_public_ipv4_pool(body: ActionDeletePublicIpv4PoolRequest | ActionDeletePublicIpv4PoolRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeletePublicIpv4PoolRequest` | `amazon_ec2/models/action_delete_public_ipv4_pool_request.py` |
| `ActionDeletePublicIpv4PoolRequestDict` | `amazon_ec2/models/action_delete_public_ipv4_pool_request.py` |

### client.public_ipv4_pool_api.describe_public_ipv4_pools

- **Route**: `POST /?Action=DescribePublicIpv4Pools`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_public_ipv4_pools(body: ActionDescribePublicIpv4PoolsRequest | ActionDescribePublicIpv4PoolsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribePublicIpv4PoolsRequest` | `amazon_ec2/models/action_describe_public_ipv4_pools_request.py` |
| `ActionDescribePublicIpv4PoolsRequestDict` | `amazon_ec2/models/action_describe_public_ipv4_pools_request.py` |

