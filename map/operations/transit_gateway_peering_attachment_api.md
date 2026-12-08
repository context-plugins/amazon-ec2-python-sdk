<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayPeeringAttachmentApi — operations

Accessor: `client.transit_gateway_peering_attachment_api` · Source: `amazon_ec2/apis/transit_gateway_peering_attachment_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_peering_attachment_api.accept_transit_gateway_peering_attachment

- **Route**: `POST /?Action=AcceptTransitGatewayPeeringAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_transit_gateway_peering_attachment(body: ActionAcceptTransitGatewayPeeringAttachmentRequest | ActionAcceptTransitGatewayPeeringAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAcceptTransitGatewayPeeringAttachmentRequest` | `amazon_ec2/models/action_accept_transit_gateway_peering_attachment_request.py` |
| `ActionAcceptTransitGatewayPeeringAttachmentRequestDict` | `amazon_ec2/models/action_accept_transit_gateway_peering_attachment_request.py` |

### client.transit_gateway_peering_attachment_api.create_transit_gateway_peering_attachment

- **Route**: `POST /?Action=CreateTransitGatewayPeeringAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_peering_attachment(body: ActionCreateTransitGatewayPeeringAttachmentRequest | ActionCreateTransitGatewayPeeringAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayPeeringAttachmentRequest` | `amazon_ec2/models/action_create_transit_gateway_peering_attachment_request.py` |
| `ActionCreateTransitGatewayPeeringAttachmentRequestDict` | `amazon_ec2/models/action_create_transit_gateway_peering_attachment_request.py` |

### client.transit_gateway_peering_attachment_api.delete_transit_gateway_peering_attachment

- **Route**: `POST /?Action=DeleteTransitGatewayPeeringAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_peering_attachment(body: ActionDeleteTransitGatewayPeeringAttachmentRequest | ActionDeleteTransitGatewayPeeringAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayPeeringAttachmentRequest` | `amazon_ec2/models/action_delete_transit_gateway_peering_attachment_request.py` |
| `ActionDeleteTransitGatewayPeeringAttachmentRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_peering_attachment_request.py` |

### client.transit_gateway_peering_attachment_api.describe_transit_gateway_peering_attachments

- **Route**: `POST /?Action=DescribeTransitGatewayPeeringAttachments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_transit_gateway_peering_attachments(body: ActionDescribeTransitGatewayPeeringAttachmentsRequest | ActionDescribeTransitGatewayPeeringAttachmentsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTransitGatewayPeeringAttachmentsRequest` | `amazon_ec2/models/action_describe_transit_gateway_peering_attachments_request.py` |
| `ActionDescribeTransitGatewayPeeringAttachmentsRequestDict` | `amazon_ec2/models/action_describe_transit_gateway_peering_attachments_request.py` |

### client.transit_gateway_peering_attachment_api.reject_transit_gateway_peering_attachment

- **Route**: `POST /?Action=RejectTransitGatewayPeeringAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_transit_gateway_peering_attachment(body: ActionRejectTransitGatewayPeeringAttachmentRequest | ActionRejectTransitGatewayPeeringAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRejectTransitGatewayPeeringAttachmentRequest` | `amazon_ec2/models/action_reject_transit_gateway_peering_attachment_request.py` |
| `ActionRejectTransitGatewayPeeringAttachmentRequestDict` | `amazon_ec2/models/action_reject_transit_gateway_peering_attachment_request.py` |

