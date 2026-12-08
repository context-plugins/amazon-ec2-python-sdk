<!-- Generated file — do not edit; regenerated with the SDK. -->

# NetworkInsightsPathApi — operations

Accessor: `client.network_insights_path_api` · Source: `amazon_ec2/apis/network_insights_path_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.network_insights_path_api.create_network_insights_path

- **Route**: `POST /?Action=CreateNetworkInsightsPath`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_network_insights_path(body: ActionCreateNetworkInsightsPathRequest | ActionCreateNetworkInsightsPathRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateNetworkInsightsPathRequest` | `amazon_ec2/models/action_create_network_insights_path_request.py` |
| `ActionCreateNetworkInsightsPathRequestDict` | `amazon_ec2/models/action_create_network_insights_path_request.py` |

### client.network_insights_path_api.delete_network_insights_path

- **Route**: `POST /?Action=DeleteNetworkInsightsPath`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_network_insights_path(body: ActionDeleteNetworkInsightsPathRequest | ActionDeleteNetworkInsightsPathRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteNetworkInsightsPathRequest` | `amazon_ec2/models/action_delete_network_insights_path_request.py` |
| `ActionDeleteNetworkInsightsPathRequestDict` | `amazon_ec2/models/action_delete_network_insights_path_request.py` |

### client.network_insights_path_api.describe_network_insights_paths

- **Route**: `POST /?Action=DescribeNetworkInsightsPaths`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_network_insights_paths(body: ActionDescribeNetworkInsightsPathsRequest | ActionDescribeNetworkInsightsPathsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeNetworkInsightsPathsRequest` | `amazon_ec2/models/action_describe_network_insights_paths_request.py` |
| `ActionDescribeNetworkInsightsPathsRequestDict` | `amazon_ec2/models/action_describe_network_insights_paths_request.py` |

