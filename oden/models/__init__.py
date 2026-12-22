# coding: utf-8

# flake8: noqa
"""
    Oden API

    The Oden Private Partner API exposes RESTful API endpoints for clients to get, create and update data on the Oden Platform.  The API is based on the OpenAPI 3.0 specification. ### Current Version The URL, and host, for the current version is [https://api.oden.app/v2](https://api.oden.app/v2).  ### Oden's Data Model - **Organization**: This represents the Organization registered as an Oden customer. An organization has an associated collection of users, factories, lines, etc. This is the entity a specific authentication token is associated with. - **Asset** or **Machinegroup**: Assets, or machinegroups, are collections of machines, which may either be a **Factory** or a **Line**:   - **Factory**: Factories are collections of lines, representing a particular manufacturing location.     - **Line**: Lines are collections of machines, often representing a particular production line. Lines may also have **Products** mapped to them, indicating what is currently being manufactured by the specific line.       - **Machine**: Machines are the physical machines that make up a line - **Product**: Products capture what entities a manufacturer produces - **Interval**: An interval is a period of time that takes place on a manufacturing line and expresses some business concern. It's Oden's way of making metrics aggregatable, traceable, and relatable to a manufacturer.   - **Run**: A run is a production interval that labels a period of production as being work on some single product   - **Batch**: A batch is a production interval that represents a portion of a particular run   - **State**: A state is an interval that tracks the availability or utilization of a line     - **State Category**: A state category describes what state a line is in - such as ex. uptime, downtime, scrapping, etc.     - **State Reason**: A state reason describes why a line is in a particular state - such as \"maintenance\" being a reason for the category \"downtime\".   - **Custom**: A custom interval can track any other type of interval-based data a manufacturer might want to analyze. These are created on a per-factory basis. - **Target**: Targets specify values and upper/lower thresholds for metrics when specific products are running on specific lines - **Scrap/Yield**: Scrap/yield output specifies amount of produced product on a line during either a run or batch interval. Oden will categorize all output as either scrap or yield - as specified by the Scrap Yield Schema for a given factory. If you have other categories, like rework/blocked/off-grade, you must choose between categorizing those amounts as either good or bad production by specifying as scrap or yield. Clients may also add scrap codes (i.e., reasons) to a given Scrap Yield Data entry.   - **Scrap Code**: A scrap code is a code that explains the reason for a scrap/yield raw data input - such as \"Rework\" - **Quality Test**: Quality Tests are results of quality assurance tests done on site, and uploaded to Oden. They may be attached to a single Batch or Run. - **Metric**: Known in factories as \"tags\", metrics are the raw data that is collected by Oden from the machines and devices on the factory floor. - **Metric Group**: Metric groups are metrics that represent the same thing across different lines. They provide common display names for tags and allow labeling groups of tags as measuring key types of data like performance or production. - **Maintenance Work Order**: A maintenance work order can be used to track work orders maintained in MaintainX and associate them with an Oden line.   ### Best Practices Under the current implementation, the Oden API does not rate limit requests from clients.  However, rate limiting will be introduced in the near future and it is recommended that users design their API clients to not exceed a request rate of **one per second**.  ### Schema All v2 API access is over HTTPS and accessed from https://api.oden.app/v2 All data is sent and received as JSON.  API requests with duplicate keys will process only the data for the first key detected and ignore the rest, so it's not recommended. Batching multiple messages in this way is currently not possible.   - Example of duplicate key in JSON: {\"raw_data\":{\"scrap\":\"10\",\"scrap\":\"100\"}}  All timestamps are returned in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Times) format:    `YYYY-MM-DDTHH:MM:SSZ`  All durations are returned in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Times) format with the largest unit of time being the hour:     `PT[n]H[n]M[n]S`  All timestamps sent to the API in POST requests should be in ISO 8601 format. ### HTTP Verbs The ONLY HTTP call type (sometimes called *verb* or *method*) used within Oden's API is **POST**. There are three actions supported via a **POST**; call, search, set, and delete, together supporting CRUD operations;   - **search** requests are used to search for and *read* objects in the Oden Platform       - All Oden Objects may be uniquely identified by some combination of, or a single, parameter.         - Ex a `line` my be identified by either:           - `id`           - `name` AND `factory`   - **set** requests are used to *create* or *update* objects   - **delete** requests are used to *delete* objects. If a delete endpoint is not yet implemented for a given object, users may choose to update the values of a specific entity to null or 0 values.  ### URI Components All endpoints may be accessed with the URI pattern: `https://api.oden.app/v2/{object}/{action}`  Where:   - `object` is the name of the object being requested:        - `factory`, `quality_test`, `interval`, `line`, etc...   - `action` is the name of the action being requested     - `search` , `set` , `delete`  e.g. `https://api.oden.app/v2/factory/search`  # Authentication Clients can authenticate through the v2 API using a Token provided by Oden. Tokens are opaque strings similar to [Bearer](https://swagger.io/docs/specification/authentication/bearer-authentication/) tokens that the client must pass in the [HTTP Authorization request header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Authorization) in every request. The syntax is as follows:  `Authorization: <type> <credentials>`  Where \\<type\\> is \"Token\" and \\<credentials\\> is the Token string. For example:  `Authorization: Token tokenStringProvidedByOden`  Authenticating with an invalid Token will return `401 Unauthorized Error`.  Authenticating with a Token that is not authorized to read requested data will return `403 Forbidden Error`.  Some endpoints may require requests to be broken out by machinegroup (i.e., line or factory) and the number of requests would scale accordingly. This multiplicity should be taken into consideration when deciding on the frequency the API client makes requests to the Oden endpoints.  To authenticate in this [UI](https://api.oden.app/v2/ui/), click the Lock icon, and copy/paste the token into the Authorize box. 

    The version of the OpenAPI document: 2.0.0
    Contact: support@oden.io
    Generated by OpenAPI Generator (https://openapi-generator.tech)

    Do not edit the class manually.
"""  # noqa: E501

# import models into model package
from oden.models.alert import Alert
from oden.models.alert_bound import AlertBound
from oden.models.alert_kind import AlertKind
from oden.models.alert_subscription import AlertSubscription
from oden.models.batch_metadata import BatchMetadata
from oden.models.bulk_delete_intervals200_response import BulkDeleteIntervals200Response
from oden.models.bulk_delete_quality_tests_request import BulkDeleteQualityTestsRequest
from oden.models.bulk_set_targets_request import BulkSetTargetsRequest
from oden.models.bulk_update_intervals200_response import BulkUpdateIntervals200Response
from oden.models.bulk_update_intervals200_response_failed_intervals_inner import BulkUpdateIntervals200ResponseFailedIntervalsInner
from oden.models.calculated_metric import CalculatedMetric
from oden.models.custom_metadata import CustomMetadata
from oden.models.dashboard_column_spec import DashboardColumnSpec
from oden.models.dashboard_execute_filters import DashboardExecuteFilters
from oden.models.dashboard_execute_filters_custom_intervals_inner import DashboardExecuteFiltersCustomIntervalsInner
from oden.models.dashboard_execute_filters_lines_inner import DashboardExecuteFiltersLinesInner
from oden.models.dashboard_execute_filters_states import DashboardExecuteFiltersStates
from oden.models.dashboard_execute_filters_states_state_category_and_reasons_inner import DashboardExecuteFiltersStatesStateCategoryAndReasonsInner
from oden.models.dashboard_execute_range import DashboardExecuteRange
from oden.models.dashboard_execute_request import DashboardExecuteRequest
from oden.models.dashboard_execute_result import DashboardExecuteResult
from oden.models.dashboard_execute_result_range import DashboardExecuteResultRange
from oden.models.delete_calculated_metric_request import DeleteCalculatedMetricRequest
from oden.models.delete_metric_group_request import DeleteMetricGroupRequest
from oden.models.delete_metric_interval_type_mapping_request import DeleteMetricIntervalTypeMappingRequest
from oden.models.delete_metrics_request import DeleteMetricsRequest
from oden.models.delete_state_reasons_request import DeleteStateReasonsRequest
from oden.models.device import Device
from oden.models.disable_alert_request import DisableAlertRequest
from oden.models.factory import Factory
from oden.models.generic_error import GenericError
from oden.models.get_page_request import GetPageRequest
from oden.models.get_process_ai_config_request import GetProcessAiConfigRequest
from oden.models.interval import Interval
from oden.models.interval_bulk_create import IntervalBulkCreate
from oden.models.interval_bulk_delete import IntervalBulkDelete
from oden.models.interval_bulk_update import IntervalBulkUpdate
from oden.models.interval_metadata import IntervalMetadata
from oden.models.interval_type import IntervalType
from oden.models.interval_type_line_workflow import IntervalTypeLineWorkflow
from oden.models.interval_type_set import IntervalTypeSet
from oden.models.interval_type_workflow_type import IntervalTypeWorkflowType
from oden.models.line import Line
from oden.models.machine import Machine
from oden.models.maintenance_work_order import MaintenanceWorkOrder
from oden.models.match import Match
from oden.models.metric import Metric
from oden.models.metric_group import MetricGroup
from oden.models.metric_group_label import MetricGroupLabel
from oden.models.metric_group_mapping import MetricGroupMapping
from oden.models.metric_interval_type_mapping import MetricIntervalTypeMapping
from oden.models.metric_type import MetricType
from oden.models.oql_generated_metric import OQLGeneratedMetric
from oden.models.oql_macro import OQLMacro
from oden.models.oql_macro_revision import OQLMacroRevision
from oden.models.oql_query import OQLQuery
from oden.models.page import Page
from oden.models.page_component import PageComponent
from oden.models.page_component_template import PageComponentTemplate
from oden.models.page_revision import PageRevision
from oden.models.page_revision_status import PageRevisionStatus
from oden.models.page_template import PageTemplate
from oden.models.parameter_error import ParameterError
from oden.models.process_ai_config import ProcessAIConfig
from oden.models.product import Product
from oden.models.product_attribute import ProductAttribute
from oden.models.product_mapping import ProductMapping
from oden.models.publish_page_request import PublishPageRequest
from oden.models.quality_schema import QualitySchema
from oden.models.quality_test import QualityTest
from oden.models.restore_oql_macro_revision_request import RestoreOqlMacroRevisionRequest
from oden.models.restore_page_revision_request import RestorePageRevisionRequest
from oden.models.run_metadata import RunMetadata
from oden.models.scheduled_query import ScheduledQuery
from oden.models.scheduled_query_task import ScheduledQueryTask
from oden.models.scheduled_query_task_status import ScheduledQueryTaskStatus
from oden.models.scrap_code import ScrapCode
from oden.models.scrap_yield_data import ScrapYieldData
from oden.models.scrap_yield_schema import ScrapYieldSchema
from oden.models.search_alerts_request import SearchAlertsRequest
from oden.models.search_calculated_metrics_request import SearchCalculatedMetricsRequest
from oden.models.search_devices_request import SearchDevicesRequest
from oden.models.search_interval_type_line_workflows_request import SearchIntervalTypeLineWorkflowsRequest
from oden.models.search_lines400_response import SearchLines400Response
from oden.models.search_lines409_response import SearchLines409Response
from oden.models.search_lines500_response import SearchLines500Response
from oden.models.search_machines_request import SearchMachinesRequest
from oden.models.search_maintenance_work_orders_request import SearchMaintenanceWorkOrdersRequest
from oden.models.search_metric_interval_type_mappings_request import SearchMetricIntervalTypeMappingsRequest
from oden.models.search_metrics_request import SearchMetricsRequest
from oden.models.search_oql_generated_metrics_request import SearchOqlGeneratedMetricsRequest
from oden.models.search_oql_macro_revisions_request import SearchOqlMacroRevisionsRequest
from oden.models.search_oql_macros_request import SearchOqlMacrosRequest
from oden.models.search_page_revisions_request import SearchPageRevisionsRequest
from oden.models.search_pages_request import SearchPagesRequest
from oden.models.search_process_ai_config_revisions_request import SearchProcessAiConfigRevisionsRequest
from oden.models.search_scheduled_queries_request import SearchScheduledQueriesRequest
from oden.models.search_scheduled_query_tasks_request import SearchScheduledQueryTasksRequest
from oden.models.search_scrap_codes_request import SearchScrapCodesRequest
from oden.models.search_scrap_yield_request import SearchScrapYieldRequest
from oden.models.search_windowed_metric_template_functions_request import SearchWindowedMetricTemplateFunctionsRequest
from oden.models.set_alert_request import SetAlertRequest
from oden.models.set_alert_request_subscriptions import SetAlertRequestSubscriptions
from oden.models.set_calculated_metric_request import SetCalculatedMetricRequest
from oden.models.set_calculated_metric_request_components_inner import SetCalculatedMetricRequestComponentsInner
from oden.models.set_calculated_metric_request_machine import SetCalculatedMetricRequestMachine
from oden.models.set_device_request import SetDeviceRequest
from oden.models.set_factory_request import SetFactoryRequest
from oden.models.set_interval_type_line_workflows_request import SetIntervalTypeLineWorkflowsRequest
from oden.models.set_interval_type_line_workflows_request_workflows_inner import SetIntervalTypeLineWorkflowsRequestWorkflowsInner
from oden.models.set_line_request import SetLineRequest
from oden.models.set_machine_request import SetMachineRequest
from oden.models.set_metric_group_labels_request import SetMetricGroupLabelsRequest
from oden.models.set_metric_group_mappings_request import SetMetricGroupMappingsRequest
from oden.models.set_metric_group_request import SetMetricGroupRequest
from oden.models.set_metric_interval_type_mapping_request import SetMetricIntervalTypeMappingRequest
from oden.models.set_metrics_request import SetMetricsRequest
from oden.models.set_metrics_request_metrics_inner import SetMetricsRequestMetricsInner
from oden.models.set_oql_macro_request import SetOqlMacroRequest
from oden.models.set_page_request import SetPageRequest
from oden.models.set_page_request_components_inner import SetPageRequestComponentsInner
from oden.models.set_page_request_labels_inner import SetPageRequestLabelsInner
from oden.models.set_performance_target_request import SetPerformanceTargetRequest
from oden.models.set_process_ai_config_request import SetProcessAiConfigRequest
from oden.models.set_scrap_codes_request import SetScrapCodesRequest
from oden.models.set_scrap_codes_request_scrap_codes_inner import SetScrapCodesRequestScrapCodesInner
from oden.models.set_scrap_yield_request import SetScrapYieldRequest
from oden.models.state_category import StateCategory
from oden.models.state_category_detail import StateCategoryDetail
from oden.models.state_category_search import StateCategorySearch
from oden.models.state_category_set import StateCategorySet
from oden.models.state_category_type import StateCategoryType
from oden.models.state_metadata import StateMetadata
from oden.models.state_reason import StateReason
from oden.models.state_reason_detail import StateReasonDetail
from oden.models.state_reason_search import StateReasonSearch
from oden.models.state_reason_set import StateReasonSet
from oden.models.target import Target
from oden.models.unit import Unit
from oden.models.update_state_reasons_request import UpdateStateReasonsRequest
from oden.models.windowed_metric import WindowedMetric
from oden.models.windowed_metric_source_metrics_inner import WindowedMetricSourceMetricsInner
from oden.models.windowed_metric_template_function import WindowedMetricTemplateFunction
from oden.models.workflow_mode import WorkflowMode

