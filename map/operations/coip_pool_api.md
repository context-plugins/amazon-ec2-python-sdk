<!-- Generated file — do not edit; regenerated with the SDK. -->

# CoipPoolApi — operations

Accessor: `client.coip_pool_api` · Source: `amazon_ec2/apis/coip_pool_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.coip_pool_api.create_coip_pool

- **Route**: `POST /?Action=CreateCoipPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_coip_pool(body: ActionCreateCoipPoolRequest | ActionCreateCoipPoolRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateCoipPoolRequest` | `amazon_ec2/models/action_create_coip_pool_request.py` |
| `ActionCreateCoipPoolRequestDict` | `amazon_ec2/models/action_create_coip_pool_request.py` |

### client.coip_pool_api.delete_coip_pool

- **Route**: `POST /?Action=DeleteCoipPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_coip_pool(body: ActionDeleteCoipPoolRequest | ActionDeleteCoipPoolRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteCoipPoolRequest` | `amazon_ec2/models/action_delete_coip_pool_request.py` |
| `ActionDeleteCoipPoolRequestDict` | `amazon_ec2/models/action_delete_coip_pool_request.py` |

### client.coip_pool_api.describe_coip_pools

- **Route**: `POST /?Action=DescribeCoipPools`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_coip_pools(body: ActionDescribeCoipPoolsRequest | ActionDescribeCoipPoolsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCoipPoolsRequest` | `amazon_ec2/models/action_describe_coip_pools_request.py` |
| `ActionDescribeCoipPoolsRequestDict` | `amazon_ec2/models/action_describe_coip_pools_request.py` |

