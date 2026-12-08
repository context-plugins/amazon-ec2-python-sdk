<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamRoutingPolicyRegistrationApi — operations

Accessor: `client.ipam_routing_policy_registration_api` · Source: `amazon_ec2/apis/ipam_routing_policy_registration_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_routing_policy_registration_api.batch_modify_ipam_routing_policy_registrations

- **Route**: `POST /?Action=BatchModifyIpamRoutingPolicyRegistrations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_modify_ipam_routing_policy_registrations(body: ActionBatchModifyIpamRoutingPolicyRegistrationsRequest | ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionBatchModifyIpamRoutingPolicyRegistrationsRequest` | `amazon_ec2/models/action_batch_modify_ipam_routing_policy_registrations_request.py` |
| `ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict` | `amazon_ec2/models/action_batch_modify_ipam_routing_policy_registrations_request.py` |

### client.ipam_routing_policy_registration_api.create_ipam_routing_policy_registration

- **Route**: `POST /?Action=CreateIpamRoutingPolicyRegistration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ipam_routing_policy_registration(body: ActionCreateIpamRoutingPolicyRegistrationRequest | ActionCreateIpamRoutingPolicyRegistrationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateIpamRoutingPolicyRegistrationRequest` | `amazon_ec2/models/action_create_ipam_routing_policy_registration_request.py` |
| `ActionCreateIpamRoutingPolicyRegistrationRequestDict` | `amazon_ec2/models/action_create_ipam_routing_policy_registration_request.py` |

### client.ipam_routing_policy_registration_api.delete_ipam_routing_policy_registration

- **Route**: `POST /?Action=DeleteIpamRoutingPolicyRegistration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ipam_routing_policy_registration(body: ActionDeleteIpamRoutingPolicyRegistrationRequest | ActionDeleteIpamRoutingPolicyRegistrationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteIpamRoutingPolicyRegistrationRequest` | `amazon_ec2/models/action_delete_ipam_routing_policy_registration_request.py` |
| `ActionDeleteIpamRoutingPolicyRegistrationRequestDict` | `amazon_ec2/models/action_delete_ipam_routing_policy_registration_request.py` |

### client.ipam_routing_policy_registration_api.get_ipam_routing_policy_registrations

- **Route**: `POST /?Action=GetIpamRoutingPolicyRegistrations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ipam_routing_policy_registrations(body: ActionGetIpamRoutingPolicyRegistrationsRequest | ActionGetIpamRoutingPolicyRegistrationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetIpamRoutingPolicyRegistrationsRequest` | `amazon_ec2/models/action_get_ipam_routing_policy_registrations_request.py` |
| `ActionGetIpamRoutingPolicyRegistrationsRequestDict` | `amazon_ec2/models/action_get_ipam_routing_policy_registrations_request.py` |

### client.ipam_routing_policy_registration_api.modify_ipam_routing_policy_registration

- **Route**: `POST /?Action=ModifyIpamRoutingPolicyRegistration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_ipam_routing_policy_registration(body: ActionModifyIpamRoutingPolicyRegistrationRequest | ActionModifyIpamRoutingPolicyRegistrationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyIpamRoutingPolicyRegistrationRequest` | `amazon_ec2/models/action_modify_ipam_routing_policy_registration_request.py` |
| `ActionModifyIpamRoutingPolicyRegistrationRequestDict` | `amazon_ec2/models/action_modify_ipam_routing_policy_registration_request.py` |

