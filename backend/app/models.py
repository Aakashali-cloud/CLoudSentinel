from enum import Enum
from pydantic import BaseModel


class Severity(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class Finding(BaseModel):
    id: str
    title: str
    severity: Severity
    resource: str
    source: str            # Boto3 | Wazuh | Trivy
    cis_reference: str = ""
    evidence: str = ""
    remediation: str = ""
    status: str = "open"   # open | in_progress | resolved | accepted_risk
