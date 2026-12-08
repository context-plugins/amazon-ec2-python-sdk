<!-- Generated file — do not edit; regenerated with the SDK. -->

# NetworkInterfaceApi — operations

Accessor: `client.network_interface_api` · Source: `amazon_ec2/apis/network_interface_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.network_interface_api.attach_network_interface

- **Route**: `POST /?Action=AttachNetworkInterface`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_network_interface(body: ActionAttachNetworkInterfaceRequest | ActionAttachNetworkInterfaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAttachNetworkInterfaceRequest` | `amazon_ec2/models/action_attach_network_interface_request.py` |
| `ActionAttachNetworkInterfaceRequestDict` | `amazon_ec2/models/action_attach_network_interface_request.py` |

### client.network_interface_api.create_network_interface

- **Route**: `POST /?Action=CreateNetworkInterface`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_network_interface(body: ActionCreateNetworkInterfaceRequest | ActionCreateNetworkInterfaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateNetworkInterfaceRequest` | `amazon_ec2/models/action_create_network_interface_request.py` |
| `ActionCreateNetworkInterfaceRequestDict` | `amazon_ec2/models/action_create_network_interface_request.py` |

### client.network_interface_api.delete_network_interface

- **Route**: `POST /?Action=DeleteNetworkInterface`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_network_interface(body: ActionDeleteNetworkInterfaceRequest | ActionDeleteNetworkInterfaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteNetworkInterfaceRequest` | `amazon_ec2/models/action_delete_network_interface_request.py` |
| `ActionDeleteNetworkInterfaceRequestDict` | `amazon_ec2/models/action_delete_network_interface_request.py` |

### client.network_interface_api.describe_network_interfaces

- **Route**: `POST /?Action=DescribeNetworkInterfaces`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_network_interfaces(body: ActionDescribeNetworkInterfacesRequest | ActionDescribeNetworkInterfacesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeNetworkInterfacesRequest` | `amazon_ec2/models/action_describe_network_interfaces_request.py` |
| `ActionDescribeNetworkInterfacesRequestDict` | `amazon_ec2/models/action_describe_network_interfaces_request.py` |

### client.network_interface_api.detach_network_interface

- **Route**: `POST /?Action=DetachNetworkInterface`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_network_interface(body: ActionDetachNetworkInterfaceRequest | ActionDetachNetworkInterfaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDetachNetworkInterfaceRequest` | `amazon_ec2/models/action_detach_network_interface_request.py` |
| `ActionDetachNetworkInterfaceRequestDict` | `amazon_ec2/models/action_detach_network_interface_request.py` |

