<!-- Generated file — do not edit; regenerated with the SDK. -->

# FpgaImageApi — operations

Accessor: `client.fpga_image_api` · Source: `amazon_ec2/apis/fpga_image_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fpga_image_api.create_fpga_image

- **Route**: `POST /?Action=CreateFpgaImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_fpga_image(body: ActionCreateFpgaImageRequest | ActionCreateFpgaImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateFpgaImageRequest` | `amazon_ec2/models/action_create_fpga_image_request.py` |
| `ActionCreateFpgaImageRequestDict` | `amazon_ec2/models/action_create_fpga_image_request.py` |

### client.fpga_image_api.delete_fpga_image

- **Route**: `POST /?Action=DeleteFpgaImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_fpga_image(body: ActionDeleteFpgaImageRequest | ActionDeleteFpgaImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteFpgaImageRequest` | `amazon_ec2/models/action_delete_fpga_image_request.py` |
| `ActionDeleteFpgaImageRequestDict` | `amazon_ec2/models/action_delete_fpga_image_request.py` |

### client.fpga_image_api.describe_fpga_images

- **Route**: `POST /?Action=DescribeFpgaImages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fpga_images(body: ActionDescribeFpgaImagesRequest | ActionDescribeFpgaImagesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeFpgaImagesRequest` | `amazon_ec2/models/action_describe_fpga_images_request.py` |
| `ActionDescribeFpgaImagesRequestDict` | `amazon_ec2/models/action_describe_fpga_images_request.py` |

