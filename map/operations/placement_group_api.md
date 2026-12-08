<!-- Generated file — do not edit; regenerated with the SDK. -->

# PlacementGroupApi — operations

Accessor: `client.placement_group_api` · Source: `amazon_ec2/apis/placement_group_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.placement_group_api.create_placement_group

- **Route**: `POST /?Action=CreatePlacementGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_placement_group(body: ActionCreatePlacementGroupRequest | ActionCreatePlacementGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreatePlacementGroupRequest` | `amazon_ec2/models/action_create_placement_group_request.py` |
| `ActionCreatePlacementGroupRequestDict` | `amazon_ec2/models/action_create_placement_group_request.py` |

### client.placement_group_api.delete_placement_group

- **Route**: `POST /?Action=DeletePlacementGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_placement_group(body: ActionDeletePlacementGroupRequest | ActionDeletePlacementGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeletePlacementGroupRequest` | `amazon_ec2/models/action_delete_placement_group_request.py` |
| `ActionDeletePlacementGroupRequestDict` | `amazon_ec2/models/action_delete_placement_group_request.py` |

### client.placement_group_api.describe_placement_groups

- **Route**: `POST /?Action=DescribePlacementGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_placement_groups(body: ActionDescribePlacementGroupsRequest | ActionDescribePlacementGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribePlacementGroupsRequest` | `amazon_ec2/models/action_describe_placement_groups_request.py` |
| `ActionDescribePlacementGroupsRequestDict` | `amazon_ec2/models/action_describe_placement_groups_request.py` |

