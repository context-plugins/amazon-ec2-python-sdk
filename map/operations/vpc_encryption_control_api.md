<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcEncryptionControlApi — operations

Accessor: `client.vpc_encryption_control_api` · Source: `amazon_ec2/apis/vpc_encryption_control_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_encryption_control_api.create_vpc_encryption_control

- **Route**: `POST /?Action=CreateVpcEncryptionControl`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpc_encryption_control(body: ActionCreateVpcEncryptionControlRequest | ActionCreateVpcEncryptionControlRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVpcEncryptionControlRequest` | `amazon_ec2/models/action_create_vpc_encryption_control_request.py` |
| `ActionCreateVpcEncryptionControlRequestDict` | `amazon_ec2/models/action_create_vpc_encryption_control_request.py` |

### client.vpc_encryption_control_api.delete_vpc_encryption_control

- **Route**: `POST /?Action=DeleteVpcEncryptionControl`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpc_encryption_control(body: ActionDeleteVpcEncryptionControlRequest | ActionDeleteVpcEncryptionControlRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVpcEncryptionControlRequest` | `amazon_ec2/models/action_delete_vpc_encryption_control_request.py` |
| `ActionDeleteVpcEncryptionControlRequestDict` | `amazon_ec2/models/action_delete_vpc_encryption_control_request.py` |

### client.vpc_encryption_control_api.describe_vpc_encryption_controls

- **Route**: `POST /?Action=DescribeVpcEncryptionControls`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_encryption_controls(body: ActionDescribeVpcEncryptionControlsRequest | ActionDescribeVpcEncryptionControlsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcEncryptionControlsRequest` | `amazon_ec2/models/action_describe_vpc_encryption_controls_request.py` |
| `ActionDescribeVpcEncryptionControlsRequestDict` | `amazon_ec2/models/action_describe_vpc_encryption_controls_request.py` |

### client.vpc_encryption_control_api.modify_vpc_encryption_control

- **Route**: `POST /?Action=ModifyVpcEncryptionControl`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_encryption_control(body: ActionModifyVpcEncryptionControlRequest | ActionModifyVpcEncryptionControlRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcEncryptionControlRequest` | `amazon_ec2/models/action_modify_vpc_encryption_control_request.py` |
| `ActionModifyVpcEncryptionControlRequestDict` | `amazon_ec2/models/action_modify_vpc_encryption_control_request.py` |

