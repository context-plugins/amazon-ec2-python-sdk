<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamPrefixListResolverTargetApi — operations

Accessor: `client.ipam_prefix_list_resolver_target_api` · Source: `amazon_ec2/apis/ipam_prefix_list_resolver_target_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_prefix_list_resolver_target_api.create_ipam_prefix_list_resolver_target

- **Route**: `POST /?Action=CreateIpamPrefixListResolverTarget`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ipam_prefix_list_resolver_target(body: ActionCreateIpamPrefixListResolverTargetRequest | ActionCreateIpamPrefixListResolverTargetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateIpamPrefixListResolverTargetRequest` | `amazon_ec2/models/action_create_ipam_prefix_list_resolver_target_request.py` |
| `ActionCreateIpamPrefixListResolverTargetRequestDict` | `amazon_ec2/models/action_create_ipam_prefix_list_resolver_target_request.py` |

### client.ipam_prefix_list_resolver_target_api.delete_ipam_prefix_list_resolver_target

- **Route**: `POST /?Action=DeleteIpamPrefixListResolverTarget`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ipam_prefix_list_resolver_target(body: ActionDeleteIpamPrefixListResolverTargetRequest | ActionDeleteIpamPrefixListResolverTargetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteIpamPrefixListResolverTargetRequest` | `amazon_ec2/models/action_delete_ipam_prefix_list_resolver_target_request.py` |
| `ActionDeleteIpamPrefixListResolverTargetRequestDict` | `amazon_ec2/models/action_delete_ipam_prefix_list_resolver_target_request.py` |

### client.ipam_prefix_list_resolver_target_api.describe_ipam_prefix_list_resolver_targets

- **Route**: `POST /?Action=DescribeIpamPrefixListResolverTargets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipam_prefix_list_resolver_targets(body: ActionDescribeIpamPrefixListResolverTargetsRequest | ActionDescribeIpamPrefixListResolverTargetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamPrefixListResolverTargetsRequest` | `amazon_ec2/models/action_describe_ipam_prefix_list_resolver_targets_request.py` |
| `ActionDescribeIpamPrefixListResolverTargetsRequestDict` | `amazon_ec2/models/action_describe_ipam_prefix_list_resolver_targets_request.py` |

### client.ipam_prefix_list_resolver_target_api.modify_ipam_prefix_list_resolver_target

- **Route**: `POST /?Action=ModifyIpamPrefixListResolverTarget`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_ipam_prefix_list_resolver_target(body: ActionModifyIpamPrefixListResolverTargetRequest | ActionModifyIpamPrefixListResolverTargetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIpamPrefixListResolverTargetRequest` | `amazon_ec2/models/action_modify_ipam_prefix_list_resolver_target_request.py` |
| `ActionModifyIpamPrefixListResolverTargetRequestDict` | `amazon_ec2/models/action_modify_ipam_prefix_list_resolver_target_request.py` |

