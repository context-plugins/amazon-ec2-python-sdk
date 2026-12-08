<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayVpcAttachmentApi — operations

Accessor: `client.transit_gateway_vpc_attachment_api` · Source: `amazon_ec2/apis/transit_gateway_vpc_attachment_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_vpc_attachment_api.accept_transit_gateway_vpc_attachment

- **Route**: `POST /?Action=AcceptTransitGatewayVpcAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_transit_gateway_vpc_attachment(body: ActionAcceptTransitGatewayVpcAttachmentRequest | ActionAcceptTransitGatewayVpcAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAcceptTransitGatewayVpcAttachmentRequest` | `amazon_ec2/models/action_accept_transit_gateway_vpc_attachment_request.py` |
| `ActionAcceptTransitGatewayVpcAttachmentRequestDict` | `amazon_ec2/models/action_accept_transit_gateway_vpc_attachment_request.py` |

### client.transit_gateway_vpc_attachment_api.create_transit_gateway_vpc_attachment

- **Route**: `POST /?Action=CreateTransitGatewayVpcAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_vpc_attachment(body: ActionCreateTransitGatewayVpcAttachmentRequest | ActionCreateTransitGatewayVpcAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayVpcAttachmentRequest` | `amazon_ec2/models/action_create_transit_gateway_vpc_attachment_request.py` |
| `ActionCreateTransitGatewayVpcAttachmentRequestDict` | `amazon_ec2/models/action_create_transit_gateway_vpc_attachment_request.py` |

### client.transit_gateway_vpc_attachment_api.delete_transit_gateway_vpc_attachment

- **Route**: `POST /?Action=DeleteTransitGatewayVpcAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_vpc_attachment(body: ActionDeleteTransitGatewayVpcAttachmentRequest | ActionDeleteTransitGatewayVpcAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayVpcAttachmentRequest` | `amazon_ec2/models/action_delete_transit_gateway_vpc_attachment_request.py` |
| `ActionDeleteTransitGatewayVpcAttachmentRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_vpc_attachment_request.py` |

### client.transit_gateway_vpc_attachment_api.describe_transit_gateway_vpc_attachments

- **Route**: `POST /?Action=DescribeTransitGatewayVpcAttachments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_transit_gateway_vpc_attachments(body: ActionDescribeTransitGatewayVpcAttachmentsRequest | ActionDescribeTransitGatewayVpcAttachmentsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTransitGatewayVpcAttachmentsRequest` | `amazon_ec2/models/action_describe_transit_gateway_vpc_attachments_request.py` |
| `ActionDescribeTransitGatewayVpcAttachmentsRequestDict` | `amazon_ec2/models/action_describe_transit_gateway_vpc_attachments_request.py` |

### client.transit_gateway_vpc_attachment_api.modify_transit_gateway_vpc_attachment

- **Route**: `POST /?Action=ModifyTransitGatewayVpcAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_transit_gateway_vpc_attachment(body: ActionModifyTransitGatewayVpcAttachmentRequest | ActionModifyTransitGatewayVpcAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyTransitGatewayVpcAttachmentRequest` | `amazon_ec2/models/action_modify_transit_gateway_vpc_attachment_request.py` |
| `ActionModifyTransitGatewayVpcAttachmentRequestDict` | `amazon_ec2/models/action_modify_transit_gateway_vpc_attachment_request.py` |

### client.transit_gateway_vpc_attachment_api.reject_transit_gateway_vpc_attachment

- **Route**: `POST /?Action=RejectTransitGatewayVpcAttachment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_transit_gateway_vpc_attachment(body: ActionRejectTransitGatewayVpcAttachmentRequest | ActionRejectTransitGatewayVpcAttachmentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRejectTransitGatewayVpcAttachmentRequest` | `amazon_ec2/models/action_reject_transit_gateway_vpc_attachment_request.py` |
| `ActionRejectTransitGatewayVpcAttachmentRequestDict` | `amazon_ec2/models/action_reject_transit_gateway_vpc_attachment_request.py` |

