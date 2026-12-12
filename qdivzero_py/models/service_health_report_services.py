from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.service_health_status import ServiceHealthStatus


T = TypeVar("T", bound="ServiceHealthReportServices")


@_attrs_define
class ServiceHealthReportServices:
    """
    Attributes:
        account (ServiceHealthStatus):
        audit (ServiceHealthStatus):
        auth (ServiceHealthStatus):
        billing (ServiceHealthStatus):
        firewall (ServiceHealthStatus):
        hpcprovider (ServiceHealthStatus):
        inference (ServiceHealthStatus):
        notifications (ServiceHealthStatus):
        selfagent (ServiceHealthStatus):
        storage (ServiceHealthStatus):
        templates (ServiceHealthStatus):
        tools (ServiceHealthStatus):
        vectordb (ServiceHealthStatus):
    """

    account: ServiceHealthStatus
    audit: ServiceHealthStatus
    auth: ServiceHealthStatus
    billing: ServiceHealthStatus
    firewall: ServiceHealthStatus
    hpcprovider: ServiceHealthStatus
    inference: ServiceHealthStatus
    notifications: ServiceHealthStatus
    selfagent: ServiceHealthStatus
    storage: ServiceHealthStatus
    templates: ServiceHealthStatus
    tools: ServiceHealthStatus
    vectordb: ServiceHealthStatus

    def to_dict(self) -> dict[str, Any]:
        account = self.account.to_dict()

        audit = self.audit.to_dict()

        auth = self.auth.to_dict()

        billing = self.billing.to_dict()

        firewall = self.firewall.to_dict()

        hpcprovider = self.hpcprovider.to_dict()

        inference = self.inference.to_dict()

        notifications = self.notifications.to_dict()

        selfagent = self.selfagent.to_dict()

        storage = self.storage.to_dict()

        templates = self.templates.to_dict()

        tools = self.tools.to_dict()

        vectordb = self.vectordb.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "account": account,
                "audit": audit,
                "auth": auth,
                "billing": billing,
                "firewall": firewall,
                "hpcprovider": hpcprovider,
                "inference": inference,
                "notifications": notifications,
                "selfagent": selfagent,
                "storage": storage,
                "templates": templates,
                "tools": tools,
                "vectordb": vectordb,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_health_status import ServiceHealthStatus

        d = dict(src_dict)
        account = ServiceHealthStatus.from_dict(d.pop("account"))

        audit = ServiceHealthStatus.from_dict(d.pop("audit"))

        auth = ServiceHealthStatus.from_dict(d.pop("auth"))

        billing = ServiceHealthStatus.from_dict(d.pop("billing"))

        firewall = ServiceHealthStatus.from_dict(d.pop("firewall"))

        hpcprovider = ServiceHealthStatus.from_dict(d.pop("hpcprovider"))

        inference = ServiceHealthStatus.from_dict(d.pop("inference"))

        notifications = ServiceHealthStatus.from_dict(d.pop("notifications"))

        selfagent = ServiceHealthStatus.from_dict(d.pop("selfagent"))

        storage = ServiceHealthStatus.from_dict(d.pop("storage"))

        templates = ServiceHealthStatus.from_dict(d.pop("templates"))

        tools = ServiceHealthStatus.from_dict(d.pop("tools"))

        vectordb = ServiceHealthStatus.from_dict(d.pop("vectordb"))

        service_health_report_services = cls(
            account=account,
            audit=audit,
            auth=auth,
            billing=billing,
            firewall=firewall,
            hpcprovider=hpcprovider,
            inference=inference,
            notifications=notifications,
            selfagent=selfagent,
            storage=storage,
            templates=templates,
            tools=tools,
            vectordb=vectordb,
        )

        return service_health_report_services
