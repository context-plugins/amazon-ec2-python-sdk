<!-- Generated file — do not edit; regenerated with the SDK. -->

# SubnetCidrReservationApi — operations

Accessor: `client.subnet_cidr_reservation_api` · Source: `amazon_ec2/apis/subnet_cidr_reservation_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subnet_cidr_reservation_api.create_subnet_cidr_reservation

- **Route**: `POST /?Action=CreateSubnetCidrReservation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_subnet_cidr_reservation(body: ActionCreateSubnetCidrReservationRequest | ActionCreateSubnetCidrReservationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateSubnetCidrReservationRequest` | `amazon_ec2/models/action_create_subnet_cidr_reservation_request.py` |
| `ActionCreateSubnetCidrReservationRequestDict` | `amazon_ec2/models/action_create_subnet_cidr_reservation_request.py` |

### client.subnet_cidr_reservation_api.delete_subnet_cidr_reservation

- **Route**: `POST /?Action=DeleteSubnetCidrReservation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_subnet_cidr_reservation(body: ActionDeleteSubnetCidrReservationRequest | ActionDeleteSubnetCidrReservationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteSubnetCidrReservationRequest` | `amazon_ec2/models/action_delete_subnet_cidr_reservation_request.py` |
| `ActionDeleteSubnetCidrReservationRequestDict` | `amazon_ec2/models/action_delete_subnet_cidr_reservation_request.py` |

### client.subnet_cidr_reservation_api.get_subnet_cidr_reservations

- **Route**: `POST /?Action=GetSubnetCidrReservations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_subnet_cidr_reservations(body: ActionGetSubnetCidrReservationsRequest | ActionGetSubnetCidrReservationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetSubnetCidrReservationsRequest` | `amazon_ec2/models/action_get_subnet_cidr_reservations_request.py` |
| `ActionGetSubnetCidrReservationsRequestDict` | `amazon_ec2/models/action_get_subnet_cidr_reservations_request.py` |

