<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamPoolAllocationApi — operations

Accessor: `client.ipam_pool_allocation_api` · Source: `amazon_ec2/apis/ipam_pool_allocation_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_pool_allocation_api.describe_ipam_pool_allocations

- **Route**: `POST /?Action=DescribeIpamPoolAllocations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipam_pool_allocations(body: ActionDescribeIpamPoolAllocationsRequest | ActionDescribeIpamPoolAllocationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamPoolAllocationsRequest` | `amazon_ec2/models/action_describe_ipam_pool_allocations_request.py` |
| `ActionDescribeIpamPoolAllocationsRequestDict` | `amazon_ec2/models/action_describe_ipam_pool_allocations_request.py` |

### client.ipam_pool_allocation_api.get_ipam_pool_allocations

- **Route**: `POST /?Action=GetIpamPoolAllocations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_pool_allocations(body: ActionGetIpamPoolAllocationsRequest | ActionGetIpamPoolAllocationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamPoolAllocationsRequest` | `amazon_ec2/models/action_get_ipam_pool_allocations_request.py` |
| `ActionGetIpamPoolAllocationsRequestDict` | `amazon_ec2/models/action_get_ipam_pool_allocations_request.py` |

### client.ipam_pool_allocation_api.modify_ipam_pool_allocation

- **Route**: `POST /?Action=ModifyIpamPoolAllocation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_ipam_pool_allocation(body: ActionModifyIpamPoolAllocationRequest | ActionModifyIpamPoolAllocationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIpamPoolAllocationRequest` | `amazon_ec2/models/action_modify_ipam_pool_allocation_request.py` |
| `ActionModifyIpamPoolAllocationRequestDict` | `amazon_ec2/models/action_modify_ipam_pool_allocation_request.py` |

