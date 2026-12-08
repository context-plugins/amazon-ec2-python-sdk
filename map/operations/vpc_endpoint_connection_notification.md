<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcEndpointConnectionNotification — operations

Accessor: `client.vpc_endpoint_connection_notification` · Source: `amazon_ec2/apis/vpc_endpoint_connection_notification.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_endpoint_connection_notification.create_vpc_endpoint_connection_notification

- **Route**: `POST /?Action=CreateVpcEndpointConnectionNotification`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpc_endpoint_connection_notification(body: ActionCreateVpcEndpointConnectionNotificationRequest | ActionCreateVpcEndpointConnectionNotificationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateVpcEndpointConnectionNotificationRequest` | `amazon_ec2/models/action_create_vpc_endpoint_connection_notification_request.py` |
| `ActionCreateVpcEndpointConnectionNotificationRequestDict` | `amazon_ec2/models/action_create_vpc_endpoint_connection_notification_request.py` |

### client.vpc_endpoint_connection_notification.delete_vpc_endpoint_connection_notifications

- **Route**: `POST /?Action=DeleteVpcEndpointConnectionNotifications`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpc_endpoint_connection_notifications(body: ActionDeleteVpcEndpointConnectionNotificationsRequest | ActionDeleteVpcEndpointConnectionNotificationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteVpcEndpointConnectionNotificationsRequest` | `amazon_ec2/models/action_delete_vpc_endpoint_connection_notifications_request.py` |
| `ActionDeleteVpcEndpointConnectionNotificationsRequestDict` | `amazon_ec2/models/action_delete_vpc_endpoint_connection_notifications_request.py` |

### client.vpc_endpoint_connection_notification.describe_vpc_endpoint_connection_notifications

- **Route**: `POST /?Action=DescribeVpcEndpointConnectionNotifications`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_endpoint_connection_notifications(body: ActionDescribeVpcEndpointConnectionNotificationsRequest | ActionDescribeVpcEndpointConnectionNotificationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcEndpointConnectionNotificationsRequest` | `amazon_ec2/models/action_describe_vpc_endpoint_connection_notifications_request.py` |
| `ActionDescribeVpcEndpointConnectionNotificationsRequestDict` | `amazon_ec2/models/action_describe_vpc_endpoint_connection_notifications_request.py` |

### client.vpc_endpoint_connection_notification.modify_vpc_endpoint_connection_notification

- **Route**: `POST /?Action=ModifyVpcEndpointConnectionNotification`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_vpc_endpoint_connection_notification(body: ActionModifyVpcEndpointConnectionNotificationRequest | ActionModifyVpcEndpointConnectionNotificationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionModifyVpcEndpointConnectionNotificationRequest` | `amazon_ec2/models/action_modify_vpc_endpoint_connection_notification_request.py` |
| `ActionModifyVpcEndpointConnectionNotificationRequestDict` | `amazon_ec2/models/action_modify_vpc_endpoint_connection_notification_request.py` |

