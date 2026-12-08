<!-- Generated file — do not edit; regenerated with the SDK. -->

# Regions — operations

Accessor: `client.regions` · Source: `amazon_ec2/apis/regions.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.regions.describe_availability_zones2

- **Route**: `POST /?Action=DescribeAvailabilityZones`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_availability_zones2(body: ActionDescribeAvailabilityZonesRequest | ActionDescribeAvailabilityZonesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeAvailabilityZonesRequest` | `amazon_ec2/models/action_describe_availability_zones_request.py` |
| `ActionDescribeAvailabilityZonesRequestDict` | `amazon_ec2/models/action_describe_availability_zones_request.py` |

### client.regions.describe_regions

- **Route**: `POST /?Action=DescribeRegions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_regions(body: ActionDescribeRegionsRequest | ActionDescribeRegionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeRegionsRequest` | `amazon_ec2/models/action_describe_regions_request.py` |
| `ActionDescribeRegionsRequestDict` | `amazon_ec2/models/action_describe_regions_request.py` |

