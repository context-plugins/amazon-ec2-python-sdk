<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcBlockPublicAccessExclusionApi — operations

Accessor: `client.vpc_block_public_access_exclusion_api` · Source: `amazon_ec2/apis/vpc_block_public_access_exclusion_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_block_public_access_exclusion_api.create_vpc_block_public_access_exclusion

- **Route**: `POST /?Action=CreateVpcBlockPublicAccessExclusion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpc_block_public_access_exclusion(body: ActionCreateVpcBlockPublicAccessExclusionRequest | ActionCreateVpcBlockPublicAccessExclusionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVpcBlockPublicAccessExclusionRequest` | `amazon_ec2/models/action_create_vpc_block_public_access_exclusion_request.py` |
| `ActionCreateVpcBlockPublicAccessExclusionRequestDict` | `amazon_ec2/models/action_create_vpc_block_public_access_exclusion_request.py` |

### client.vpc_block_public_access_exclusion_api.delete_vpc_block_public_access_exclusion

- **Route**: `POST /?Action=DeleteVpcBlockPublicAccessExclusion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpc_block_public_access_exclusion(body: ActionDeleteVpcBlockPublicAccessExclusionRequest | ActionDeleteVpcBlockPublicAccessExclusionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVpcBlockPublicAccessExclusionRequest` | `amazon_ec2/models/action_delete_vpc_block_public_access_exclusion_request.py` |
| `ActionDeleteVpcBlockPublicAccessExclusionRequestDict` | `amazon_ec2/models/action_delete_vpc_block_public_access_exclusion_request.py` |

### client.vpc_block_public_access_exclusion_api.describe_vpc_block_public_access_exclusions

- **Route**: `POST /?Action=DescribeVpcBlockPublicAccessExclusions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_block_public_access_exclusions(body: ActionDescribeVpcBlockPublicAccessExclusionsRequest | ActionDescribeVpcBlockPublicAccessExclusionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcBlockPublicAccessExclusionsRequest` | `amazon_ec2/models/action_describe_vpc_block_public_access_exclusions_request.py` |
| `ActionDescribeVpcBlockPublicAccessExclusionsRequestDict` | `amazon_ec2/models/action_describe_vpc_block_public_access_exclusions_request.py` |

### client.vpc_block_public_access_exclusion_api.modify_vpc_block_public_access_exclusion

- **Route**: `POST /?Action=ModifyVpcBlockPublicAccessExclusion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_block_public_access_exclusion(body: ActionModifyVpcBlockPublicAccessExclusionRequest | ActionModifyVpcBlockPublicAccessExclusionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcBlockPublicAccessExclusionRequest` | `amazon_ec2/models/action_modify_vpc_block_public_access_exclusion_request.py` |
| `ActionModifyVpcBlockPublicAccessExclusionRequestDict` | `amazon_ec2/models/action_modify_vpc_block_public_access_exclusion_request.py` |

