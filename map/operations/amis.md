<!-- Generated file — do not edit; regenerated with the SDK. -->

# Amis — operations

Accessor: `client.amis` · Source: `amazon_ec2/apis/amis.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amis.create_image

- **Route**: `POST /?Action=CreateImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_image(body: ActionCreateImageRequest | ActionCreateImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateImageRequest` | `amazon_ec2/models/action_create_image_request.py` |
| `ActionCreateImageRequestDict` | `amazon_ec2/models/action_create_image_request.py` |

### client.amis.deregister_image

- **Route**: `POST /?Action=DeregisterImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deregister_image(body: ActionDeregisterImageRequest | ActionDeregisterImageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeregisterImageRequest` | `amazon_ec2/models/action_deregister_image_request.py` |
| `ActionDeregisterImageRequestDict` | `amazon_ec2/models/action_deregister_image_request.py` |

### client.amis.describe_images

- **Route**: `POST /?Action=DescribeImages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_images(body: ActionDescribeImagesRequest | ActionDescribeImagesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeImagesRequest` | `amazon_ec2/models/action_describe_images_request.py` |
| `ActionDescribeImagesRequestDict` | `amazon_ec2/models/action_describe_images_request.py` |

