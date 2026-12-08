<!-- Generated file — do not edit; regenerated with the SDK. -->

# NetworkAclApi — operations

Accessor: `client.network_acl_api` · Source: `amazon_ec2/apis/network_acl_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.network_acl_api.create_network_acl

- **Route**: `POST /?Action=CreateNetworkAcl`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_network_acl(body: ActionCreateNetworkAclRequest | ActionCreateNetworkAclRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateNetworkAclRequest` | `amazon_ec2/models/action_create_network_acl_request.py` |
| `ActionCreateNetworkAclRequestDict` | `amazon_ec2/models/action_create_network_acl_request.py` |

### client.network_acl_api.delete_network_acl

- **Route**: `POST /?Action=DeleteNetworkAcl`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_network_acl(body: ActionDeleteNetworkAclRequest | ActionDeleteNetworkAclRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteNetworkAclRequest` | `amazon_ec2/models/action_delete_network_acl_request.py` |
| `ActionDeleteNetworkAclRequestDict` | `amazon_ec2/models/action_delete_network_acl_request.py` |

### client.network_acl_api.describe_network_acls

- **Route**: `POST /?Action=DescribeNetworkAcls`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_network_acls(body: ActionDescribeNetworkAclsRequest | ActionDescribeNetworkAclsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeNetworkAclsRequest` | `amazon_ec2/models/action_describe_network_acls_request.py` |
| `ActionDescribeNetworkAclsRequestDict` | `amazon_ec2/models/action_describe_network_acls_request.py` |

