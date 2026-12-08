<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamPolicyApi — operations

Accessor: `client.ipam_policy_api` · Source: `amazon_ec2/apis/ipam_policy_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_policy_api.create_ipam_policy

- **Route**: `POST /?Action=CreateIpamPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ipam_policy(body: ActionCreateIpamPolicyRequest | ActionCreateIpamPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateIpamPolicyRequest` | `amazon_ec2/models/action_create_ipam_policy_request.py` |
| `ActionCreateIpamPolicyRequestDict` | `amazon_ec2/models/action_create_ipam_policy_request.py` |

### client.ipam_policy_api.delete_ipam_policy

- **Route**: `POST /?Action=DeleteIpamPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ipam_policy(body: ActionDeleteIpamPolicyRequest | ActionDeleteIpamPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteIpamPolicyRequest` | `amazon_ec2/models/action_delete_ipam_policy_request.py` |
| `ActionDeleteIpamPolicyRequestDict` | `amazon_ec2/models/action_delete_ipam_policy_request.py` |

### client.ipam_policy_api.describe_ipam_policies

- **Route**: `POST /?Action=DescribeIpamPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipam_policies(body: ActionDescribeIpamPoliciesRequest | ActionDescribeIpamPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamPoliciesRequest` | `amazon_ec2/models/action_describe_ipam_policies_request.py` |
| `ActionDescribeIpamPoliciesRequestDict` | `amazon_ec2/models/action_describe_ipam_policies_request.py` |

### client.ipam_policy_api.disable_ipam_policy

- **Route**: `POST /?Action=DisableIpamPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_ipam_policy(body: ActionDisableIpamPolicyRequest | ActionDisableIpamPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableIpamPolicyRequest` | `amazon_ec2/models/action_disable_ipam_policy_request.py` |
| `ActionDisableIpamPolicyRequestDict` | `amazon_ec2/models/action_disable_ipam_policy_request.py` |

### client.ipam_policy_api.enable_ipam_policy

- **Route**: `POST /?Action=EnableIpamPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_ipam_policy(body: ActionEnableIpamPolicyRequest | ActionEnableIpamPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableIpamPolicyRequest` | `amazon_ec2/models/action_enable_ipam_policy_request.py` |
| `ActionEnableIpamPolicyRequestDict` | `amazon_ec2/models/action_enable_ipam_policy_request.py` |

