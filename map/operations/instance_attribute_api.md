<!-- Generated file — do not edit; regenerated with the SDK. -->

# InstanceAttributeApi — operations

Accessor: `client.instance_attribute_api` · Source: `amazon_ec2/apis/instance_attribute_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instance_attribute_api.describe_instance_attribute

- **Route**: `POST /?Action=DescribeInstanceAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_attribute(body: ActionDescribeInstanceAttributeRequest | ActionDescribeInstanceAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceAttributeRequest` | `amazon_ec2/models/action_describe_instance_attribute_request.py` |
| `ActionDescribeInstanceAttributeRequestDict` | `amazon_ec2/models/action_describe_instance_attribute_request.py` |

### client.instance_attribute_api.modify_instance_attribute

- **Route**: `POST /?Action=ModifyInstanceAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_attribute(body: ActionModifyInstanceAttributeRequest | ActionModifyInstanceAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstanceAttributeRequest` | `amazon_ec2/models/action_modify_instance_attribute_request.py` |
| `ActionModifyInstanceAttributeRequestDict` | `amazon_ec2/models/action_modify_instance_attribute_request.py` |

### client.instance_attribute_api.reset_instance_attribute

- **Route**: `POST /?Action=ResetInstanceAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_instance_attribute(body: ActionResetInstanceAttributeRequest | ActionResetInstanceAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionResetInstanceAttributeRequest` | `amazon_ec2/models/action_reset_instance_attribute_request.py` |
| `ActionResetInstanceAttributeRequestDict` | `amazon_ec2/models/action_reset_instance_attribute_request.py` |

