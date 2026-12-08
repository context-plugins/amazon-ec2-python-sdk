<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamApi — operations

Accessor: `client.ipam_api` · Source: `amazon_ec2/apis/ipam_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_api.create_ipam

- **Route**: `POST /?Action=CreateIpam`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ipam(body: ActionCreateIpamRequest | ActionCreateIpamRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateIpamRequest` | `amazon_ec2/models/action_create_ipam_request.py` |
| `ActionCreateIpamRequestDict` | `amazon_ec2/models/action_create_ipam_request.py` |

### client.ipam_api.delete_ipam

- **Route**: `POST /?Action=DeleteIpam`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ipam(body: ActionDeleteIpamRequest | ActionDeleteIpamRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteIpamRequest` | `amazon_ec2/models/action_delete_ipam_request.py` |
| `ActionDeleteIpamRequestDict` | `amazon_ec2/models/action_delete_ipam_request.py` |

### client.ipam_api.describe_ipams

- **Route**: `POST /?Action=DescribeIpams`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipams(body: ActionDescribeIpamsRequest | ActionDescribeIpamsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamsRequest` | `amazon_ec2/models/action_describe_ipams_request.py` |
| `ActionDescribeIpamsRequestDict` | `amazon_ec2/models/action_describe_ipams_request.py` |

### client.ipam_api.modify_ipam

- **Route**: `POST /?Action=ModifyIpam`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_ipam(body: ActionModifyIpamRequest | ActionModifyIpamRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIpamRequest` | `amazon_ec2/models/action_modify_ipam_request.py` |
| `ActionModifyIpamRequestDict` | `amazon_ec2/models/action_modify_ipam_request.py` |

