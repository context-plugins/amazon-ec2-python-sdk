<!-- Generated file — do not edit; regenerated with the SDK. -->

# FpgaImageAttributeApi — operations

Accessor: `client.fpga_image_attribute_api` · Source: `amazon_ec2/apis/fpga_image_attribute_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fpga_image_attribute_api.describe_fpga_image_attribute

- **Route**: `POST /?Action=DescribeFpgaImageAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fpga_image_attribute(body: ActionDescribeFpgaImageAttributeRequest | ActionDescribeFpgaImageAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeFpgaImageAttributeRequest` | `amazon_ec2/models/action_describe_fpga_image_attribute_request.py` |
| `ActionDescribeFpgaImageAttributeRequestDict` | `amazon_ec2/models/action_describe_fpga_image_attribute_request.py` |

### client.fpga_image_attribute_api.modify_fpga_image_attribute

- **Route**: `POST /?Action=ModifyFpgaImageAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_fpga_image_attribute(body: ActionModifyFpgaImageAttributeRequest | ActionModifyFpgaImageAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyFpgaImageAttributeRequest` | `amazon_ec2/models/action_modify_fpga_image_attribute_request.py` |
| `ActionModifyFpgaImageAttributeRequestDict` | `amazon_ec2/models/action_modify_fpga_image_attribute_request.py` |

### client.fpga_image_attribute_api.reset_fpga_image_attribute

- **Route**: `POST /?Action=ResetFpgaImageAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_fpga_image_attribute(body: ActionResetFpgaImageAttributeRequest | ActionResetFpgaImageAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionResetFpgaImageAttributeRequest` | `amazon_ec2/models/action_reset_fpga_image_attribute_request.py` |
| `ActionResetFpgaImageAttributeRequestDict` | `amazon_ec2/models/action_reset_fpga_image_attribute_request.py` |

