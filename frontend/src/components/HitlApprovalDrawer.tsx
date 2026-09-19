"use client";

import React, { useState } from "react";
import { approveProposal, getArtifactDownloadUrl } from "@/lib/api";
import { CheckCheck, Download, FileText, Loader2 } from "lucide-react";

interface HitlApprovalDrawerProps {
  proposalId: number;
  currentStatus: string;
  onApproved: () => void;
}

export const HitlApprovalDrawer: React.FC<HitlApprovalDrawerProps> = ({
  proposalId,
  currentStatus,
  onApproved,
}) => {
  const [notes, setNotes] = useState("");
  const [loading, setLoading] = useState(false);
  const [isApproved, setIsApproved] = useState(currentStatus === "APPROVED");

  const handleApprove = async () => {
    try {
      setLoading(true);
      await approveProposal(proposalId, notes);
      setIsApproved(true);
      onApproved();
    } catch (err) {
      alert("Failed to submit approval: " + String(err));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="w-full bg-slate-900 border border-slate-800 rounded-xl p-6 shadow-xl mt-6">
      <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
        <div className="flex-1">
          <div className="flex items-center gap-2">
            <span className="w-2.5 h-2.5 rounded-full bg-emerald-500 animate-pulse" />
            <h3 className="text-base font-semibold text-slate-100">
              Human-in-the-Loop Verification Sign-off
            </h3>
          </div>
          <p className="text-xs text-slate-400 mt-1 leading-relaxed">
            Audit the citation-backed matrices before formal authorization and export generation.
          </p>

          <div className="mt-4">
            <input
              type="text"
              value={notes}
              disabled={isApproved}
              onChange={(e) => setNotes(e.target.value)}
              placeholder="Add audit sign-off comments or compliance authorization notes..."
              className="w-full max-w-xl px-3.5 py-2 text-xs bg-slate-950 border border-slate-800 rounded-lg text-slate-200 focus:outline-none focus:border-blue-500 disabled:opacity-50"
            />
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-3">
          {!isApproved ? (
            <button
              onClick={handleApprove}
              disabled={loading}
              className="flex items-center gap-2 px-5 py-2.5 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg text-xs font-semibold shadow-lg shadow-emerald-600/20 transition disabled:opacity-50"
            >
              {loading ? (
                <Loader2 className="w-4 h-4 animate-spin" />
              ) : (
                <CheckCheck className="w-4 h-4" />
              )}
              Authorize Proposal
            </button>
          ) : (
            <div className="flex items-center gap-2 px-4 py-2 bg-emerald-950 border border-emerald-800 rounded-lg text-xs font-semibold text-emerald-400">
              <CheckCheck className="w-4 h-4" /> Authorized by Reviewer
            </div>
          )}

          <a
            href={getArtifactDownloadUrl(proposalId, "pdf")}
            target="_blank"
            rel="noopener noreferrer"
            className="flex items-center gap-2 px-4 py-2.5 bg-slate-800 hover:bg-slate-700 text-slate-200 rounded-lg text-xs font-medium border border-slate-700 transition"
          >
            <Download className="w-3.5 h-3.5 text-rose-400" />
            Download PDF
          </a>

          <a
            href={getArtifactDownloadUrl(proposalId, "docx")}
            target="_blank"
            rel="noopener noreferrer"
            className="flex items-center gap-2 px-4 py-2.5 bg-slate-800 hover:bg-slate-700 text-slate-200 rounded-lg text-xs font-medium border border-slate-700 transition"
          >
            <FileText className="w-3.5 h-3.5 text-blue-400" />
            Download DOCX
          </a>
        </div>
      </div>
    </div>
  );
};