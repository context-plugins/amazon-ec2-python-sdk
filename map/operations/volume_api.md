<!-- Generated file — do not edit; regenerated with the SDK. -->

# VolumeApi — operations

Accessor: `client.volume_api` · Source: `amazon_ec2/apis/volume_api.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.volume_api.attach_volume

- **Route**: `POST /?Action=AttachVolume`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_volume(body: ActionAttachVolumeRequest | ActionAttachVolumeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAttachVolumeRequest` | `amazon_ec2/models/action_attach_volume_request.py` |
| `ActionAttachVolumeRequestDict` | `amazon_ec2/models/action_attach_volume_request.py` |

### client.volume_api.create_volume

- **Route**: `POST /?Action=CreateVolume`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_volume(body: ActionCreateVolumeRequest | ActionCreateVolumeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVolumeRequest` | `amazon_ec2/models/action_create_volume_request.py` |
| `ActionCreateVolumeRequestDict` | `amazon_ec2/models/action_create_volume_request.py` |

### client.volume_api.delete_volume

- **Route**: `POST /?Action=DeleteVolume`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_volume(body: ActionDeleteVolumeRequest | ActionDeleteVolumeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVolumeRequest` | `amazon_ec2/models/action_delete_volume_request.py` |
| `ActionDeleteVolumeRequestDict` | `amazon_ec2/models/action_delete_volume_request.py` |

### client.volume_api.describe_volumes

- **Route**: `POST /?Action=DescribeVolumes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_volumes(body: ActionDescribeVolumesRequest | ActionDescribeVolumesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVolumesRequest` | `amazon_ec2/models/action_describe_volumes_request.py` |
| `ActionDescribeVolumesRequestDict` | `amazon_ec2/models/action_describe_volumes_request.py` |

### client.volume_api.detach_volume

- **Route**: `POST /?Action=DetachVolume`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_volume(body: ActionDetachVolumeRequest | ActionDetachVolumeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDetachVolumeRequest` | `amazon_ec2/models/action_detach_volume_request.py` |
| `ActionDetachVolumeRequestDict` | `amazon_ec2/models/action_detach_volume_request.py` |

### client.volume_api.import_volume

- **Route**: `POST /?Action=ImportVolume`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_volume(body: ActionImportVolumeRequest | ActionImportVolumeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionImportVolumeRequest` | `amazon_ec2/models/action_import_volume_request.py` |
| `ActionImportVolumeRequestDict` | `amazon_ec2/models/action_import_volume_request.py` |

### client.volume_api.list_volumes_in_recycle_bin

- **Route**: `POST /?Action=ListVolumesInRecycleBin`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_volumes_in_recycle_bin(body: ActionListVolumesInRecycleBinRequest | ActionListVolumesInRecycleBinRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListVolumesInRecycleBinRequest` | `amazon_ec2/models/action_list_volumes_in_recycle_bin_request.py` |
| `ActionListVolumesInRecycleBinRequestDict` | `amazon_ec2/models/action_list_volumes_in_recycle_bin_request.py` |

### client.volume_api.modify_volume

- **Route**: `POST /?Action=ModifyVolume`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_volume(body: ActionModifyVolumeRequest | ActionModifyVolumeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVolumeRequest` | `amazon_ec2/models/action_modify_volume_request.py` |
| `ActionModifyVolumeRequestDict` | `amazon_ec2/models/action_modify_volume_request.py` |

### client.volume_api.restore_volume_from_recycle_bin

- **Route**: `POST /?Action=RestoreVolumeFromRecycleBin`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_volume_from_recycle_bin(body: ActionRestoreVolumeFromRecycleBinRequest | ActionRestoreVolumeFromRecycleBinRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRestoreVolumeFromRecycleBinRequest` | `amazon_ec2/models/action_restore_volume_from_recycle_bin_request.py` |
| `ActionRestoreVolumeFromRecycleBinRequestDict` | `amazon_ec2/models/action_restore_volume_from_recycle_bin_request.py` |

