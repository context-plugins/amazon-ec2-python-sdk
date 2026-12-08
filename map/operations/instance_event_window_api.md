<!-- Generated file — do not edit; regenerated with the SDK. -->

# InstanceEventWindowApi — operations

Accessor: `client.instance_event_window_api` · Source: `amazon_ec2/apis/instance_event_window_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instance_event_window_api.associate_instance_event_window

- **Route**: `POST /?Action=AssociateInstanceEventWindow`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_instance_event_window(body: ActionAssociateInstanceEventWindowRequest | ActionAssociateInstanceEventWindowRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateInstanceEventWindowRequest` | `amazon_ec2/models/action_associate_instance_event_window_request.py` |
| `ActionAssociateInstanceEventWindowRequestDict` | `amazon_ec2/models/action_associate_instance_event_window_request.py` |

### client.instance_event_window_api.create_instance_event_window

- **Route**: `POST /?Action=CreateInstanceEventWindow`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_instance_event_window(body: ActionCreateInstanceEventWindowRequest | ActionCreateInstanceEventWindowRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateInstanceEventWindowRequest` | `amazon_ec2/models/action_create_instance_event_window_request.py` |
| `ActionCreateInstanceEventWindowRequestDict` | `amazon_ec2/models/action_create_instance_event_window_request.py` |

### client.instance_event_window_api.delete_instance_event_window

- **Route**: `POST /?Action=DeleteInstanceEventWindow`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_instance_event_window(body: ActionDeleteInstanceEventWindowRequest | ActionDeleteInstanceEventWindowRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteInstanceEventWindowRequest` | `amazon_ec2/models/action_delete_instance_event_window_request.py` |
| `ActionDeleteInstanceEventWindowRequestDict` | `amazon_ec2/models/action_delete_instance_event_window_request.py` |

### client.instance_event_window_api.describe_instance_event_windows

- **Route**: `POST /?Action=DescribeInstanceEventWindows`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_event_windows(body: ActionDescribeInstanceEventWindowsRequest | ActionDescribeInstanceEventWindowsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceEventWindowsRequest` | `amazon_ec2/models/action_describe_instance_event_windows_request.py` |
| `ActionDescribeInstanceEventWindowsRequestDict` | `amazon_ec2/models/action_describe_instance_event_windows_request.py` |

### client.instance_event_window_api.disassociate_instance_event_window

- **Route**: `POST /?Action=DisassociateInstanceEventWindow`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_instance_event_window(body: ActionDisassociateInstanceEventWindowRequest | ActionDisassociateInstanceEventWindowRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateInstanceEventWindowRequest` | `amazon_ec2/models/action_disassociate_instance_event_window_request.py` |
| `ActionDisassociateInstanceEventWindowRequestDict` | `amazon_ec2/models/action_disassociate_instance_event_window_request.py` |

### client.instance_event_window_api.modify_instance_event_window

- **Route**: `POST /?Action=ModifyInstanceEventWindow`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_instance_event_window(body: ActionModifyInstanceEventWindowRequest | ActionModifyInstanceEventWindowRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyInstanceEventWindowRequest` | `amazon_ec2/models/action_modify_instance_event_window_request.py` |
| `ActionModifyInstanceEventWindowRequestDict` | `amazon_ec2/models/action_modify_instance_event_window_request.py` |

