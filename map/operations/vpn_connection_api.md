<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpnConnectionApi — operations

Accessor: `client.vpn_connection_api` · Source: `amazon_ec2/apis/vpn_connection_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpn_connection_api.create_vpn_connection

- **Route**: `POST /?Action=CreateVpnConnection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpn_connection(body: ActionCreateVpnConnectionRequest | ActionCreateVpnConnectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVpnConnectionRequest` | `amazon_ec2/models/action_create_vpn_connection_request.py` |
| `ActionCreateVpnConnectionRequestDict` | `amazon_ec2/models/action_create_vpn_connection_request.py` |

### client.vpn_connection_api.delete_vpn_connection

- **Route**: `POST /?Action=DeleteVpnConnection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpn_connection(body: ActionDeleteVpnConnectionRequest | ActionDeleteVpnConnectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVpnConnectionRequest` | `amazon_ec2/models/action_delete_vpn_connection_request.py` |
| `ActionDeleteVpnConnectionRequestDict` | `amazon_ec2/models/action_delete_vpn_connection_request.py` |

### client.vpn_connection_api.describe_vpn_connections

- **Route**: `POST /?Action=DescribeVpnConnections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpn_connections(body: ActionDescribeVpnConnectionsRequest | ActionDescribeVpnConnectionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpnConnectionsRequest` | `amazon_ec2/models/action_describe_vpn_connections_request.py` |
| `ActionDescribeVpnConnectionsRequestDict` | `amazon_ec2/models/action_describe_vpn_connections_request.py` |

### client.vpn_connection_api.modify_vpn_connection

- **Route**: `POST /?Action=ModifyVpnConnection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpn_connection(body: ActionModifyVpnConnectionRequest | ActionModifyVpnConnectionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpnConnectionRequest` | `amazon_ec2/models/action_modify_vpn_connection_request.py` |
| `ActionModifyVpnConnectionRequestDict` | `amazon_ec2/models/action_modify_vpn_connection_request.py` |

