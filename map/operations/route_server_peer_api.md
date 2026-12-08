<!-- Generated file — do not edit; regenerated with the SDK. -->

# RouteServerPeerApi — operations

Accessor: `client.route_server_peer_api` · Source: `amazon_ec2/apis/route_server_peer_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.route_server_peer_api.create_route_server_peer

- **Route**: `POST /?Action=CreateRouteServerPeer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_route_server_peer(body: ActionCreateRouteServerPeerRequest | ActionCreateRouteServerPeerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateRouteServerPeerRequest` | `amazon_ec2/models/action_create_route_server_peer_request.py` |
| `ActionCreateRouteServerPeerRequestDict` | `amazon_ec2/models/action_create_route_server_peer_request.py` |

### client.route_server_peer_api.delete_route_server_peer

- **Route**: `POST /?Action=DeleteRouteServerPeer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_route_server_peer(body: ActionDeleteRouteServerPeerRequest | ActionDeleteRouteServerPeerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteRouteServerPeerRequest` | `amazon_ec2/models/action_delete_route_server_peer_request.py` |
| `ActionDeleteRouteServerPeerRequestDict` | `amazon_ec2/models/action_delete_route_server_peer_request.py` |

### client.route_server_peer_api.describe_route_server_peers

- **Route**: `POST /?Action=DescribeRouteServerPeers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_route_server_peers(body: ActionDescribeRouteServerPeersRequest | ActionDescribeRouteServerPeersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeRouteServerPeersRequest` | `amazon_ec2/models/action_describe_route_server_peers_request.py` |
| `ActionDescribeRouteServerPeersRequestDict` | `amazon_ec2/models/action_describe_route_server_peers_request.py` |

