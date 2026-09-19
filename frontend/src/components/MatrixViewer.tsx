"use client";

import React, { useState } from "react";
import { ComplianceMatrixItem, RiskMatrixItem } from "@/types";
import { ShieldCheck, AlertTriangle, CheckCircle, XCircle, AlertCircle } from "lucide-react";

interface MatrixViewerProps {
  complianceMatrix: ComplianceMatrixItem[];
  riskMatrix: RiskMatrixItem[];
}

export const MatrixViewer: React.FC<MatrixViewerProps> = ({
  complianceMatrix,
  riskMatrix,
}) => {
  const [activeTab, setActiveTab] = useState<"compliance" | "risk">("compliance");

  const getRiskBadge = (level: string) => {
    switch (level) {
      case "CRITICAL":
        return "bg-rose-950 text-rose-400 border-rose-800";
      case "HIGH":
        return "bg-amber-950 text-amber-400 border-amber-800";
      case "MEDIUM":
        return "bg-yellow-950 text-yellow-400 border-yellow-800";
      default:
        return "bg-emerald-950 text-emerald-400 border-emerald-800";
    }
  };

  const getComplianceBadge = (status: string) => {
    switch (status) {
      case "COMPLIANT":
        return "bg-emerald-950/60 text-emerald-400 border-emerald-800/80";
      case "PARTIALLY_COMPLIANT":
        return "bg-amber-950/60 text-amber-400 border-amber-800/80";
      default:
        return "bg-rose-950/60 text-rose-400 border-rose-800/80";
    }
  };

  return (
    <div className="w-full bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-xl mt-6">
      <div className="flex border-b border-slate-800 bg-slate-950/50">
        <button
          onClick={() => setActiveTab("compliance")}
          className={`flex items-center gap-2 px-6 py-3.5 text-sm font-medium border-b-2 transition-all ${
            activeTab === "compliance"
              ? "border-blue-500 text-blue-400 bg-slate-900"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <ShieldCheck className="w-4 h-4" />
          Compliance Matrix ({complianceMatrix.length})
        </button>
        <button
          onClick={() => setActiveTab("risk")}
          className={`flex items-center gap-2 px-6 py-3.5 text-sm font-medium border-b-2 transition-all ${
            activeTab === "risk"
              ? "border-amber-500 text-amber-400 bg-slate-900"
              : "border-transparent text-slate-400 hover:text-slate-200"
          }`}
        >
          <AlertTriangle className="w-4 h-4" />
          Risk Assessment Matrix ({riskMatrix.length})
        </button>
      </div>

      <div className="p-6 overflow-x-auto">
        {activeTab === "compliance" ? (
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="border-b border-slate-800 text-xs font-semibold text-slate-400 uppercase tracking-wider">
                <th className="pb-3 px-4">Code</th>
                <th className="pb-3 px-4">Domain</th>
                <th className="pb-3 px-4">Requirement Statement</th>
                <th className="pb-3 px-4">Compliance Status</th>
                <th className="pb-3 px-4 text-center">Citation Verified</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800 text-xs">
              {complianceMatrix.map((item) => (
                <tr key={item.req_code} className="hover:bg-slate-800/30 transition">
                  <td className="py-3.5 px-4 font-mono font-semibold text-blue-400">
                    {item.req_code}
                  </td>
                  <td className="py-3.5 px-4 font-medium text-slate-300">
                    {item.domain}
                  </td>
                  <td className="py-3.5 px-4 text-slate-300 max-w-md leading-relaxed">
                    {item.description}
                  </td>
                  <td className="py-3.5 px-4">
                    <span
                      className={`px-2.5 py-1 rounded-full border text-[11px] font-semibold ${getComplianceBadge(
                        item.compliance_status
                      )}`}
                    >
                      {item.compliance_status}
                    </span>
                  </td>
                  <td className="py-3.5 px-4 text-center">
                    {item.is_verified ? (
                      <span className="inline-flex items-center gap-1 text-emerald-400 font-medium">
                        <CheckCircle className="w-4 h-4" /> Grounded
                      </span>
                    ) : (
                      <span className="inline-flex items-center gap-1 text-slate-500">
                        <AlertCircle className="w-4 h-4" /> Unverified
                      </span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : (
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="border-b border-slate-800 text-xs font-semibold text-slate-400 uppercase tracking-wider">
                <th className="pb-3 px-4">Code</th>
                <th className="pb-3 px-4">Domain</th>
                <th className="pb-3 px-4">Severity Level</th>
                <th className="pb-3 px-4">Operational Notes</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800 text-xs">
              {riskMatrix.map((item) => (
                <tr key={item.req_code} className="hover:bg-slate-800/30 transition">
                  <td className="py-3.5 px-4 font-mono font-semibold text-amber-400">
                    {item.req_code}
                  </td>
                  <td className="py-3.5 px-4 font-medium text-slate-300">
                    {item.domain}
                  </td>
                  <td className="py-3.5 px-4">
                    <span
                      className={`px-2.5 py-1 rounded-full border text-[11px] font-semibold ${getRiskBadge(
                        item.risk_level
                      )}`}
                    >
                      {item.risk_level}
                    </span>
                  </td>
                  <td className="py-3.5 px-4 text-slate-300 leading-relaxed">
                    {item.notes}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
};