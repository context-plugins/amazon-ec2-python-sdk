<!-- Generated file — do not edit; regenerated with the SDK. -->

# SpotFleetRequest — operations

Accessor: `client.spot_fleet_request` · Source: `amazon_ec2/apis/spot_fleet_request.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.spot_fleet_request.cancel_spot_fleet_requests

- **Route**: `POST /?Action=CancelSpotFleetRequests`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_spot_fleet_requests(body: ActionCancelSpotFleetRequestsRequest | ActionCancelSpotFleetRequestsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCancelSpotFleetRequestsRequest` | `amazon_ec2/models/action_cancel_spot_fleet_requests_request.py` |
| `ActionCancelSpotFleetRequestsRequestDict` | `amazon_ec2/models/action_cancel_spot_fleet_requests_request.py` |

### client.spot_fleet_request.describe_spot_fleet_requests

- **Route**: `POST /?Action=DescribeSpotFleetRequests`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_spot_fleet_requests(body: ActionDescribeSpotFleetRequestsRequest | ActionDescribeSpotFleetRequestsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSpotFleetRequestsRequest` | `amazon_ec2/models/action_describe_spot_fleet_requests_request.py` |
| `ActionDescribeSpotFleetRequestsRequestDict` | `amazon_ec2/models/action_describe_spot_fleet_requests_request.py` |

### client.spot_fleet_request.modify_spot_fleet_request

- **Route**: `POST /?Action=ModifySpotFleetRequest`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_spot_fleet_request(body: ActionModifySpotFleetRequestRequest | ActionModifySpotFleetRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifySpotFleetRequestRequest` | `amazon_ec2/models/action_modify_spot_fleet_request_request.py` |
| `ActionModifySpotFleetRequestRequestDict` | `amazon_ec2/models/action_modify_spot_fleet_request_request.py` |

