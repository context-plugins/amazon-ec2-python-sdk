<!-- Generated file — do not edit; regenerated with the SDK. -->

# LocalGatewayVirtualInterfaceApi — operations

Accessor: `client.local_gateway_virtual_interface_api` · Source: `amazon_ec2/apis/local_gateway_virtual_interface_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.local_gateway_virtual_interface_api.create_local_gateway_virtual_interface

- **Route**: `POST /?Action=CreateLocalGatewayVirtualInterface`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_local_gateway_virtual_interface(body: ActionCreateLocalGatewayVirtualInterfaceRequest | ActionCreateLocalGatewayVirtualInterfaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateLocalGatewayVirtualInterfaceRequest` | `amazon_ec2/models/action_create_local_gateway_virtual_interface_request.py` |
| `ActionCreateLocalGatewayVirtualInterfaceRequestDict` | `amazon_ec2/models/action_create_local_gateway_virtual_interface_request.py` |

### client.local_gateway_virtual_interface_api.delete_local_gateway_virtual_interface

- **Route**: `POST /?Action=DeleteLocalGatewayVirtualInterface`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_local_gateway_virtual_interface(body: ActionDeleteLocalGatewayVirtualInterfaceRequest | ActionDeleteLocalGatewayVirtualInterfaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteLocalGatewayVirtualInterfaceRequest` | `amazon_ec2/models/action_delete_local_gateway_virtual_interface_request.py` |
| `ActionDeleteLocalGatewayVirtualInterfaceRequestDict` | `amazon_ec2/models/action_delete_local_gateway_virtual_interface_request.py` |

### client.local_gateway_virtual_interface_api.describe_local_gateway_virtual_interfaces

- **Route**: `POST /?Action=DescribeLocalGatewayVirtualInterfaces`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_local_gateway_virtual_interfaces(body: ActionDescribeLocalGatewayVirtualInterfacesRequest | ActionDescribeLocalGatewayVirtualInterfacesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeLocalGatewayVirtualInterfacesRequest` | `amazon_ec2/models/action_describe_local_gateway_virtual_interfaces_request.py` |
| `ActionDescribeLocalGatewayVirtualInterfacesRequestDict` | `amazon_ec2/models/action_describe_local_gateway_virtual_interfaces_request.py` |

