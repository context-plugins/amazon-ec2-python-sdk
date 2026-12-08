<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamPrefixListResolverApi — operations

Accessor: `client.ipam_prefix_list_resolver_api` · Source: `amazon_ec2/apis/ipam_prefix_list_resolver_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_prefix_list_resolver_api.create_ipam_prefix_list_resolver

- **Route**: `POST /?Action=CreateIpamPrefixListResolver`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ipam_prefix_list_resolver(body: ActionCreateIpamPrefixListResolverRequest | ActionCreateIpamPrefixListResolverRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateIpamPrefixListResolverRequest` | `amazon_ec2/models/action_create_ipam_prefix_list_resolver_request.py` |
| `ActionCreateIpamPrefixListResolverRequestDict` | `amazon_ec2/models/action_create_ipam_prefix_list_resolver_request.py` |

### client.ipam_prefix_list_resolver_api.delete_ipam_prefix_list_resolver

- **Route**: `POST /?Action=DeleteIpamPrefixListResolver`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ipam_prefix_list_resolver(body: ActionDeleteIpamPrefixListResolverRequest | ActionDeleteIpamPrefixListResolverRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteIpamPrefixListResolverRequest` | `amazon_ec2/models/action_delete_ipam_prefix_list_resolver_request.py` |
| `ActionDeleteIpamPrefixListResolverRequestDict` | `amazon_ec2/models/action_delete_ipam_prefix_list_resolver_request.py` |

### client.ipam_prefix_list_resolver_api.describe_ipam_prefix_list_resolvers

- **Route**: `POST /?Action=DescribeIpamPrefixListResolvers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipam_prefix_list_resolvers(body: ActionDescribeIpamPrefixListResolversRequest | ActionDescribeIpamPrefixListResolversRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamPrefixListResolversRequest` | `amazon_ec2/models/action_describe_ipam_prefix_list_resolvers_request.py` |
| `ActionDescribeIpamPrefixListResolversRequestDict` | `amazon_ec2/models/action_describe_ipam_prefix_list_resolvers_request.py` |

### client.ipam_prefix_list_resolver_api.modify_ipam_prefix_list_resolver

- **Route**: `POST /?Action=ModifyIpamPrefixListResolver`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_ipam_prefix_list_resolver(body: ActionModifyIpamPrefixListResolverRequest | ActionModifyIpamPrefixListResolverRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIpamPrefixListResolverRequest` | `amazon_ec2/models/action_modify_ipam_prefix_list_resolver_request.py` |
| `ActionModifyIpamPrefixListResolverRequestDict` | `amazon_ec2/models/action_modify_ipam_prefix_list_resolver_request.py` |

