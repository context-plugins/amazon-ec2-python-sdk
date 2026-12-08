<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayPrefixListReferenceApi — operations

Accessor: `client.transit_gateway_prefix_list_reference_api` · Source: `amazon_ec2/apis/transit_gateway_prefix_list_reference_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_prefix_list_reference_api.create_transit_gateway_prefix_list_reference

- **Route**: `POST /?Action=CreateTransitGatewayPrefixListReference`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_prefix_list_reference(body: ActionCreateTransitGatewayPrefixListReferenceRequest | ActionCreateTransitGatewayPrefixListReferenceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayPrefixListReferenceRequest` | `amazon_ec2/models/action_create_transit_gateway_prefix_list_reference_request.py` |
| `ActionCreateTransitGatewayPrefixListReferenceRequestDict` | `amazon_ec2/models/action_create_transit_gateway_prefix_list_reference_request.py` |

### client.transit_gateway_prefix_list_reference_api.delete_transit_gateway_prefix_list_reference

- **Route**: `POST /?Action=DeleteTransitGatewayPrefixListReference`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_prefix_list_reference(body: ActionDeleteTransitGatewayPrefixListReferenceRequest | ActionDeleteTransitGatewayPrefixListReferenceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayPrefixListReferenceRequest` | `amazon_ec2/models/action_delete_transit_gateway_prefix_list_reference_request.py` |
| `ActionDeleteTransitGatewayPrefixListReferenceRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_prefix_list_reference_request.py` |

### client.transit_gateway_prefix_list_reference_api.get_transit_gateway_prefix_list_references

- **Route**: `POST /?Action=GetTransitGatewayPrefixListReferences`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_transit_gateway_prefix_list_references(body: ActionGetTransitGatewayPrefixListReferencesRequest | ActionGetTransitGatewayPrefixListReferencesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetTransitGatewayPrefixListReferencesRequest` | `amazon_ec2/models/action_get_transit_gateway_prefix_list_references_request.py` |
| `ActionGetTransitGatewayPrefixListReferencesRequestDict` | `amazon_ec2/models/action_get_transit_gateway_prefix_list_references_request.py` |

### client.transit_gateway_prefix_list_reference_api.modify_transit_gateway_prefix_list_reference

- **Route**: `POST /?Action=ModifyTransitGatewayPrefixListReference`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_transit_gateway_prefix_list_reference(body: ActionModifyTransitGatewayPrefixListReferenceRequest | ActionModifyTransitGatewayPrefixListReferenceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyTransitGatewayPrefixListReferenceRequest` | `amazon_ec2/models/action_modify_transit_gateway_prefix_list_reference_request.py` |
| `ActionModifyTransitGatewayPrefixListReferenceRequestDict` | `amazon_ec2/models/action_modify_transit_gateway_prefix_list_reference_request.py` |

