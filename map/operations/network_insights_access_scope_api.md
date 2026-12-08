<!-- Generated file — do not edit; regenerated with the SDK. -->

# NetworkInsightsAccessScopeApi — operations

Accessor: `client.network_insights_access_scope_api` · Source: `amazon_ec2/apis/network_insights_access_scope_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.network_insights_access_scope_api.create_network_insights_access_scope

- **Route**: `POST /?Action=CreateNetworkInsightsAccessScope`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_network_insights_access_scope(body: ActionCreateNetworkInsightsAccessScopeRequest | ActionCreateNetworkInsightsAccessScopeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateNetworkInsightsAccessScopeRequest` | `amazon_ec2/models/action_create_network_insights_access_scope_request.py` |
| `ActionCreateNetworkInsightsAccessScopeRequestDict` | `amazon_ec2/models/action_create_network_insights_access_scope_request.py` |

### client.network_insights_access_scope_api.delete_network_insights_access_scope

- **Route**: `POST /?Action=DeleteNetworkInsightsAccessScope`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_network_insights_access_scope(body: ActionDeleteNetworkInsightsAccessScopeRequest | ActionDeleteNetworkInsightsAccessScopeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteNetworkInsightsAccessScopeRequest` | `amazon_ec2/models/action_delete_network_insights_access_scope_request.py` |
| `ActionDeleteNetworkInsightsAccessScopeRequestDict` | `amazon_ec2/models/action_delete_network_insights_access_scope_request.py` |

### client.network_insights_access_scope_api.describe_network_insights_access_scopes

- **Route**: `POST /?Action=DescribeNetworkInsightsAccessScopes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_network_insights_access_scopes(body: ActionDescribeNetworkInsightsAccessScopesRequest | ActionDescribeNetworkInsightsAccessScopesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeNetworkInsightsAccessScopesRequest` | `amazon_ec2/models/action_describe_network_insights_access_scopes_request.py` |
| `ActionDescribeNetworkInsightsAccessScopesRequestDict` | `amazon_ec2/models/action_describe_network_insights_access_scopes_request.py` |

