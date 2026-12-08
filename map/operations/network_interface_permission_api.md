<!-- Generated file — do not edit; regenerated with the SDK. -->

# NetworkInterfacePermissionApi — operations

Accessor: `client.network_interface_permission_api` · Source: `amazon_ec2/apis/network_interface_permission_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.network_interface_permission_api.create_network_interface_permission

- **Route**: `POST /?Action=CreateNetworkInterfacePermission`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_network_interface_permission(body: ActionCreateNetworkInterfacePermissionRequest | ActionCreateNetworkInterfacePermissionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateNetworkInterfacePermissionRequest` | `amazon_ec2/models/action_create_network_interface_permission_request.py` |
| `ActionCreateNetworkInterfacePermissionRequestDict` | `amazon_ec2/models/action_create_network_interface_permission_request.py` |

### client.network_interface_permission_api.delete_network_interface_permission

- **Route**: `POST /?Action=DeleteNetworkInterfacePermission`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_network_interface_permission(body: ActionDeleteNetworkInterfacePermissionRequest | ActionDeleteNetworkInterfacePermissionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteNetworkInterfacePermissionRequest` | `amazon_ec2/models/action_delete_network_interface_permission_request.py` |
| `ActionDeleteNetworkInterfacePermissionRequestDict` | `amazon_ec2/models/action_delete_network_interface_permission_request.py` |

### client.network_interface_permission_api.describe_network_interface_permissions

- **Route**: `POST /?Action=DescribeNetworkInterfacePermissions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_network_interface_permissions(body: ActionDescribeNetworkInterfacePermissionsRequest | ActionDescribeNetworkInterfacePermissionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeNetworkInterfacePermissionsRequest` | `amazon_ec2/models/action_describe_network_interface_permissions_request.py` |
| `ActionDescribeNetworkInterfacePermissionsRequestDict` | `amazon_ec2/models/action_describe_network_interface_permissions_request.py` |

