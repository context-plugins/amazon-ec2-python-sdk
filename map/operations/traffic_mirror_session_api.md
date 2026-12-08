<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrafficMirrorSessionApi — operations

Accessor: `client.traffic_mirror_session_api` · Source: `amazon_ec2/apis/traffic_mirror_session_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.traffic_mirror_session_api.create_traffic_mirror_session

- **Route**: `POST /?Action=CreateTrafficMirrorSession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_traffic_mirror_session(body: ActionCreateTrafficMirrorSessionRequest | ActionCreateTrafficMirrorSessionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTrafficMirrorSessionRequest` | `amazon_ec2/models/action_create_traffic_mirror_session_request.py` |
| `ActionCreateTrafficMirrorSessionRequestDict` | `amazon_ec2/models/action_create_traffic_mirror_session_request.py` |

### client.traffic_mirror_session_api.delete_traffic_mirror_session

- **Route**: `POST /?Action=DeleteTrafficMirrorSession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_traffic_mirror_session(body: ActionDeleteTrafficMirrorSessionRequest | ActionDeleteTrafficMirrorSessionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTrafficMirrorSessionRequest` | `amazon_ec2/models/action_delete_traffic_mirror_session_request.py` |
| `ActionDeleteTrafficMirrorSessionRequestDict` | `amazon_ec2/models/action_delete_traffic_mirror_session_request.py` |

### client.traffic_mirror_session_api.describe_traffic_mirror_sessions

- **Route**: `POST /?Action=DescribeTrafficMirrorSessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_traffic_mirror_sessions(body: ActionDescribeTrafficMirrorSessionsRequest | ActionDescribeTrafficMirrorSessionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTrafficMirrorSessionsRequest` | `amazon_ec2/models/action_describe_traffic_mirror_sessions_request.py` |
| `ActionDescribeTrafficMirrorSessionsRequestDict` | `amazon_ec2/models/action_describe_traffic_mirror_sessions_request.py` |

### client.traffic_mirror_session_api.modify_traffic_mirror_session

- **Route**: `POST /?Action=ModifyTrafficMirrorSession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_traffic_mirror_session(body: ActionModifyTrafficMirrorSessionRequest | ActionModifyTrafficMirrorSessionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyTrafficMirrorSessionRequest` | `amazon_ec2/models/action_modify_traffic_mirror_session_request.py` |
| `ActionModifyTrafficMirrorSessionRequestDict` | `amazon_ec2/models/action_modify_traffic_mirror_session_request.py` |

