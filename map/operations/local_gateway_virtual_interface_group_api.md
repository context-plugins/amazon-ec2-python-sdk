<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocalGatewayVirtualInterfaceGroupApi — operations

Accessor: `client.local_gateway_virtual_interface_group_api` · Source: `amazon_ec2/apis/local_gateway_virtual_interface_group_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.local_gateway_virtual_interface_group_api.create_local_gateway_virtual_interface_group

- **Route**: `POST /?Action=CreateLocalGatewayVirtualInterfaceGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_local_gateway_virtual_interface_group(body: ActionCreateLocalGatewayVirtualInterfaceGroupRequest | ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateLocalGatewayVirtualInterfaceGroupRequest` | `amazon_ec2/models/action_create_local_gateway_virtual_interface_group_request.py` |
| `ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict` | `amazon_ec2/models/action_create_local_gateway_virtual_interface_group_request.py` |

### client.local_gateway_virtual_interface_group_api.delete_local_gateway_virtual_interface_group

- **Route**: `POST /?Action=DeleteLocalGatewayVirtualInterfaceGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_local_gateway_virtual_interface_group(body: ActionDeleteLocalGatewayVirtualInterfaceGroupRequest | ActionDeleteLocalGatewayVirtualInterfaceGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteLocalGatewayVirtualInterfaceGroupRequest` | `amazon_ec2/models/action_delete_local_gateway_virtual_interface_group_request.py` |
| `ActionDeleteLocalGatewayVirtualInterfaceGroupRequestDict` | `amazon_ec2/models/action_delete_local_gateway_virtual_interface_group_request.py` |

### client.local_gateway_virtual_interface_group_api.describe_local_gateway_virtual_interface_groups

- **Route**: `POST /?Action=DescribeLocalGatewayVirtualInterfaceGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_local_gateway_virtual_interface_groups(body: ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest | ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest` | `amazon_ec2/models/action_describe_local_gateway_virtual_interface_groups_request.py` |
| `ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict` | `amazon_ec2/models/action_describe_local_gateway_virtual_interface_groups_request.py` |

