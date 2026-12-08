<!-- Generated file — do not edit; regenerated with the SDK. -->

# VerifiedAccessGroupApi — operations

Accessor: `client.verified_access_group_api` · Source: `amazon_ec2/apis/verified_access_group_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.verified_access_group_api.create_verified_access_group

- **Route**: `POST /?Action=CreateVerifiedAccessGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_verified_access_group(body: ActionCreateVerifiedAccessGroupRequest | ActionCreateVerifiedAccessGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVerifiedAccessGroupRequest` | `amazon_ec2/models/action_create_verified_access_group_request.py` |
| `ActionCreateVerifiedAccessGroupRequestDict` | `amazon_ec2/models/action_create_verified_access_group_request.py` |

### client.verified_access_group_api.delete_verified_access_group

- **Route**: `POST /?Action=DeleteVerifiedAccessGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_verified_access_group(body: ActionDeleteVerifiedAccessGroupRequest | ActionDeleteVerifiedAccessGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVerifiedAccessGroupRequest` | `amazon_ec2/models/action_delete_verified_access_group_request.py` |
| `ActionDeleteVerifiedAccessGroupRequestDict` | `amazon_ec2/models/action_delete_verified_access_group_request.py` |

### client.verified_access_group_api.describe_verified_access_groups

- **Route**: `POST /?Action=DescribeVerifiedAccessGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_verified_access_groups(body: ActionDescribeVerifiedAccessGroupsRequest | ActionDescribeVerifiedAccessGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVerifiedAccessGroupsRequest` | `amazon_ec2/models/action_describe_verified_access_groups_request.py` |
| `ActionDescribeVerifiedAccessGroupsRequestDict` | `amazon_ec2/models/action_describe_verified_access_groups_request.py` |

### client.verified_access_group_api.modify_verified_access_group

- **Route**: `POST /?Action=ModifyVerifiedAccessGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_verified_access_group(body: ActionModifyVerifiedAccessGroupRequest | ActionModifyVerifiedAccessGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVerifiedAccessGroupRequest` | `amazon_ec2/models/action_modify_verified_access_group_request.py` |
| `ActionModifyVerifiedAccessGroupRequestDict` | `amazon_ec2/models/action_modify_verified_access_group_request.py` |

