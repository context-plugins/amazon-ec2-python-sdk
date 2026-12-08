<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayPolicyTableEntryApi — operations

Accessor: `client.transit_gateway_policy_table_entry_api` · Source: `amazon_ec2/apis/transit_gateway_policy_table_entry_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_policy_table_entry_api.create_transit_gateway_policy_table_entry

- **Route**: `POST /?Action=CreateTransitGatewayPolicyTableEntry`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_policy_table_entry(body: ActionCreateTransitGatewayPolicyTableEntryRequest | ActionCreateTransitGatewayPolicyTableEntryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayPolicyTableEntryRequest` | `amazon_ec2/models/action_create_transit_gateway_policy_table_entry_request.py` |
| `ActionCreateTransitGatewayPolicyTableEntryRequestDict` | `amazon_ec2/models/action_create_transit_gateway_policy_table_entry_request.py` |

### client.transit_gateway_policy_table_entry_api.delete_transit_gateway_policy_table_entry

- **Route**: `POST /?Action=DeleteTransitGatewayPolicyTableEntry`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_policy_table_entry(body: ActionDeleteTransitGatewayPolicyTableEntryRequest | ActionDeleteTransitGatewayPolicyTableEntryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayPolicyTableEntryRequest` | `amazon_ec2/models/action_delete_transit_gateway_policy_table_entry_request.py` |
| `ActionDeleteTransitGatewayPolicyTableEntryRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_policy_table_entry_request.py` |

### client.transit_gateway_policy_table_entry_api.get_transit_gateway_policy_table_entries

- **Route**: `POST /?Action=GetTransitGatewayPolicyTableEntries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_transit_gateway_policy_table_entries(body: ActionGetTransitGatewayPolicyTableEntriesRequest | ActionGetTransitGatewayPolicyTableEntriesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetTransitGatewayPolicyTableEntriesRequest` | `amazon_ec2/models/action_get_transit_gateway_policy_table_entries_request.py` |
| `ActionGetTransitGatewayPolicyTableEntriesRequestDict` | `amazon_ec2/models/action_get_transit_gateway_policy_table_entries_request.py` |

### client.transit_gateway_policy_table_entry_api.modify_transit_gateway_policy_table_entry

- **Route**: `POST /?Action=ModifyTransitGatewayPolicyTableEntry`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_transit_gateway_policy_table_entry(body: ActionModifyTransitGatewayPolicyTableEntryRequest | ActionModifyTransitGatewayPolicyTableEntryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyTransitGatewayPolicyTableEntryRequest` | `amazon_ec2/models/action_modify_transit_gateway_policy_table_entry_request.py` |
| `ActionModifyTransitGatewayPolicyTableEntryRequestDict` | `amazon_ec2/models/action_modify_transit_gateway_policy_table_entry_request.py` |

