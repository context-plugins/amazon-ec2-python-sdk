<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrafficMirrorFilterRuleApi — operations

Accessor: `client.traffic_mirror_filter_rule_api` · Source: `amazon_ec2/apis/traffic_mirror_filter_rule_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.traffic_mirror_filter_rule_api.create_traffic_mirror_filter_rule

- **Route**: `POST /?Action=CreateTrafficMirrorFilterRule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_traffic_mirror_filter_rule(body: ActionCreateTrafficMirrorFilterRuleRequest | ActionCreateTrafficMirrorFilterRuleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTrafficMirrorFilterRuleRequest` | `amazon_ec2/models/action_create_traffic_mirror_filter_rule_request.py` |
| `ActionCreateTrafficMirrorFilterRuleRequestDict` | `amazon_ec2/models/action_create_traffic_mirror_filter_rule_request.py` |

### client.traffic_mirror_filter_rule_api.delete_traffic_mirror_filter_rule

- **Route**: `POST /?Action=DeleteTrafficMirrorFilterRule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_traffic_mirror_filter_rule(body: ActionDeleteTrafficMirrorFilterRuleRequest | ActionDeleteTrafficMirrorFilterRuleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTrafficMirrorFilterRuleRequest` | `amazon_ec2/models/action_delete_traffic_mirror_filter_rule_request.py` |
| `ActionDeleteTrafficMirrorFilterRuleRequestDict` | `amazon_ec2/models/action_delete_traffic_mirror_filter_rule_request.py` |

### client.traffic_mirror_filter_rule_api.describe_traffic_mirror_filter_rules

- **Route**: `POST /?Action=DescribeTrafficMirrorFilterRules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_traffic_mirror_filter_rules(body: ActionDescribeTrafficMirrorFilterRulesRequest | ActionDescribeTrafficMirrorFilterRulesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTrafficMirrorFilterRulesRequest` | `amazon_ec2/models/action_describe_traffic_mirror_filter_rules_request.py` |
| `ActionDescribeTrafficMirrorFilterRulesRequestDict` | `amazon_ec2/models/action_describe_traffic_mirror_filter_rules_request.py` |

### client.traffic_mirror_filter_rule_api.modify_traffic_mirror_filter_rule

- **Route**: `POST /?Action=ModifyTrafficMirrorFilterRule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_traffic_mirror_filter_rule(body: ActionModifyTrafficMirrorFilterRuleRequest | ActionModifyTrafficMirrorFilterRuleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyTrafficMirrorFilterRuleRequest` | `amazon_ec2/models/action_modify_traffic_mirror_filter_rule_request.py` |
| `ActionModifyTrafficMirrorFilterRuleRequestDict` | `amazon_ec2/models/action_modify_traffic_mirror_filter_rule_request.py` |

