<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamScopeApi — operations

Accessor: `client.ipam_scope_api` · Source: `amazon_ec2/apis/ipam_scope_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_scope_api.create_ipam_scope

- **Route**: `POST /?Action=CreateIpamScope`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ipam_scope(body: ActionCreateIpamScopeRequest | ActionCreateIpamScopeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateIpamScopeRequest` | `amazon_ec2/models/action_create_ipam_scope_request.py` |
| `ActionCreateIpamScopeRequestDict` | `amazon_ec2/models/action_create_ipam_scope_request.py` |

### client.ipam_scope_api.delete_ipam_scope

- **Route**: `POST /?Action=DeleteIpamScope`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ipam_scope(body: ActionDeleteIpamScopeRequest | ActionDeleteIpamScopeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteIpamScopeRequest` | `amazon_ec2/models/action_delete_ipam_scope_request.py` |
| `ActionDeleteIpamScopeRequestDict` | `amazon_ec2/models/action_delete_ipam_scope_request.py` |

### client.ipam_scope_api.describe_ipam_scopes

- **Route**: `POST /?Action=DescribeIpamScopes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipam_scopes(body: ActionDescribeIpamScopesRequest | ActionDescribeIpamScopesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamScopesRequest` | `amazon_ec2/models/action_describe_ipam_scopes_request.py` |
| `ActionDescribeIpamScopesRequestDict` | `amazon_ec2/models/action_describe_ipam_scopes_request.py` |

### client.ipam_scope_api.modify_ipam_scope

- **Route**: `POST /?Action=ModifyIpamScope`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_ipam_scope(body: ActionModifyIpamScopeRequest | ActionModifyIpamScopeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIpamScopeRequest` | `amazon_ec2/models/action_modify_ipam_scope_request.py` |
| `ActionModifyIpamScopeRequestDict` | `amazon_ec2/models/action_modify_ipam_scope_request.py` |

