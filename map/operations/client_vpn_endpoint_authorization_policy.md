<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClientVpnEndpointAuthorizationPolicy — operations

Accessor: `client.client_vpn_endpoint_authorization_policy` · Source: `amazon_ec2/apis/client_vpn_endpoint_authorization_policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.client_vpn_endpoint_authorization_policy.delete_client_vpn_endpoint_authorization_policy

- **Route**: `POST /?Action=DeleteClientVpnEndpointAuthorizationPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_client_vpn_endpoint_authorization_policy(body: ActionDeleteClientVpnEndpointAuthorizationPolicyRequest | ActionDeleteClientVpnEndpointAuthorizationPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteClientVpnEndpointAuthorizationPolicyRequest` | `amazon_ec2/models/action_delete_client_vpn_endpoint_authorization_policy_request.py` |
| `ActionDeleteClientVpnEndpointAuthorizationPolicyRequestDict` | `amazon_ec2/models/action_delete_client_vpn_endpoint_authorization_policy_request.py` |

### client.client_vpn_endpoint_authorization_policy.get_client_vpn_endpoint_authorization_policy

- **Route**: `POST /?Action=GetClientVpnEndpointAuthorizationPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_client_vpn_endpoint_authorization_policy(body: ActionGetClientVpnEndpointAuthorizationPolicyRequest | ActionGetClientVpnEndpointAuthorizationPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetClientVpnEndpointAuthorizationPolicyRequest` | `amazon_ec2/models/action_get_client_vpn_endpoint_authorization_policy_request.py` |
| `ActionGetClientVpnEndpointAuthorizationPolicyRequestDict` | `amazon_ec2/models/action_get_client_vpn_endpoint_authorization_policy_request.py` |

### client.client_vpn_endpoint_authorization_policy.modify_client_vpn_endpoint_authorization_policy

- **Route**: `POST /?Action=ModifyClientVpnEndpointAuthorizationPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_client_vpn_endpoint_authorization_policy(body: ActionModifyClientVpnEndpointAuthorizationPolicyRequest | ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyClientVpnEndpointAuthorizationPolicyRequest` | `amazon_ec2/models/action_modify_client_vpn_endpoint_authorization_policy_request.py` |
| `ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict` | `amazon_ec2/models/action_modify_client_vpn_endpoint_authorization_policy_request.py` |

