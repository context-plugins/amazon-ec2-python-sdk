<!-- Generated file — do not edit; regenerated with the SDK. -->

# ElasticIps — operations

Accessor: `client.elastic_ips` · Source: `amazon_ec2/apis/elastic_ips.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.elastic_ips.allocate_address

- **Route**: `POST /?Action=AllocateAddress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def allocate_address(body: ActionAllocateAddressRequest | ActionAllocateAddressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAllocateAddressRequest` | `amazon_ec2/models/action_allocate_address_request.py` |
| `ActionAllocateAddressRequestDict` | `amazon_ec2/models/action_allocate_address_request.py` |

### client.elastic_ips.associate_address

- **Route**: `POST /?Action=AssociateAddress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_address(body: ActionAssociateAddressRequest | ActionAssociateAddressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateAddressRequest` | `amazon_ec2/models/action_associate_address_request.py` |
| `ActionAssociateAddressRequestDict` | `amazon_ec2/models/action_associate_address_request.py` |

### client.elastic_ips.release_address

- **Route**: `POST /?Action=ReleaseAddress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def release_address(body: ActionReleaseAddressRequest | ActionReleaseAddressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionReleaseAddressRequest` | `amazon_ec2/models/action_release_address_request.py` |
| `ActionReleaseAddressRequestDict` | `amazon_ec2/models/action_release_address_request.py` |

