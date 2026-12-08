<!-- Generated file — do not edit; regenerated with the SDK. -->

# RouteServerApi — operations

Accessor: `client.route_server_api` · Source: `amazon_ec2/apis/route_server_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.route_server_api.associate_route_server

- **Route**: `POST /?Action=AssociateRouteServer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_route_server(body: ActionAssociateRouteServerRequest | ActionAssociateRouteServerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateRouteServerRequest` | `amazon_ec2/models/action_associate_route_server_request.py` |
| `ActionAssociateRouteServerRequestDict` | `amazon_ec2/models/action_associate_route_server_request.py` |

### client.route_server_api.create_route_server

- **Route**: `POST /?Action=CreateRouteServer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_route_server(body: ActionCreateRouteServerRequest | ActionCreateRouteServerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateRouteServerRequest` | `amazon_ec2/models/action_create_route_server_request.py` |
| `ActionCreateRouteServerRequestDict` | `amazon_ec2/models/action_create_route_server_request.py` |

### client.route_server_api.delete_route_server

- **Route**: `POST /?Action=DeleteRouteServer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_route_server(body: ActionDeleteRouteServerRequest | ActionDeleteRouteServerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteRouteServerRequest` | `amazon_ec2/models/action_delete_route_server_request.py` |
| `ActionDeleteRouteServerRequestDict` | `amazon_ec2/models/action_delete_route_server_request.py` |

### client.route_server_api.describe_route_servers

- **Route**: `POST /?Action=DescribeRouteServers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_route_servers(body: ActionDescribeRouteServersRequest | ActionDescribeRouteServersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeRouteServersRequest` | `amazon_ec2/models/action_describe_route_servers_request.py` |
| `ActionDescribeRouteServersRequestDict` | `amazon_ec2/models/action_describe_route_servers_request.py` |

### client.route_server_api.disassociate_route_server

- **Route**: `POST /?Action=DisassociateRouteServer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_route_server(body: ActionDisassociateRouteServerRequest | ActionDisassociateRouteServerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateRouteServerRequest` | `amazon_ec2/models/action_disassociate_route_server_request.py` |
| `ActionDisassociateRouteServerRequestDict` | `amazon_ec2/models/action_disassociate_route_server_request.py` |

### client.route_server_api.modify_route_server

- **Route**: `POST /?Action=ModifyRouteServer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_route_server(body: ActionModifyRouteServerRequest | ActionModifyRouteServerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyRouteServerRequest` | `amazon_ec2/models/action_modify_route_server_request.py` |
| `ActionModifyRouteServerRequestDict` | `amazon_ec2/models/action_modify_route_server_request.py` |

