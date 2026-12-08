<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamInternetRegistryAssociationApi — operations

Accessor: `client.ipam_internet_registry_association_api` · Source: `amazon_ec2/apis/ipam_internet_registry_association_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_internet_registry_association_api.create_ipam_internet_registry_association

- **Route**: `POST /?Action=CreateIpamInternetRegistryAssociation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ipam_internet_registry_association(body: ActionCreateIpamInternetRegistryAssociationRequest | ActionCreateIpamInternetRegistryAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateIpamInternetRegistryAssociationRequest` | `amazon_ec2/models/action_create_ipam_internet_registry_association_request.py` |
| `ActionCreateIpamInternetRegistryAssociationRequestDict` | `amazon_ec2/models/action_create_ipam_internet_registry_association_request.py` |

### client.ipam_internet_registry_association_api.delete_ipam_internet_registry_association

- **Route**: `POST /?Action=DeleteIpamInternetRegistryAssociation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ipam_internet_registry_association(body: ActionDeleteIpamInternetRegistryAssociationRequest | ActionDeleteIpamInternetRegistryAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteIpamInternetRegistryAssociationRequest` | `amazon_ec2/models/action_delete_ipam_internet_registry_association_request.py` |
| `ActionDeleteIpamInternetRegistryAssociationRequestDict` | `amazon_ec2/models/action_delete_ipam_internet_registry_association_request.py` |

### client.ipam_internet_registry_association_api.describe_ipam_internet_registry_associations

- **Route**: `POST /?Action=DescribeIpamInternetRegistryAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipam_internet_registry_associations(body: ActionDescribeIpamInternetRegistryAssociationsRequest | ActionDescribeIpamInternetRegistryAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamInternetRegistryAssociationsRequest` | `amazon_ec2/models/action_describe_ipam_internet_registry_associations_request.py` |
| `ActionDescribeIpamInternetRegistryAssociationsRequestDict` | `amazon_ec2/models/action_describe_ipam_internet_registry_associations_request.py` |

### client.ipam_internet_registry_association_api.enable_ipam_internet_registry_association

- **Route**: `POST /?Action=EnableIpamInternetRegistryAssociation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_ipam_internet_registry_association(body: ActionEnableIpamInternetRegistryAssociationRequest | ActionEnableIpamInternetRegistryAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableIpamInternetRegistryAssociationRequest` | `amazon_ec2/models/action_enable_ipam_internet_registry_association_request.py` |
| `ActionEnableIpamInternetRegistryAssociationRequestDict` | `amazon_ec2/models/action_enable_ipam_internet_registry_association_request.py` |

