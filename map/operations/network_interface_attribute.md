<!-- Generated file — do not edit; regenerated with the SDK. -->

# NetworkInterfaceAttribute — operations

Accessor: `client.network_interface_attribute` · Source: `amazon_ec2/apis/network_interface_attribute.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.network_interface_attribute.describe_network_interface_attribute

- **Route**: `POST /?Action=DescribeNetworkInterfaceAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_network_interface_attribute(body: ActionDescribeNetworkInterfaceAttributeRequest | ActionDescribeNetworkInterfaceAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeNetworkInterfaceAttributeRequest` | `amazon_ec2/models/action_describe_network_interface_attribute_request.py` |
| `ActionDescribeNetworkInterfaceAttributeRequestDict` | `amazon_ec2/models/action_describe_network_interface_attribute_request.py` |

### client.network_interface_attribute.modify_network_interface_attribute

- **Route**: `POST /?Action=ModifyNetworkInterfaceAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_network_interface_attribute(body: ActionModifyNetworkInterfaceAttributeRequest | ActionModifyNetworkInterfaceAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyNetworkInterfaceAttributeRequest` | `amazon_ec2/models/action_modify_network_interface_attribute_request.py` |
| `ActionModifyNetworkInterfaceAttributeRequestDict` | `amazon_ec2/models/action_modify_network_interface_attribute_request.py` |

### client.network_interface_attribute.reset_network_interface_attribute

- **Route**: `POST /?Action=ResetNetworkInterfaceAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_network_interface_attribute(body: ActionResetNetworkInterfaceAttributeRequest | ActionResetNetworkInterfaceAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionResetNetworkInterfaceAttributeRequest` | `amazon_ec2/models/action_reset_network_interface_attribute_request.py` |
| `ActionResetNetworkInterfaceAttributeRequestDict` | `amazon_ec2/models/action_reset_network_interface_attribute_request.py` |

