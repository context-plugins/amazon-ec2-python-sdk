<!-- Generated file — do not edit; regenerated with the SDK. -->

# VerifiedAccessInstanceApi — operations

Accessor: `client.verified_access_instance_api` · Source: `amazon_ec2/apis/verified_access_instance_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.verified_access_instance_api.create_verified_access_instance

- **Route**: `POST /?Action=CreateVerifiedAccessInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_verified_access_instance(body: ActionCreateVerifiedAccessInstanceRequest | ActionCreateVerifiedAccessInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVerifiedAccessInstanceRequest` | `amazon_ec2/models/action_create_verified_access_instance_request.py` |
| `ActionCreateVerifiedAccessInstanceRequestDict` | `amazon_ec2/models/action_create_verified_access_instance_request.py` |

### client.verified_access_instance_api.delete_verified_access_instance

- **Route**: `POST /?Action=DeleteVerifiedAccessInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_verified_access_instance(body: ActionDeleteVerifiedAccessInstanceRequest | ActionDeleteVerifiedAccessInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVerifiedAccessInstanceRequest` | `amazon_ec2/models/action_delete_verified_access_instance_request.py` |
| `ActionDeleteVerifiedAccessInstanceRequestDict` | `amazon_ec2/models/action_delete_verified_access_instance_request.py` |

### client.verified_access_instance_api.describe_verified_access_instances

- **Route**: `POST /?Action=DescribeVerifiedAccessInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_verified_access_instances(body: ActionDescribeVerifiedAccessInstancesRequest | ActionDescribeVerifiedAccessInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVerifiedAccessInstancesRequest` | `amazon_ec2/models/action_describe_verified_access_instances_request.py` |
| `ActionDescribeVerifiedAccessInstancesRequestDict` | `amazon_ec2/models/action_describe_verified_access_instances_request.py` |

### client.verified_access_instance_api.modify_verified_access_instance

- **Route**: `POST /?Action=ModifyVerifiedAccessInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_verified_access_instance(body: ActionModifyVerifiedAccessInstanceRequest | ActionModifyVerifiedAccessInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVerifiedAccessInstanceRequest` | `amazon_ec2/models/action_modify_verified_access_instance_request.py` |
| `ActionModifyVerifiedAccessInstanceRequestDict` | `amazon_ec2/models/action_modify_verified_access_instance_request.py` |

