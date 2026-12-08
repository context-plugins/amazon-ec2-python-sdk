<!-- Generated file — do not edit; regenerated with the SDK. -->

# ImageAttributeApi — operations

Accessor: `client.image_attribute_api` · Source: `amazon_ec2/apis/image_attribute_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.image_attribute_api.describe_image_attribute

- **Route**: `POST /?Action=DescribeImageAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_image_attribute(body: ActionDescribeImageAttributeRequest | ActionDescribeImageAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeImageAttributeRequest` | `amazon_ec2/models/action_describe_image_attribute_request.py` |
| `ActionDescribeImageAttributeRequestDict` | `amazon_ec2/models/action_describe_image_attribute_request.py` |

### client.image_attribute_api.modify_image_attribute

- **Route**: `POST /?Action=ModifyImageAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_image_attribute(body: ActionModifyImageAttributeRequest | ActionModifyImageAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyImageAttributeRequest` | `amazon_ec2/models/action_modify_image_attribute_request.py` |
| `ActionModifyImageAttributeRequestDict` | `amazon_ec2/models/action_modify_image_attribute_request.py` |

### client.image_attribute_api.reset_image_attribute

- **Route**: `POST /?Action=ResetImageAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_image_attribute(body: ActionResetImageAttributeRequest | ActionResetImageAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionResetImageAttributeRequest` | `amazon_ec2/models/action_reset_image_attribute_request.py` |
| `ActionResetImageAttributeRequestDict` | `amazon_ec2/models/action_reset_image_attribute_request.py` |

