<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayMeteringPolicyEntryApi — operations

Accessor: `client.transit_gateway_metering_policy_entry_api` · Source: `amazon_ec2/apis/transit_gateway_metering_policy_entry_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_metering_policy_entry_api.create_transit_gateway_metering_policy_entry

- **Route**: `POST /?Action=CreateTransitGatewayMeteringPolicyEntry`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_metering_policy_entry(body: ActionCreateTransitGatewayMeteringPolicyEntryRequest | ActionCreateTransitGatewayMeteringPolicyEntryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayMeteringPolicyEntryRequest` | `amazon_ec2/models/action_create_transit_gateway_metering_policy_entry_request.py` |
| `ActionCreateTransitGatewayMeteringPolicyEntryRequestDict` | `amazon_ec2/models/action_create_transit_gateway_metering_policy_entry_request.py` |

### client.transit_gateway_metering_policy_entry_api.delete_transit_gateway_metering_policy_entry

- **Route**: `POST /?Action=DeleteTransitGatewayMeteringPolicyEntry`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_metering_policy_entry(body: ActionDeleteTransitGatewayMeteringPolicyEntryRequest | ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayMeteringPolicyEntryRequest` | `amazon_ec2/models/action_delete_transit_gateway_metering_policy_entry_request.py` |
| `ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_metering_policy_entry_request.py` |

### client.transit_gateway_metering_policy_entry_api.get_transit_gateway_metering_policy_entries

- **Route**: `POST /?Action=GetTransitGatewayMeteringPolicyEntries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_transit_gateway_metering_policy_entries(body: ActionGetTransitGatewayMeteringPolicyEntriesRequest | ActionGetTransitGatewayMeteringPolicyEntriesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetTransitGatewayMeteringPolicyEntriesRequest` | `amazon_ec2/models/action_get_transit_gateway_metering_policy_entries_request.py` |
| `ActionGetTransitGatewayMeteringPolicyEntriesRequestDict` | `amazon_ec2/models/action_get_transit_gateway_metering_policy_entries_request.py` |

