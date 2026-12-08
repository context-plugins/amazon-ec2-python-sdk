<!-- Generated file — do not edit; regenerated with the SDK. -->

# ManagedPrefixListApi — operations

Accessor: `client.managed_prefix_list_api` · Source: `amazon_ec2/apis/managed_prefix_list_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.managed_prefix_list_api.create_managed_prefix_list

- **Route**: `POST /?Action=CreateManagedPrefixList`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_managed_prefix_list(body: ActionCreateManagedPrefixListRequest | ActionCreateManagedPrefixListRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateManagedPrefixListRequest` | `amazon_ec2/models/action_create_managed_prefix_list_request.py` |
| `ActionCreateManagedPrefixListRequestDict` | `amazon_ec2/models/action_create_managed_prefix_list_request.py` |

### client.managed_prefix_list_api.delete_managed_prefix_list

- **Route**: `POST /?Action=DeleteManagedPrefixList`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_managed_prefix_list(body: ActionDeleteManagedPrefixListRequest | ActionDeleteManagedPrefixListRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteManagedPrefixListRequest` | `amazon_ec2/models/action_delete_managed_prefix_list_request.py` |
| `ActionDeleteManagedPrefixListRequestDict` | `amazon_ec2/models/action_delete_managed_prefix_list_request.py` |

### client.managed_prefix_list_api.describe_managed_prefix_lists

- **Route**: `POST /?Action=DescribeManagedPrefixLists`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_managed_prefix_lists(body: ActionDescribeManagedPrefixListsRequest | ActionDescribeManagedPrefixListsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeManagedPrefixListsRequest` | `amazon_ec2/models/action_describe_managed_prefix_lists_request.py` |
| `ActionDescribeManagedPrefixListsRequestDict` | `amazon_ec2/models/action_describe_managed_prefix_lists_request.py` |

### client.managed_prefix_list_api.modify_managed_prefix_list

- **Route**: `POST /?Action=ModifyManagedPrefixList`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_managed_prefix_list(body: ActionModifyManagedPrefixListRequest | ActionModifyManagedPrefixListRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyManagedPrefixListRequest` | `amazon_ec2/models/action_modify_managed_prefix_list_request.py` |
| `ActionModifyManagedPrefixListRequestDict` | `amazon_ec2/models/action_modify_managed_prefix_list_request.py` |

