export type RFPStatus =
  | "UPLOADED"
  | "PARSING"
  | "REQUIREMENTS_EXTRACTED"
  | "AGENT_ANALYSIS_IN_PROGRESS"
  | "AGENT_ANALYSIS_COMPLETED"
  | "PENDING_HUMAN_APPROVAL"
  | "APPROVED"
  | "REJECTED"
  | "PROPOSAL_GENERATED"
  | "FAILED";

export interface ComplianceMatrixItem {
  req_code: string;
  domain: string;
  description: string;
  compliance_status: "COMPLIANT" | "PARTIALLY_COMPLIANT" | "NON_COMPLIANT" | "NOT_APPLICABLE";
  is_verified: boolean;
}

export interface RiskMatrixItem {
  req_code: string;
  risk_level: "LOW" | "MEDIUM" | "HIGH" | "CRITICAL";
  domain: string;
  notes: string;
}

export interface ProposalResponse {
  id: number;
  executive_summary: string;
  risk_matrix: RiskMatrixItem[];
  compliance_matrix: ComplianceMatrixItem[];
  status: RFPStatus;
}