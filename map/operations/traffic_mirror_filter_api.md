<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrafficMirrorFilterApi — operations

Accessor: `client.traffic_mirror_filter_api` · Source: `amazon_ec2/apis/traffic_mirror_filter_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.traffic_mirror_filter_api.create_traffic_mirror_filter

- **Route**: `POST /?Action=CreateTrafficMirrorFilter`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_traffic_mirror_filter(body: ActionCreateTrafficMirrorFilterRequest | ActionCreateTrafficMirrorFilterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTrafficMirrorFilterRequest` | `amazon_ec2/models/action_create_traffic_mirror_filter_request.py` |
| `ActionCreateTrafficMirrorFilterRequestDict` | `amazon_ec2/models/action_create_traffic_mirror_filter_request.py` |

### client.traffic_mirror_filter_api.delete_traffic_mirror_filter

- **Route**: `POST /?Action=DeleteTrafficMirrorFilter`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_traffic_mirror_filter(body: ActionDeleteTrafficMirrorFilterRequest | ActionDeleteTrafficMirrorFilterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTrafficMirrorFilterRequest` | `amazon_ec2/models/action_delete_traffic_mirror_filter_request.py` |
| `ActionDeleteTrafficMirrorFilterRequestDict` | `amazon_ec2/models/action_delete_traffic_mirror_filter_request.py` |

### client.traffic_mirror_filter_api.describe_traffic_mirror_filters

- **Route**: `POST /?Action=DescribeTrafficMirrorFilters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_traffic_mirror_filters(body: ActionDescribeTrafficMirrorFiltersRequest | ActionDescribeTrafficMirrorFiltersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTrafficMirrorFiltersRequest` | `amazon_ec2/models/action_describe_traffic_mirror_filters_request.py` |
| `ActionDescribeTrafficMirrorFiltersRequestDict` | `amazon_ec2/models/action_describe_traffic_mirror_filters_request.py` |

