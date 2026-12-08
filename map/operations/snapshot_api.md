<!-- Generated file — do not edit; regenerated with the SDK. -->

# SnapshotApi — operations

Accessor: `client.snapshot_api` · Source: `amazon_ec2/apis/snapshot_api.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.snapshot_api.create_snapshot

- **Route**: `POST /?Action=CreateSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_snapshot(body: ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateSnapshotRequest` | `amazon_ec2/models/action_create_snapshot_request.py` |
| `ActionCreateSnapshotRequestDict` | `amazon_ec2/models/action_create_snapshot_request.py` |

### client.snapshot_api.create_snapshots

- **Route**: `POST /?Action=CreateSnapshots`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_snapshots(body: ActionCreateSnapshotsRequest | ActionCreateSnapshotsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateSnapshotsRequest` | `amazon_ec2/models/action_create_snapshots_request.py` |
| `ActionCreateSnapshotsRequestDict` | `amazon_ec2/models/action_create_snapshots_request.py` |

### client.snapshot_api.delete_snapshot

- **Route**: `POST /?Action=DeleteSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_snapshot(body: ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteSnapshotRequest` | `amazon_ec2/models/action_delete_snapshot_request.py` |
| `ActionDeleteSnapshotRequestDict` | `amazon_ec2/models/action_delete_snapshot_request.py` |

### client.snapshot_api.describe_snapshots

- **Route**: `POST /?Action=DescribeSnapshots`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_snapshots(body: ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSnapshotsRequest` | `amazon_ec2/models/action_describe_snapshots_request.py` |
| `ActionDescribeSnapshotsRequestDict` | `amazon_ec2/models/action_describe_snapshots_request.py` |

### client.snapshot_api.import_snapshot

- **Route**: `POST /?Action=ImportSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_snapshot(body: ActionImportSnapshotRequest | ActionImportSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionImportSnapshotRequest` | `amazon_ec2/models/action_import_snapshot_request.py` |
| `ActionImportSnapshotRequestDict` | `amazon_ec2/models/action_import_snapshot_request.py` |

### client.snapshot_api.list_snapshots_in_recycle_bin

- **Route**: `POST /?Action=ListSnapshotsInRecycleBin`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_snapshots_in_recycle_bin(body: ActionListSnapshotsInRecycleBinRequest | ActionListSnapshotsInRecycleBinRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListSnapshotsInRecycleBinRequest` | `amazon_ec2/models/action_list_snapshots_in_recycle_bin_request.py` |
| `ActionListSnapshotsInRecycleBinRequestDict` | `amazon_ec2/models/action_list_snapshots_in_recycle_bin_request.py` |

### client.snapshot_api.restore_snapshot_from_recycle_bin

- **Route**: `POST /?Action=RestoreSnapshotFromRecycleBin`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_snapshot_from_recycle_bin(body: ActionRestoreSnapshotFromRecycleBinRequest | ActionRestoreSnapshotFromRecycleBinRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRestoreSnapshotFromRecycleBinRequest` | `amazon_ec2/models/action_restore_snapshot_from_recycle_bin_request.py` |
| `ActionRestoreSnapshotFromRecycleBinRequestDict` | `amazon_ec2/models/action_restore_snapshot_from_recycle_bin_request.py` |

