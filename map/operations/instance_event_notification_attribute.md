<!-- Generated file — do not edit; regenerated with the SDK. -->

# InstanceEventNotificationAttribute — operations

Accessor: `client.instance_event_notification_attribute` · Source: `amazon_ec2/apis/instance_event_notification_attribute.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instance_event_notification_attribute.deregister_instance_event_notification_attributes

- **Route**: `POST /?Action=DeregisterInstanceEventNotificationAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deregister_instance_event_notification_attributes(body: ActionDeregisterInstanceEventNotificationAttributesRequest | ActionDeregisterInstanceEventNotificationAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeregisterInstanceEventNotificationAttributesRequest` | `amazon_ec2/models/action_deregister_instance_event_notification_attributes_request.py` |
| `ActionDeregisterInstanceEventNotificationAttributesRequestDict` | `amazon_ec2/models/action_deregister_instance_event_notification_attributes_request.py` |

### client.instance_event_notification_attribute.describe_instance_event_notification_attributes

- **Route**: `POST /?Action=DescribeInstanceEventNotificationAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_event_notification_attributes(body: ActionDescribeInstanceEventNotificationAttributesRequest | ActionDescribeInstanceEventNotificationAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceEventNotificationAttributesRequest` | `amazon_ec2/models/action_describe_instance_event_notification_attributes_request.py` |
| `ActionDescribeInstanceEventNotificationAttributesRequestDict` | `amazon_ec2/models/action_describe_instance_event_notification_attributes_request.py` |

### client.instance_event_notification_attribute.register_instance_event_notification_attributes

- **Route**: `POST /?Action=RegisterInstanceEventNotificationAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_instance_event_notification_attributes(body: ActionRegisterInstanceEventNotificationAttributesRequest | ActionRegisterInstanceEventNotificationAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRegisterInstanceEventNotificationAttributesRequest` | `amazon_ec2/models/action_register_instance_event_notification_attributes_request.py` |
| `ActionRegisterInstanceEventNotificationAttributesRequestDict` | `amazon_ec2/models/action_register_instance_event_notification_attributes_request.py` |

