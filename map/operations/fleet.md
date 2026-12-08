<!-- Generated file — do not edit; regenerated with the SDK. -->

# Fleet — operations

Accessor: `client.fleet` · Source: `amazon_ec2/apis/fleet.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fleet.create_fleet

- **Route**: `POST /?Action=CreateFleet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_fleet(body: ActionCreateFleetRequest | ActionCreateFleetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateFleetRequest` | `amazon_ec2/models/action_create_fleet_request.py` |
| `ActionCreateFleetRequestDict` | `amazon_ec2/models/action_create_fleet_request.py` |

### client.fleet.delete_fleets

- **Route**: `POST /?Action=DeleteFleets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_fleets(body: ActionDeleteFleetsRequest | ActionDeleteFleetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteFleetsRequest` | `amazon_ec2/models/action_delete_fleets_request.py` |
| `ActionDeleteFleetsRequestDict` | `amazon_ec2/models/action_delete_fleets_request.py` |

### client.fleet.describe_fleets

- **Route**: `POST /?Action=DescribeFleets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleets(body: ActionDescribeFleetsRequest | ActionDescribeFleetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeFleetsRequest` | `amazon_ec2/models/action_describe_fleets_request.py` |
| `ActionDescribeFleetsRequestDict` | `amazon_ec2/models/action_describe_fleets_request.py` |

### client.fleet.modify_fleet

- **Route**: `POST /?Action=ModifyFleet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_fleet(body: ActionModifyFleetRequest | ActionModifyFleetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyFleetRequest` | `amazon_ec2/models/action_modify_fleet_request.py` |
| `ActionModifyFleetRequestDict` | `amazon_ec2/models/action_modify_fleet_request.py` |

