<!-- Generated file — do not edit; regenerated with the SDK. -->

# CapacityReservationFleetApi — operations

Accessor: `client.capacity_reservation_fleet_api` · Source: `amazon_ec2/apis/capacity_reservation_fleet_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.capacity_reservation_fleet_api.cancel_capacity_reservation_fleets

- **Route**: `POST /?Action=CancelCapacityReservationFleets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_capacity_reservation_fleets(body: ActionCancelCapacityReservationFleetsRequest | ActionCancelCapacityReservationFleetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCancelCapacityReservationFleetsRequest` | `amazon_ec2/models/action_cancel_capacity_reservation_fleets_request.py` |
| `ActionCancelCapacityReservationFleetsRequestDict` | `amazon_ec2/models/action_cancel_capacity_reservation_fleets_request.py` |

### client.capacity_reservation_fleet_api.create_capacity_reservation_fleet

- **Route**: `POST /?Action=CreateCapacityReservationFleet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_capacity_reservation_fleet(body: ActionCreateCapacityReservationFleetRequest | ActionCreateCapacityReservationFleetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateCapacityReservationFleetRequest` | `amazon_ec2/models/action_create_capacity_reservation_fleet_request.py` |
| `ActionCreateCapacityReservationFleetRequestDict` | `amazon_ec2/models/action_create_capacity_reservation_fleet_request.py` |

### client.capacity_reservation_fleet_api.describe_capacity_reservation_fleets

- **Route**: `POST /?Action=DescribeCapacityReservationFleets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_reservation_fleets(body: ActionDescribeCapacityReservationFleetsRequest | ActionDescribeCapacityReservationFleetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityReservationFleetsRequest` | `amazon_ec2/models/action_describe_capacity_reservation_fleets_request.py` |
| `ActionDescribeCapacityReservationFleetsRequestDict` | `amazon_ec2/models/action_describe_capacity_reservation_fleets_request.py` |

### client.capacity_reservation_fleet_api.modify_capacity_reservation_fleet

- **Route**: `POST /?Action=ModifyCapacityReservationFleet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_capacity_reservation_fleet(body: ActionModifyCapacityReservationFleetRequest | ActionModifyCapacityReservationFleetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyCapacityReservationFleetRequest` | `amazon_ec2/models/action_modify_capacity_reservation_fleet_request.py` |
| `ActionModifyCapacityReservationFleetRequestDict` | `amazon_ec2/models/action_modify_capacity_reservation_fleet_request.py` |

