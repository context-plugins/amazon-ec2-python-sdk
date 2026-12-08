<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecondarySubnetApi — operations

Accessor: `client.secondary_subnet_api` · Source: `amazon_ec2/apis/secondary_subnet_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.secondary_subnet_api.create_secondary_subnet

- **Route**: `POST /?Action=CreateSecondarySubnet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_secondary_subnet(body: ActionCreateSecondarySubnetRequest | ActionCreateSecondarySubnetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateSecondarySubnetRequest` | `amazon_ec2/models/action_create_secondary_subnet_request.py` |
| `ActionCreateSecondarySubnetRequestDict` | `amazon_ec2/models/action_create_secondary_subnet_request.py` |

### client.secondary_subnet_api.delete_secondary_subnet

- **Route**: `POST /?Action=DeleteSecondarySubnet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_secondary_subnet(body: ActionDeleteSecondarySubnetRequest | ActionDeleteSecondarySubnetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteSecondarySubnetRequest` | `amazon_ec2/models/action_delete_secondary_subnet_request.py` |
| `ActionDeleteSecondarySubnetRequestDict` | `amazon_ec2/models/action_delete_secondary_subnet_request.py` |

### client.secondary_subnet_api.describe_secondary_subnets

- **Route**: `POST /?Action=DescribeSecondarySubnets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_secondary_subnets(body: ActionDescribeSecondarySubnetsRequest | ActionDescribeSecondarySubnetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSecondarySubnetsRequest` | `amazon_ec2/models/action_describe_secondary_subnets_request.py` |
| `ActionDescribeSecondarySubnetsRequestDict` | `amazon_ec2/models/action_describe_secondary_subnets_request.py` |

