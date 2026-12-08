<!-- Generated file — do not edit; regenerated with the SDK. -->

# CapacityReservationApi — operations

Accessor: `client.capacity_reservation_api` · Source: `amazon_ec2/apis/capacity_reservation_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.capacity_reservation_api.cancel_capacity_reservation

- **Route**: `POST /?Action=CancelCapacityReservation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_capacity_reservation(body: ActionCancelCapacityReservationRequest | ActionCancelCapacityReservationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCancelCapacityReservationRequest` | `amazon_ec2/models/action_cancel_capacity_reservation_request.py` |
| `ActionCancelCapacityReservationRequestDict` | `amazon_ec2/models/action_cancel_capacity_reservation_request.py` |

### client.capacity_reservation_api.create_capacity_reservation

- **Route**: `POST /?Action=CreateCapacityReservation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_capacity_reservation(body: ActionCreateCapacityReservationRequest | ActionCreateCapacityReservationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateCapacityReservationRequest` | `amazon_ec2/models/action_create_capacity_reservation_request.py` |
| `ActionCreateCapacityReservationRequestDict` | `amazon_ec2/models/action_create_capacity_reservation_request.py` |

### client.capacity_reservation_api.create_capacity_reservation_by_splitting

- **Route**: `POST /?Action=CreateCapacityReservationBySplitting`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_capacity_reservation_by_splitting(body: ActionCreateCapacityReservationBySplittingRequest | ActionCreateCapacityReservationBySplittingRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateCapacityReservationBySplittingRequest` | `amazon_ec2/models/action_create_capacity_reservation_by_splitting_request.py` |
| `ActionCreateCapacityReservationBySplittingRequestDict` | `amazon_ec2/models/action_create_capacity_reservation_by_splitting_request.py` |

### client.capacity_reservation_api.describe_capacity_reservations

- **Route**: `POST /?Action=DescribeCapacityReservations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_capacity_reservations(body: ActionDescribeCapacityReservationsRequest | ActionDescribeCapacityReservationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityReservationsRequest` | `amazon_ec2/models/action_describe_capacity_reservations_request.py` |
| `ActionDescribeCapacityReservationsRequestDict` | `amazon_ec2/models/action_describe_capacity_reservations_request.py` |

### client.capacity_reservation_api.modify_capacity_reservation

- **Route**: `POST /?Action=ModifyCapacityReservation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_capacity_reservation(body: ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyCapacityReservationRequest` | `amazon_ec2/models/action_modify_capacity_reservation_request.py` |
| `ActionModifyCapacityReservationRequestDict` | `amazon_ec2/models/action_modify_capacity_reservation_request.py` |

