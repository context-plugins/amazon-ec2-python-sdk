<!-- Generated file — do not edit; regenerated with the SDK. -->

# ReservedInstancesListingApi — operations

Accessor: `client.reserved_instances_listing_api` · Source: `amazon_ec2/apis/reserved_instances_listing_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.reserved_instances_listing_api.cancel_reserved_instances_listing

- **Route**: `POST /?Action=CancelReservedInstancesListing`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_reserved_instances_listing(body: ActionCancelReservedInstancesListingRequest | ActionCancelReservedInstancesListingRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCancelReservedInstancesListingRequest` | `amazon_ec2/models/action_cancel_reserved_instances_listing_request.py` |
| `ActionCancelReservedInstancesListingRequestDict` | `amazon_ec2/models/action_cancel_reserved_instances_listing_request.py` |

### client.reserved_instances_listing_api.create_reserved_instances_listing

- **Route**: `POST /?Action=CreateReservedInstancesListing`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_reserved_instances_listing(body: ActionCreateReservedInstancesListingRequest | ActionCreateReservedInstancesListingRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateReservedInstancesListingRequest` | `amazon_ec2/models/action_create_reserved_instances_listing_request.py` |
| `ActionCreateReservedInstancesListingRequestDict` | `amazon_ec2/models/action_create_reserved_instances_listing_request.py` |

### client.reserved_instances_listing_api.describe_reserved_instances_listings

- **Route**: `POST /?Action=DescribeReservedInstancesListings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_reserved_instances_listings(body: ActionDescribeReservedInstancesListingsRequest | ActionDescribeReservedInstancesListingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeReservedInstancesListingsRequest` | `amazon_ec2/models/action_describe_reserved_instances_listings_request.py` |
| `ActionDescribeReservedInstancesListingsRequestDict` | `amazon_ec2/models/action_describe_reserved_instances_listings_request.py` |

