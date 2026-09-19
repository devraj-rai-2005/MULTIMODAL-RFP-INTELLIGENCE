"use client";

import React, { useState, useEffect } from "react";
import { uploadRfp, fetchProposal, subscribeRfpStream } from "@/lib/api";
import { RFPStatus, ProposalResponse } from "@/types";
import { AgentStepper } from "@/components/AgentStepper";
import { MatrixViewer } from "@/components/MatrixViewer";
import { HitlApprovalDrawer } from "@/components/HitlApprovalDrawer";
import { UploadCloud, FileCheck, Layers, Sparkles, Building2, AlertCircle } from "lucide-react";

export default function DashboardPage() {
  const [file, setFile] = useState<File | null>(null);
  const [clientName, setClientName] = useState("");
  const [uploading, setUploading] = useState(false);
  const [rfpId, setRfpId] = useState<number | null>(null);
  const [status, setStatus] = useState<RFPStatus | null>(null);
  const [proposal, setProposal] = useState<ProposalResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  // File selection
  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };

  // Upload trigger
  const handleUpload = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file || !clientName.trim()) {
      setError("Please specify client name and choose a valid PDF/DOCX file.");
      return;
    }

    try {
      setError(null);
      setUploading(true);
      const res = await uploadRfp(file, clientName);
      setRfpId(res.id);
      setStatus("UPLOADED");
    } catch (err: any) {
      setError(err.message || "Failed to upload document");
    } finally {
      setUploading(false);
    }
  };

  // SSE Stream Listener
  useEffect(() => {
    if (!rfpId) return;

    const unsubscribe = subscribeRfpStream(
      rfpId,
      (newStatus) => {
        setStatus(newStatus);
        if (newStatus === "PENDING_HUMAN_APPROVAL" || newStatus === "APPROVED") {
          fetchProposal(rfpId)
            .then(setProposal)
            .catch(console.error);
        }
      },
      () => {
        console.warn("SSE Connection terminated.");
      }
    );

    return () => unsubscribe();
  }, [rfpId]);

  return (
    <main className="min-h-screen p-8 max-w-7xl mx-auto space-y-8">
      {/* Header */}
      <header className="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-6 border-b border-slate-800">
        <div>
          <div className="flex items-center gap-2 text-blue-500 text-xs font-bold tracking-wider uppercase mb-1">
            <Sparkles className="w-4 h-4" /> Multi-Modal Intelligence Engine
          </div>
          <h1 className="text-2xl font-bold text-slate-100 tracking-tight">
            Enterprise RFP & Proposal Workspace
          </h1>
          <p className="text-xs text-slate-400 mt-1">
            Grounded RAG synthesis with Google ADK, pgvector, and automated citation audit
          </p>
        </div>
        <div className="flex items-center gap-3">
          <div className="px-3 py-1.5 rounded-lg bg-slate-900 border border-slate-800 text-xs text-slate-300 font-mono">
            Environment: Production-Grade
          </div>
        </div>
      </header>

      {/* Upload Zone */}
      {!rfpId && (
        <section className="bg-slate-900 border border-slate-800 rounded-xl p-8 shadow-xl max-w-2xl mx-auto">
          <form onSubmit={handleUpload} className="space-y-6">
            <div>
              <label className="block text-xs font-semibold text-slate-300 uppercase tracking-wider mb-2">
                Client / Issuer Name
              </label>
              <div className="relative">
                <Building2 className="w-4 h-4 absolute left-3 top-3 text-slate-500" />
                <input
                  type="text"
                  required
                  placeholder="e.g. Vanguard Financial Corp"
                  value={clientName}
                  onChange={(e) => setClientName(e.target.value)}
                  className="w-full pl-10 pr-4 py-2.5 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-100 focus:outline-none focus:border-blue-500 transition"
                />
              </div>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-300 uppercase tracking-wider mb-2">
                RFP Document (PDF or DOCX)
              </label>
              <div className="border-2 border-dashed border-slate-800 hover:border-slate-700 bg-slate-950/50 rounded-xl p-8 text-center cursor-pointer transition relative">
                <input
                  type="file"
                  required
                  accept=".pdf,.docx"
                  onChange={handleFileChange}
                  className="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
                />
                <div className="flex flex-col items-center justify-center pointer-events-none">
                  <UploadCloud className="w-10 h-10 text-slate-500 mb-3" />
                  <p className="text-sm font-medium text-slate-200">
                    {file ? file.name : "Drop RFP file here or click to browse"}
                  </p>
                  <p className="text-xs text-slate-500 mt-1">
                    Supports high-complexity PDFs and Word documents
                  </p>
                </div>
              </div>
            </div>

            {error && (
              <div className="p-3 bg-rose-950/40 border border-rose-800 rounded-lg flex items-center gap-2 text-xs text-rose-400">
                <AlertCircle className="w-4 h-4 flex-shrink-0" />
                {error}
              </div>
            )}

            <button
              type="submit"
              disabled={uploading}
              className="w-full py-3 bg-blue-600 hover:bg-blue-500 text-white rounded-lg text-sm font-semibold shadow-lg shadow-blue-600/20 transition flex items-center justify-center gap-2 disabled:opacity-50"
            >
              {uploading ? (
                <>Processing File Ingestion...</>
              ) : (
                <>
                  <FileCheck className="w-4 h-4" /> Start Autonomous Pipeline
                </>
              )}
            </button>
          </form>
        </section>
      )}

      {/* Active Pipeline Dashboard */}
      {status && (
        <div className="space-y-6">
          <AgentStepper status={status} />

          {proposal && (
            <>
              {/* Executive Summary Card */}
              <div className="bg-slate-900 border border-slate-800 rounded-xl p-6 shadow-xl">
                <h3 className="text-sm font-semibold uppercase tracking-wider text-slate-400 mb-3 flex items-center gap-2">
                  <Layers className="w-4 h-4 text-blue-400" />
                  Synthesized Executive Summary
                </h3>
                <p className="text-sm text-slate-200 leading-relaxed whitespace-pre-line">
                  {proposal.executive_summary}
                </p>
              </div>

              {/* Compliance & Risk Matrices */}
              <MatrixViewer
                complianceMatrix={proposal.compliance_matrix}
                riskMatrix={proposal.risk_matrix}
              />

              {/* Human-in-the-loop Approval & Download Drawer */}
              <HitlApprovalDrawer
                proposalId={proposal.id}
                currentStatus={status}
                onApproved={() => setStatus("APPROVED")}
              />
            </>
          )}
        </div>
      )}
    </main>
  );
}