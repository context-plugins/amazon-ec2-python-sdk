<!-- Generated file — do not edit; regenerated with the SDK. -->

# ImageApi — operations

Accessor: `client.image_api` · Source: `amazon_ec2/apis/image_api.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.image_api.create_image2

- **Route**: `POST /?Action=CreateImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_image2(body: ActionCreateImageRequest | ActionCreateImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateImageRequest` | `amazon_ec2/models/action_create_image_request.py` |
| `ActionCreateImageRequestDict` | `amazon_ec2/models/action_create_image_request.py` |

### client.image_api.deregister_image2

- **Route**: `POST /?Action=DeregisterImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deregister_image2(body: ActionDeregisterImageRequest | ActionDeregisterImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeregisterImageRequest` | `amazon_ec2/models/action_deregister_image_request.py` |
| `ActionDeregisterImageRequestDict` | `amazon_ec2/models/action_deregister_image_request.py` |

### client.image_api.describe_images2

- **Route**: `POST /?Action=DescribeImages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_images2(body: ActionDescribeImagesRequest | ActionDescribeImagesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeImagesRequest` | `amazon_ec2/models/action_describe_images_request.py` |
| `ActionDescribeImagesRequestDict` | `amazon_ec2/models/action_describe_images_request.py` |

### client.image_api.disable_image

- **Route**: `POST /?Action=DisableImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_image(body: ActionDisableImageRequest | ActionDisableImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableImageRequest` | `amazon_ec2/models/action_disable_image_request.py` |
| `ActionDisableImageRequestDict` | `amazon_ec2/models/action_disable_image_request.py` |

### client.image_api.enable_image

- **Route**: `POST /?Action=EnableImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_image(body: ActionEnableImageRequest | ActionEnableImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableImageRequest` | `amazon_ec2/models/action_enable_image_request.py` |
| `ActionEnableImageRequestDict` | `amazon_ec2/models/action_enable_image_request.py` |

### client.image_api.export_image

- **Route**: `POST /?Action=ExportImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def export_image(body: ActionExportImageRequest | ActionExportImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionExportImageRequest` | `amazon_ec2/models/action_export_image_request.py` |
| `ActionExportImageRequestDict` | `amazon_ec2/models/action_export_image_request.py` |

### client.image_api.import_image

- **Route**: `POST /?Action=ImportImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_image(body: ActionImportImageRequest | ActionImportImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionImportImageRequest` | `amazon_ec2/models/action_import_image_request.py` |
| `ActionImportImageRequestDict` | `amazon_ec2/models/action_import_image_request.py` |

### client.image_api.list_images_in_recycle_bin

- **Route**: `POST /?Action=ListImagesInRecycleBin`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_images_in_recycle_bin(body: ActionListImagesInRecycleBinRequest | ActionListImagesInRecycleBinRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListImagesInRecycleBinRequest` | `amazon_ec2/models/action_list_images_in_recycle_bin_request.py` |
| `ActionListImagesInRecycleBinRequestDict` | `amazon_ec2/models/action_list_images_in_recycle_bin_request.py` |

### client.image_api.register_image

- **Route**: `POST /?Action=RegisterImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_image(body: ActionRegisterImageRequest | ActionRegisterImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRegisterImageRequest` | `amazon_ec2/models/action_register_image_request.py` |
| `ActionRegisterImageRequestDict` | `amazon_ec2/models/action_register_image_request.py` |

### client.image_api.restore_image_from_recycle_bin

- **Route**: `POST /?Action=RestoreImageFromRecycleBin`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_image_from_recycle_bin(body: ActionRestoreImageFromRecycleBinRequest | ActionRestoreImageFromRecycleBinRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRestoreImageFromRecycleBinRequest` | `amazon_ec2/models/action_restore_image_from_recycle_bin_request.py` |
| `ActionRestoreImageFromRecycleBinRequestDict` | `amazon_ec2/models/action_restore_image_from_recycle_bin_request.py` |

