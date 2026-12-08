<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecondaryNetworkApi — operations

Accessor: `client.secondary_network_api` · Source: `amazon_ec2/apis/secondary_network_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.secondary_network_api.create_secondary_network

- **Route**: `POST /?Action=CreateSecondaryNetwork`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_secondary_network(body: ActionCreateSecondaryNetworkRequest | ActionCreateSecondaryNetworkRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateSecondaryNetworkRequest` | `amazon_ec2/models/action_create_secondary_network_request.py` |
| `ActionCreateSecondaryNetworkRequestDict` | `amazon_ec2/models/action_create_secondary_network_request.py` |

### client.secondary_network_api.delete_secondary_network

- **Route**: `POST /?Action=DeleteSecondaryNetwork`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_secondary_network(body: ActionDeleteSecondaryNetworkRequest | ActionDeleteSecondaryNetworkRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteSecondaryNetworkRequest` | `amazon_ec2/models/action_delete_secondary_network_request.py` |
| `ActionDeleteSecondaryNetworkRequestDict` | `amazon_ec2/models/action_delete_secondary_network_request.py` |

### client.secondary_network_api.describe_secondary_networks

- **Route**: `POST /?Action=DescribeSecondaryNetworks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_secondary_networks(body: ActionDescribeSecondaryNetworksRequest | ActionDescribeSecondaryNetworksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSecondaryNetworksRequest` | `amazon_ec2/models/action_describe_secondary_networks_request.py` |
| `ActionDescribeSecondaryNetworksRequestDict` | `amazon_ec2/models/action_describe_secondary_networks_request.py` |

