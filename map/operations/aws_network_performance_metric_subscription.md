<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsNetworkPerformanceMetricSubscription — operations

Accessor: `client.aws_network_performance_metric_subscription` · Source: `amazon_ec2/apis/aws_network_performance_metric_subscription.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_network_performance_metric_subscription.describe_aws_network_performance_metric_subscriptions

- **Route**: `POST /?Action=DescribeAwsNetworkPerformanceMetricSubscriptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_aws_network_performance_metric_subscriptions(body: ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequest | ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequest` | `amazon_ec2/models/action_describe_aws_network_performance_metric_subscriptions_request.py` |
| `ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict` | `amazon_ec2/models/action_describe_aws_network_performance_metric_subscriptions_request.py` |

### client.aws_network_performance_metric_subscription.disable_aws_network_performance_metric_subscription

- **Route**: `POST /?Action=DisableAwsNetworkPerformanceMetricSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_aws_network_performance_metric_subscription(body: ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest | ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest` | `amazon_ec2/models/action_disable_aws_network_performance_metric_subscription_request.py` |
| `ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict` | `amazon_ec2/models/action_disable_aws_network_performance_metric_subscription_request.py` |

### client.aws_network_performance_metric_subscription.enable_aws_network_performance_metric_subscription

- **Route**: `POST /?Action=EnableAwsNetworkPerformanceMetricSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_aws_network_performance_metric_subscription(body: ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest | ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest` | `amazon_ec2/models/action_enable_aws_network_performance_metric_subscription_request.py` |
| `ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict` | `amazon_ec2/models/action_enable_aws_network_performance_metric_subscription_request.py` |

