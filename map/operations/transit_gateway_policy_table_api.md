<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayPolicyTableApi — operations

Accessor: `client.transit_gateway_policy_table_api` · Source: `amazon_ec2/apis/transit_gateway_policy_table_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_policy_table_api.associate_transit_gateway_policy_table

- **Route**: `POST /?Action=AssociateTransitGatewayPolicyTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_transit_gateway_policy_table(body: ActionAssociateTransitGatewayPolicyTableRequest | ActionAssociateTransitGatewayPolicyTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateTransitGatewayPolicyTableRequest` | `amazon_ec2/models/action_associate_transit_gateway_policy_table_request.py` |
| `ActionAssociateTransitGatewayPolicyTableRequestDict` | `amazon_ec2/models/action_associate_transit_gateway_policy_table_request.py` |

### client.transit_gateway_policy_table_api.create_transit_gateway_policy_table

- **Route**: `POST /?Action=CreateTransitGatewayPolicyTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_policy_table(body: ActionCreateTransitGatewayPolicyTableRequest | ActionCreateTransitGatewayPolicyTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayPolicyTableRequest` | `amazon_ec2/models/action_create_transit_gateway_policy_table_request.py` |
| `ActionCreateTransitGatewayPolicyTableRequestDict` | `amazon_ec2/models/action_create_transit_gateway_policy_table_request.py` |

### client.transit_gateway_policy_table_api.delete_transit_gateway_policy_table

- **Route**: `POST /?Action=DeleteTransitGatewayPolicyTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_policy_table(body: ActionDeleteTransitGatewayPolicyTableRequest | ActionDeleteTransitGatewayPolicyTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayPolicyTableRequest` | `amazon_ec2/models/action_delete_transit_gateway_policy_table_request.py` |
| `ActionDeleteTransitGatewayPolicyTableRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_policy_table_request.py` |

### client.transit_gateway_policy_table_api.describe_transit_gateway_policy_tables

- **Route**: `POST /?Action=DescribeTransitGatewayPolicyTables`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_transit_gateway_policy_tables(body: ActionDescribeTransitGatewayPolicyTablesRequest | ActionDescribeTransitGatewayPolicyTablesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTransitGatewayPolicyTablesRequest` | `amazon_ec2/models/action_describe_transit_gateway_policy_tables_request.py` |
| `ActionDescribeTransitGatewayPolicyTablesRequestDict` | `amazon_ec2/models/action_describe_transit_gateway_policy_tables_request.py` |

### client.transit_gateway_policy_table_api.disassociate_transit_gateway_policy_table

- **Route**: `POST /?Action=DisassociateTransitGatewayPolicyTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_transit_gateway_policy_table(body: ActionDisassociateTransitGatewayPolicyTableRequest | ActionDisassociateTransitGatewayPolicyTableRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateTransitGatewayPolicyTableRequest` | `amazon_ec2/models/action_disassociate_transit_gateway_policy_table_request.py` |
| `ActionDisassociateTransitGatewayPolicyTableRequestDict` | `amazon_ec2/models/action_disassociate_transit_gateway_policy_table_request.py` |

