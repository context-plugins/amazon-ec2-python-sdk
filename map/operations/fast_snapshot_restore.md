<!-- Generated file — do not edit; regenerated with the SDK. -->

# FastSnapshotRestore — operations

Accessor: `client.fast_snapshot_restore` · Source: `amazon_ec2/apis/fast_snapshot_restore.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fast_snapshot_restore.describe_fast_snapshot_restores

- **Route**: `POST /?Action=DescribeFastSnapshotRestores`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fast_snapshot_restores(body: ActionDescribeFastSnapshotRestoresRequest | ActionDescribeFastSnapshotRestoresRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeFastSnapshotRestoresRequest` | `amazon_ec2/models/action_describe_fast_snapshot_restores_request.py` |
| `ActionDescribeFastSnapshotRestoresRequestDict` | `amazon_ec2/models/action_describe_fast_snapshot_restores_request.py` |

### client.fast_snapshot_restore.disable_fast_snapshot_restores

- **Route**: `POST /?Action=DisableFastSnapshotRestores`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_fast_snapshot_restores(body: ActionDisableFastSnapshotRestoresRequest | ActionDisableFastSnapshotRestoresRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableFastSnapshotRestoresRequest` | `amazon_ec2/models/action_disable_fast_snapshot_restores_request.py` |
| `ActionDisableFastSnapshotRestoresRequestDict` | `amazon_ec2/models/action_disable_fast_snapshot_restores_request.py` |

### client.fast_snapshot_restore.enable_fast_snapshot_restores

- **Route**: `POST /?Action=EnableFastSnapshotRestores`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_fast_snapshot_restores(body: ActionEnableFastSnapshotRestoresRequest | ActionEnableFastSnapshotRestoresRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableFastSnapshotRestoresRequest` | `amazon_ec2/models/action_enable_fast_snapshot_restores_request.py` |
| `ActionEnableFastSnapshotRestoresRequestDict` | `amazon_ec2/models/action_enable_fast_snapshot_restores_request.py` |

