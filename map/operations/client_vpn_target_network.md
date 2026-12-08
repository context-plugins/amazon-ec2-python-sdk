<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClientVpnTargetNetwork — operations

Accessor: `client.client_vpn_target_network` · Source: `amazon_ec2/apis/client_vpn_target_network.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.client_vpn_target_network.associate_client_vpn_target_network

- **Route**: `POST /?Action=AssociateClientVpnTargetNetwork`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_client_vpn_target_network(body: ActionAssociateClientVpnTargetNetworkRequest | ActionAssociateClientVpnTargetNetworkRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateClientVpnTargetNetworkRequest` | `amazon_ec2/models/action_associate_client_vpn_target_network_request.py` |
| `ActionAssociateClientVpnTargetNetworkRequestDict` | `amazon_ec2/models/action_associate_client_vpn_target_network_request.py` |

### client.client_vpn_target_network.describe_client_vpn_target_networks

- **Route**: `POST /?Action=DescribeClientVpnTargetNetworks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_client_vpn_target_networks(body: ActionDescribeClientVpnTargetNetworksRequest | ActionDescribeClientVpnTargetNetworksRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeClientVpnTargetNetworksRequest` | `amazon_ec2/models/action_describe_client_vpn_target_networks_request.py` |
| `ActionDescribeClientVpnTargetNetworksRequestDict` | `amazon_ec2/models/action_describe_client_vpn_target_networks_request.py` |

### client.client_vpn_target_network.disassociate_client_vpn_target_network

- **Route**: `POST /?Action=DisassociateClientVpnTargetNetwork`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_client_vpn_target_network(body: ActionDisassociateClientVpnTargetNetworkRequest | ActionDisassociateClientVpnTargetNetworkRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateClientVpnTargetNetworkRequest` | `amazon_ec2/models/action_disassociate_client_vpn_target_network_request.py` |
| `ActionDisassociateClientVpnTargetNetworkRequestDict` | `amazon_ec2/models/action_disassociate_client_vpn_target_network_request.py` |

