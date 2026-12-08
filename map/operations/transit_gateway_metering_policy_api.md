<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayMeteringPolicyApi — operations

Accessor: `client.transit_gateway_metering_policy_api` · Source: `amazon_ec2/apis/transit_gateway_metering_policy_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_metering_policy_api.create_transit_gateway_metering_policy

- **Route**: `POST /?Action=CreateTransitGatewayMeteringPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_metering_policy(body: ActionCreateTransitGatewayMeteringPolicyRequest | ActionCreateTransitGatewayMeteringPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayMeteringPolicyRequest` | `amazon_ec2/models/action_create_transit_gateway_metering_policy_request.py` |
| `ActionCreateTransitGatewayMeteringPolicyRequestDict` | `amazon_ec2/models/action_create_transit_gateway_metering_policy_request.py` |

### client.transit_gateway_metering_policy_api.delete_transit_gateway_metering_policy

- **Route**: `POST /?Action=DeleteTransitGatewayMeteringPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_metering_policy(body: ActionDeleteTransitGatewayMeteringPolicyRequest | ActionDeleteTransitGatewayMeteringPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayMeteringPolicyRequest` | `amazon_ec2/models/action_delete_transit_gateway_metering_policy_request.py` |
| `ActionDeleteTransitGatewayMeteringPolicyRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_metering_policy_request.py` |

### client.transit_gateway_metering_policy_api.describe_transit_gateway_metering_policies

- **Route**: `POST /?Action=DescribeTransitGatewayMeteringPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_transit_gateway_metering_policies(body: ActionDescribeTransitGatewayMeteringPoliciesRequest | ActionDescribeTransitGatewayMeteringPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTransitGatewayMeteringPoliciesRequest` | `amazon_ec2/models/action_describe_transit_gateway_metering_policies_request.py` |
| `ActionDescribeTransitGatewayMeteringPoliciesRequestDict` | `amazon_ec2/models/action_describe_transit_gateway_metering_policies_request.py` |

### client.transit_gateway_metering_policy_api.modify_transit_gateway_metering_policy

- **Route**: `POST /?Action=ModifyTransitGatewayMeteringPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_transit_gateway_metering_policy(body: ActionModifyTransitGatewayMeteringPolicyRequest | ActionModifyTransitGatewayMeteringPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyTransitGatewayMeteringPolicyRequest` | `amazon_ec2/models/action_modify_transit_gateway_metering_policy_request.py` |
| `ActionModifyTransitGatewayMeteringPolicyRequestDict` | `amazon_ec2/models/action_modify_transit_gateway_metering_policy_request.py` |

