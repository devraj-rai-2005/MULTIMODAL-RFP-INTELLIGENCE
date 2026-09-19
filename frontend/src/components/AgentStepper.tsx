"use client";

import React from "react";
import { RFPStatus } from "@/types";
import { CheckCircle2, Clock, Loader2, ShieldCheck, Cloud, DollarSign, BrainCircuit } from "lucide-react";

interface AgentStepperProps {
  status: RFPStatus;
}

interface StepItem {
  id: string;
  name: string;
  description: string;
  icon: React.ElementType;
  activeStatuses: RFPStatus[];
  completedStatuses: RFPStatus[];
}

export const AgentStepper: React.FC<AgentStepperProps> = ({ status }) => {
  const steps: StepItem[] = [
    {
      id: "ingestion",
      name: "Document Ingestion & Parsing",
      description: "Extracting sections, tables, and page metadata",
      icon: Clock,
      activeStatuses: ["UPLOADED", "PARSING"],
      completedStatuses: [
        "REQUIREMENTS_EXTRACTED",
        "AGENT_ANALYSIS_IN_PROGRESS",
        "AGENT_ANALYSIS_COMPLETED",
        "PENDING_HUMAN_APPROVAL",
        "APPROVED",
      ],
    },
    {
      id: "extraction",
      name: "Sequential Requirements Extractor",
      description: "Classifying items into security, architecture, and SLA domains",
      icon: BrainCircuit,
      activeStatuses: ["REQUIREMENTS_EXTRACTED"],
      completedStatuses: [
        "AGENT_ANALYSIS_IN_PROGRESS",
        "AGENT_ANALYSIS_COMPLETED",
        "PENDING_HUMAN_APPROVAL",
        "APPROVED",
      ],
    },
    {
      id: "parallel_specialists",
      name: "Parallel Domain Specialists & RAG",
      description: "Security, Cloud Architecture, and Pricing SLA vector citation audit",
      icon: ShieldCheck,
      activeStatuses: ["AGENT_ANALYSIS_IN_PROGRESS"],
      completedStatuses: [
        "AGENT_ANALYSIS_COMPLETED",
        "PENDING_HUMAN_APPROVAL",
        "APPROVED",
      ],
    },
    {
      id: "synthesis",
      name: "Proposal Synthesis & Verification",
      description: "Citation grounding verification and artifact rendering",
      icon: CheckCircle2,
      activeStatuses: ["AGENT_ANALYSIS_COMPLETED"],
      completedStatuses: ["PENDING_HUMAN_APPROVAL", "APPROVED"],
    },
  ];

  return (
    <div className="w-full bg-slate-900 border border-slate-800 rounded-xl p-6 shadow-xl">
      <div className="flex items-center justify-between mb-6 pb-4 border-b border-slate-800">
        <div>
          <h2 className="text-lg font-semibold text-slate-100 flex items-center gap-2">
            <BrainCircuit className="w-5 h-5 text-blue-500" />
            Autonomous Agent Orchestration Pipeline
          </h2>
          <p className="text-xs text-slate-400 mt-1">
            Deterministic state tracker driven by Google ADK engine
          </p>
        </div>
        <div className="px-3 py-1 bg-slate-800 border border-slate-700 rounded-full text-xs font-mono text-blue-400">
          Status: {status}
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        {steps.map((step, idx) => {
          const isCompleted = step.completedStatuses.includes(status);
          const isActive = step.activeStatuses.includes(status);
          const IconComponent = step.icon;

          return (
            <div
              key={step.id}
              className={`relative flex flex-col p-4 rounded-lg border transition-all duration-300 ${
                isActive
                  ? "border-blue-500 bg-blue-950/20 shadow-lg shadow-blue-500/10"
                  : isCompleted
                  ? "border-emerald-500/50 bg-emerald-950/10"
                  : "border-slate-800 bg-slate-950/40 opacity-60"
              }`}
            >
              <div className="flex items-center justify-between mb-3">
                <div
                  className={`w-8 h-8 rounded-lg flex items-center justify-center ${
                    isActive
                      ? "bg-blue-600 text-white"
                      : isCompleted
                      ? "bg-emerald-600 text-white"
                      : "bg-slate-800 text-slate-400"
                  }`}
                >
                  {isActive ? (
                    <Loader2 className="w-4 h-4 animate-spin" />
                  ) : isCompleted ? (
                    <CheckCircle2 className="w-4 h-4" />
                  ) : (
                    <IconComponent className="w-4 h-4" />
                  )}
                </div>
                <span className="text-xs font-mono text-slate-500">
                  0{idx + 1}
                </span>
              </div>

              <h3 className="text-sm font-medium text-slate-200 line-clamp-1">
                {step.name}
              </h3>
              <p className="text-xs text-slate-400 mt-1 line-clamp-2 leading-relaxed">
                {step.description}
              </p>

              {isActive && (
                <div className="mt-3 flex items-center gap-1.5 text-[11px] font-medium text-blue-400">
                  <span className="relative flex h-2 w-2">
                    <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-blue-400 opacity-75"></span>
                    <span className="relative inline-flex rounded-full h-2 w-2 bg-blue-500"></span>
                  </span>
                  Processing actively...
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};