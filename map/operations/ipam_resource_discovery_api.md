<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamResourceDiscoveryApi — operations

Accessor: `client.ipam_resource_discovery_api` · Source: `amazon_ec2/apis/ipam_resource_discovery_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_resource_discovery_api.associate_ipam_resource_discovery

- **Route**: `POST /?Action=AssociateIpamResourceDiscovery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_ipam_resource_discovery(body: ActionAssociateIpamResourceDiscoveryRequest | ActionAssociateIpamResourceDiscoveryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateIpamResourceDiscoveryRequest` | `amazon_ec2/models/action_associate_ipam_resource_discovery_request.py` |
| `ActionAssociateIpamResourceDiscoveryRequestDict` | `amazon_ec2/models/action_associate_ipam_resource_discovery_request.py` |

### client.ipam_resource_discovery_api.create_ipam_resource_discovery

- **Route**: `POST /?Action=CreateIpamResourceDiscovery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ipam_resource_discovery(body: ActionCreateIpamResourceDiscoveryRequest | ActionCreateIpamResourceDiscoveryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateIpamResourceDiscoveryRequest` | `amazon_ec2/models/action_create_ipam_resource_discovery_request.py` |
| `ActionCreateIpamResourceDiscoveryRequestDict` | `amazon_ec2/models/action_create_ipam_resource_discovery_request.py` |

### client.ipam_resource_discovery_api.delete_ipam_resource_discovery

- **Route**: `POST /?Action=DeleteIpamResourceDiscovery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ipam_resource_discovery(body: ActionDeleteIpamResourceDiscoveryRequest | ActionDeleteIpamResourceDiscoveryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteIpamResourceDiscoveryRequest` | `amazon_ec2/models/action_delete_ipam_resource_discovery_request.py` |
| `ActionDeleteIpamResourceDiscoveryRequestDict` | `amazon_ec2/models/action_delete_ipam_resource_discovery_request.py` |

### client.ipam_resource_discovery_api.describe_ipam_resource_discoveries

- **Route**: `POST /?Action=DescribeIpamResourceDiscoveries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipam_resource_discoveries(body: ActionDescribeIpamResourceDiscoveriesRequest | ActionDescribeIpamResourceDiscoveriesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamResourceDiscoveriesRequest` | `amazon_ec2/models/action_describe_ipam_resource_discoveries_request.py` |
| `ActionDescribeIpamResourceDiscoveriesRequestDict` | `amazon_ec2/models/action_describe_ipam_resource_discoveries_request.py` |

### client.ipam_resource_discovery_api.disassociate_ipam_resource_discovery

- **Route**: `POST /?Action=DisassociateIpamResourceDiscovery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_ipam_resource_discovery(body: ActionDisassociateIpamResourceDiscoveryRequest | ActionDisassociateIpamResourceDiscoveryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateIpamResourceDiscoveryRequest` | `amazon_ec2/models/action_disassociate_ipam_resource_discovery_request.py` |
| `ActionDisassociateIpamResourceDiscoveryRequestDict` | `amazon_ec2/models/action_disassociate_ipam_resource_discovery_request.py` |

### client.ipam_resource_discovery_api.modify_ipam_resource_discovery

- **Route**: `POST /?Action=ModifyIpamResourceDiscovery`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_ipam_resource_discovery(body: ActionModifyIpamResourceDiscoveryRequest | ActionModifyIpamResourceDiscoveryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIpamResourceDiscoveryRequest` | `amazon_ec2/models/action_modify_ipam_resource_discovery_request.py` |
| `ActionModifyIpamResourceDiscoveryRequestDict` | `amazon_ec2/models/action_modify_ipam_resource_discovery_request.py` |

