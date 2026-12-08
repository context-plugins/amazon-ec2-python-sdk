<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrafficMirrorTargetApi — operations

Accessor: `client.traffic_mirror_target_api` · Source: `amazon_ec2/apis/traffic_mirror_target_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.traffic_mirror_target_api.create_traffic_mirror_target

- **Route**: `POST /?Action=CreateTrafficMirrorTarget`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_traffic_mirror_target(body: ActionCreateTrafficMirrorTargetRequest | ActionCreateTrafficMirrorTargetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTrafficMirrorTargetRequest` | `amazon_ec2/models/action_create_traffic_mirror_target_request.py` |
| `ActionCreateTrafficMirrorTargetRequestDict` | `amazon_ec2/models/action_create_traffic_mirror_target_request.py` |

### client.traffic_mirror_target_api.delete_traffic_mirror_target

- **Route**: `POST /?Action=DeleteTrafficMirrorTarget`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_traffic_mirror_target(body: ActionDeleteTrafficMirrorTargetRequest | ActionDeleteTrafficMirrorTargetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTrafficMirrorTargetRequest` | `amazon_ec2/models/action_delete_traffic_mirror_target_request.py` |
| `ActionDeleteTrafficMirrorTargetRequestDict` | `amazon_ec2/models/action_delete_traffic_mirror_target_request.py` |

### client.traffic_mirror_target_api.describe_traffic_mirror_targets

- **Route**: `POST /?Action=DescribeTrafficMirrorTargets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_traffic_mirror_targets(body: ActionDescribeTrafficMirrorTargetsRequest | ActionDescribeTrafficMirrorTargetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTrafficMirrorTargetsRequest` | `amazon_ec2/models/action_describe_traffic_mirror_targets_request.py` |
| `ActionDescribeTrafficMirrorTargetsRequestDict` | `amazon_ec2/models/action_describe_traffic_mirror_targets_request.py` |

