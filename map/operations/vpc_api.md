<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcApi — operations

Accessor: `client.vpc_api` · Source: `amazon_ec2/apis/vpc_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_api.create_vpc

- **Route**: `POST /?Action=CreateVpc`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpc(body: ActionCreateVpcRequest | ActionCreateVpcRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVpcRequest` | `amazon_ec2/models/action_create_vpc_request.py` |
| `ActionCreateVpcRequestDict` | `amazon_ec2/models/action_create_vpc_request.py` |

### client.vpc_api.delete_vpc

- **Route**: `POST /?Action=DeleteVpc`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpc(body: ActionDeleteVpcRequest | ActionDeleteVpcRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVpcRequest` | `amazon_ec2/models/action_delete_vpc_request.py` |
| `ActionDeleteVpcRequestDict` | `amazon_ec2/models/action_delete_vpc_request.py` |

### client.vpc_api.describe_vpcs

- **Route**: `POST /?Action=DescribeVpcs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpcs(body: ActionDescribeVpcsRequest | ActionDescribeVpcsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcsRequest` | `amazon_ec2/models/action_describe_vpcs_request.py` |
| `ActionDescribeVpcsRequestDict` | `amazon_ec2/models/action_describe_vpcs_request.py` |

