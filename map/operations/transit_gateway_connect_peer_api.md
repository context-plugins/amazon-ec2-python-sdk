<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayConnectPeerApi — operations

Accessor: `client.transit_gateway_connect_peer_api` · Source: `amazon_ec2/apis/transit_gateway_connect_peer_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_connect_peer_api.create_transit_gateway_connect_peer

- **Route**: `POST /?Action=CreateTransitGatewayConnectPeer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_connect_peer(body: ActionCreateTransitGatewayConnectPeerRequest | ActionCreateTransitGatewayConnectPeerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayConnectPeerRequest` | `amazon_ec2/models/action_create_transit_gateway_connect_peer_request.py` |
| `ActionCreateTransitGatewayConnectPeerRequestDict` | `amazon_ec2/models/action_create_transit_gateway_connect_peer_request.py` |

### client.transit_gateway_connect_peer_api.delete_transit_gateway_connect_peer

- **Route**: `POST /?Action=DeleteTransitGatewayConnectPeer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_connect_peer(body: ActionDeleteTransitGatewayConnectPeerRequest | ActionDeleteTransitGatewayConnectPeerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayConnectPeerRequest` | `amazon_ec2/models/action_delete_transit_gateway_connect_peer_request.py` |
| `ActionDeleteTransitGatewayConnectPeerRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_connect_peer_request.py` |

### client.transit_gateway_connect_peer_api.describe_transit_gateway_connect_peers

- **Route**: `POST /?Action=DescribeTransitGatewayConnectPeers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_transit_gateway_connect_peers(body: ActionDescribeTransitGatewayConnectPeersRequest | ActionDescribeTransitGatewayConnectPeersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTransitGatewayConnectPeersRequest` | `amazon_ec2/models/action_describe_transit_gateway_connect_peers_request.py` |
| `ActionDescribeTransitGatewayConnectPeersRequestDict` | `amazon_ec2/models/action_describe_transit_gateway_connect_peers_request.py` |

