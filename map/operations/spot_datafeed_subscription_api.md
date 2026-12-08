<!-- Generated file — do not edit; regenerated with the SDK. -->

# SpotDatafeedSubscriptionApi — operations

Accessor: `client.spot_datafeed_subscription_api` · Source: `amazon_ec2/apis/spot_datafeed_subscription_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.spot_datafeed_subscription_api.create_spot_datafeed_subscription

- **Route**: `POST /?Action=CreateSpotDatafeedSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_spot_datafeed_subscription(body: ActionCreateSpotDatafeedSubscriptionRequest | ActionCreateSpotDatafeedSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateSpotDatafeedSubscriptionRequest` | `amazon_ec2/models/action_create_spot_datafeed_subscription_request.py` |
| `ActionCreateSpotDatafeedSubscriptionRequestDict` | `amazon_ec2/models/action_create_spot_datafeed_subscription_request.py` |

### client.spot_datafeed_subscription_api.delete_spot_datafeed_subscription

- **Route**: `POST /?Action=DeleteSpotDatafeedSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_spot_datafeed_subscription(body: ActionDeleteSpotDatafeedSubscriptionRequest | ActionDeleteSpotDatafeedSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteSpotDatafeedSubscriptionRequest` | `amazon_ec2/models/action_delete_spot_datafeed_subscription_request.py` |
| `ActionDeleteSpotDatafeedSubscriptionRequestDict` | `amazon_ec2/models/action_delete_spot_datafeed_subscription_request.py` |

### client.spot_datafeed_subscription_api.describe_spot_datafeed_subscription

- **Route**: `POST /?Action=DescribeSpotDatafeedSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_spot_datafeed_subscription(body: ActionDescribeSpotDatafeedSubscriptionRequest | ActionDescribeSpotDatafeedSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSpotDatafeedSubscriptionRequest` | `amazon_ec2/models/action_describe_spot_datafeed_subscription_request.py` |
| `ActionDescribeSpotDatafeedSubscriptionRequestDict` | `amazon_ec2/models/action_describe_spot_datafeed_subscription_request.py` |

