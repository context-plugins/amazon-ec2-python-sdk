<!-- Generated file — do not edit; regenerated with the SDK. -->

# SnapshotAttribute — operations

Accessor: `client.snapshot_attribute` · Source: `amazon_ec2/apis/snapshot_attribute.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.snapshot_attribute.describe_snapshot_attribute

- **Route**: `POST /?Action=DescribeSnapshotAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_snapshot_attribute(body: ActionDescribeSnapshotAttributeRequest | ActionDescribeSnapshotAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSnapshotAttributeRequest` | `amazon_ec2/models/action_describe_snapshot_attribute_request.py` |
| `ActionDescribeSnapshotAttributeRequestDict` | `amazon_ec2/models/action_describe_snapshot_attribute_request.py` |

### client.snapshot_attribute.modify_snapshot_attribute

- **Route**: `POST /?Action=ModifySnapshotAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_snapshot_attribute(body: ActionModifySnapshotAttributeRequest | ActionModifySnapshotAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifySnapshotAttributeRequest` | `amazon_ec2/models/action_modify_snapshot_attribute_request.py` |
| `ActionModifySnapshotAttributeRequestDict` | `amazon_ec2/models/action_modify_snapshot_attribute_request.py` |

### client.snapshot_attribute.reset_snapshot_attribute

- **Route**: `POST /?Action=ResetSnapshotAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_snapshot_attribute(body: ActionResetSnapshotAttributeRequest | ActionResetSnapshotAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionResetSnapshotAttributeRequest` | `amazon_ec2/models/action_reset_snapshot_attribute_request.py` |
| `ActionResetSnapshotAttributeRequestDict` | `amazon_ec2/models/action_reset_snapshot_attribute_request.py` |

