<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayRouteTableAnnouncementApi — operations

Accessor: `client.transit_gateway_route_table_announcement_api` · Source: `amazon_ec2/apis/transit_gateway_route_table_announcement_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_route_table_announcement_api.create_transit_gateway_route_table_announcement

- **Route**: `POST /?Action=CreateTransitGatewayRouteTableAnnouncement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_route_table_announcement(body: ActionCreateTransitGatewayRouteTableAnnouncementRequest | ActionCreateTransitGatewayRouteTableAnnouncementRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayRouteTableAnnouncementRequest` | `amazon_ec2/models/action_create_transit_gateway_route_table_announcement_request.py` |
| `ActionCreateTransitGatewayRouteTableAnnouncementRequestDict` | `amazon_ec2/models/action_create_transit_gateway_route_table_announcement_request.py` |

### client.transit_gateway_route_table_announcement_api.delete_transit_gateway_route_table_announcement

- **Route**: `POST /?Action=DeleteTransitGatewayRouteTableAnnouncement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_route_table_announcement(body: ActionDeleteTransitGatewayRouteTableAnnouncementRequest | ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayRouteTableAnnouncementRequest` | `amazon_ec2/models/action_delete_transit_gateway_route_table_announcement_request.py` |
| `ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_route_table_announcement_request.py` |

### client.transit_gateway_route_table_announcement_api.describe_transit_gateway_route_table_announcements

- **Route**: `POST /?Action=DescribeTransitGatewayRouteTableAnnouncements`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_transit_gateway_route_table_announcements(body: ActionDescribeTransitGatewayRouteTableAnnouncementsRequest | ActionDescribeTransitGatewayRouteTableAnnouncementsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTransitGatewayRouteTableAnnouncementsRequest` | `amazon_ec2/models/action_describe_transit_gateway_route_table_announcements_request.py` |
| `ActionDescribeTransitGatewayRouteTableAnnouncementsRequestDict` | `amazon_ec2/models/action_describe_transit_gateway_route_table_announcements_request.py` |

