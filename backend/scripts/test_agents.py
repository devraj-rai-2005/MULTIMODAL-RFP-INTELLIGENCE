import sys
if sys.platform == "win32":
    import asyncio
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


import asyncio
from app.db.session import AsyncSessionLocal
from app.agents.orchestrator import orchestrator

MOCK_RFP_TEXT = """
SECTION 3: MANDATORY TECHNICAL AND COMPLIANCE REQUIREMENTS
Client: Global FinTech Corp

3.1 Security & Data Privacy
The vendor must enforce AES-256 GCM encryption at rest with annual key rotation, provide SOC 2 Type II

certification, and support SAML 2.0 / Okta Single Sign-On with mandatory MFA.

3.2 Disaster Recovery and High Availability
The solution must operate in an active-active multi-region cloud setup with a guaranteed RPO < 1 minute
and RTO < 15 minutes. Must withstand complete zonal and regional data center outages.

3.3 Service Level Agreements
The vendor must guarantee a 99.99% monthly availability SLA with standard financial penalties/credits
for any downtime. Critical Sev-1 incidents must receive initial engineer triage in under 15 minutes.
"""


async def main():
    print("Executing SequentialAgent: Requirement Extraction & Domain Routing...")
    extraction_output = await orchestrator.run_extraction_pipeline(MOCK_RFP_TEXT)

    print(f"\nExtracted Client: {extraction_output.client_name}")
    print(f"Extracted RFP Title: {extraction_output.rfp_title}")
    print(f"Total Requirements Extracted: {len(extraction_output.requirements)}\n")

    for req in extraction_output.requirements:
        print(f"[{req.req_code}] Domain: {req.domain.value} | {req.description[:70]}...")

    print("\nExecuting ParallelAgent: Concurrent Specialist Inquiries with Vector RAG...")
    async with AsyncSessionLocal() as db:
        analysis_results = await orchestrator.run_parallel_analysis(
            db=db,
            requirements=extraction_output.requirements,
        )

    print("\n--- COMPLETED PARALLEL AGENT EXECUTION ---")
    for res in analysis_results:
        print(f"\nRequirement [{res.req_code}]:")
        print(f" - Compliance: {res.compliance_status.value}")
        print(f" - Risk Level: {res.risk_level.value}")
        print(f" - Citations Found: {len(res.citations)}")
        for c in res.citations:
            print(f"    * Source: '{c.doc_title}' (Score: {c.similarity_score:.4f})")
        print(f" - Solution Summary: {res.solution_narrative[:160]}...")


if __name__ == "__main__":
    asyncio.run(main())