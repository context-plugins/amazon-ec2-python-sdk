<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecurityGroups — operations

Accessor: `client.security_groups` · Source: `amazon_ec2/apis/security_groups.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.security_groups.apply_security_groups_to_client_vpn_target_network

- **Route**: `POST /?Action=ApplySecurityGroupsToClientVpnTargetNetwork`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def apply_security_groups_to_client_vpn_target_network(body: ActionApplySecurityGroupsToClientVpnTargetNetworkRequest | ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionApplySecurityGroupsToClientVpnTargetNetworkRequest` | `amazon_ec2/models/action_apply_security_groups_to_client_vpn_target_network_request.py` |
| `ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict` | `amazon_ec2/models/action_apply_security_groups_to_client_vpn_target_network_request.py` |

### client.security_groups.authorize_security_group_ingress2

- **Route**: `POST /?Action=AuthorizeSecurityGroupIngress`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def authorize_security_group_ingress2(body: ActionAuthorizeSecurityGroupIngressRequest | ActionAuthorizeSecurityGroupIngressRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAuthorizeSecurityGroupIngressRequest` | `amazon_ec2/models/action_authorize_security_group_ingress_request.py` |
| `ActionAuthorizeSecurityGroupIngressRequestDict` | `amazon_ec2/models/action_authorize_security_group_ingress_request.py` |

### client.security_groups.create_security_group

- **Route**: `POST /?Action=CreateSecurityGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_security_group(body: ActionCreateSecurityGroupRequest | ActionCreateSecurityGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateSecurityGroupRequest` | `amazon_ec2/models/action_create_security_group_request.py` |
| `ActionCreateSecurityGroupRequestDict` | `amazon_ec2/models/action_create_security_group_request.py` |

### client.security_groups.delete_security_group

- **Route**: `POST /?Action=DeleteSecurityGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_security_group(body: ActionDeleteSecurityGroupRequest | ActionDeleteSecurityGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteSecurityGroupRequest` | `amazon_ec2/models/action_delete_security_group_request.py` |
| `ActionDeleteSecurityGroupRequestDict` | `amazon_ec2/models/action_delete_security_group_request.py` |

### client.security_groups.describe_security_groups

- **Route**: `POST /?Action=DescribeSecurityGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_security_groups(body: ActionDescribeSecurityGroupsRequest | ActionDescribeSecurityGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSecurityGroupsRequest` | `amazon_ec2/models/action_describe_security_groups_request.py` |
| `ActionDescribeSecurityGroupsRequestDict` | `amazon_ec2/models/action_describe_security_groups_request.py` |

### client.security_groups.get_security_groups_for_vpc

- **Route**: `POST /?Action=GetSecurityGroupsForVpc`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_security_groups_for_vpc(body: ActionGetSecurityGroupsForVpcRequest | ActionGetSecurityGroupsForVpcRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetSecurityGroupsForVpcRequest` | `amazon_ec2/models/action_get_security_groups_for_vpc_request.py` |
| `ActionGetSecurityGroupsForVpcRequestDict` | `amazon_ec2/models/action_get_security_groups_for_vpc_request.py` |

