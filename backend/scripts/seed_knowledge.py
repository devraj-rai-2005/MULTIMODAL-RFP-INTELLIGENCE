import asyncio
import os
from app.db.session import AsyncSessionLocal, engine
from app.services.knowledge_service import knowledge_service

SAMPLE_DOCUMENTS = [
    {
        "title": "Enterprise Security & Compliance Whitepaper",
        "category": "SECURITY_COMPLIANCE",
        "sections": [
            {
                "title": "Data Encryption Standards",
                "page_number": 1,
                "content": (
                    "All customer data stored in the platform is encrypted at rest using AES-256 GCM "
                    "with FIPS 140-3 validated HSM keys rotated annually. Data in transit is enforced "
                    "with TLS 1.3 only, deprecating all legacy cipher suites. SOC 2 Type II, ISO 27001, "
                    "and FedRAMP Moderate boundary isolation are strictly maintained across all environments."
                ),
            },
            {
                "title": "Access Control and Identity",
                "page_number": 2,
                "content": (
                    "Enterprise authentication is strictly managed via SAML 2.0 and OIDC identity providers "
                    "(Okta, Azure AD, Ping). Multi-Factor Authentication (MFA) via FIDO2 WebAuthn is mandatory. "
                    "Role-Based Access Control (RBAC) and Just-In-Time (JIT) access policies govern all administrative "
                    "operations with continuous audit trails logged to immutable write-once storage."
                ),
            },
        ],
    },
    {
        "title": "Cloud Infrastructure & High Availability Architecture",
        "category": "CLOUD_ARCHITECTURE",
        "sections": [
            {
                "title": "Multi-Region Topology",
                "page_number": 1,
                "content": (
                    "The production architecture is deployed in an active-active multi-region setup across Google Cloud "
                    "Platform (us-central1, us-east4) with Cloud Spanner providing globally synchronized zero-data-loss storage. "
                    "Compute workloads run on Google Kubernetes Engine (GKE) Autopilot clusters with automatic horizontal pod "
                    "autoscaling (HPA) capable of handling 50,000 requests per second with sub-50ms p99 latency."
                ),
            },
            {
                "title": "Disaster Recovery & Business Continuity",
                "page_number": 2,
                "content": (
                    "Our architecture guarantees a Recovery Point Objective (RPO) of < 1 minute and a Recovery Time Objective "
                    "(RTO) of < 15 minutes. Cross-region asynchronous replication occurs continuously. Disaster recovery "
                    "failover drills are executed and audited semi-annually."
                ),
            },
        ],
    },
    {
        "title": "Master Services Agreement & SLA Pricing Matrix",
        "category": "PRICING_SLA",
        "sections": [
            {
                "title": "Service Level Agreement (SLA) Commitments",
                "page_number": 1,
                "content": (
                    "We commit to a 99.99% monthly service uptime SLA. If monthly uptime drops below 99.99%, service credits "
                    "are applied: 10% credit for uptime between 99.0% and 99.99%; 25% credit for uptime below 99.0%. "
                    "Severity 1 (Critical) incidents require acknowledgment within 15 minutes and continuous updates every 30 minutes."
                ),
            },
            {
                "title": "Tiered Enterprise Pricing Model",
                "page_number": 2,
                "content": (
                    "Enterprise Tier pricing starts at $85,000 annually, covering up to 500 active users, dedicated VPC peering, "
                    "24/7/365 Tier-3 technical engineering support, and an allocated Technical Account Manager (TAM). "
                    "Professional services and custom integration hours are billed at a blended rate of $220/hour."
                ),
            },
        ],
    },
]


async def seed():
    try:
        async with AsyncSessionLocal() as db:
            print("Seeding enterprise knowledge base documents and embeddings...")

            for sample in SAMPLE_DOCUMENTS:
                doc = await knowledge_service.ingest_knowledge_document(
                    db=db,
                    title=sample["title"],
                    category=sample["category"],
                    file_path=f"system://seed/{sample['category'].lower()}.pdf",
                    file_type="pdf",
                    sections_content=sample["sections"],
                )

                print(
                    f"Ingested: '{doc.title}' "
                    f"[ID: {doc.id}] "
                    f"with category {doc.category}"
                )

            print(
                "\nExecuting verification vector search "
                "for 'SOC 2 encryption and key management'..."
            )

            results = await knowledge_service.search_relevant_chunks(
                db=db,
                query="SOC 2 encryption and key management",
                top_k=2,
            )

            for r in results:
                print(
                    f" -> Found match: [{r['doc_title']}] "
                    f"(Score: {r['score']:.4f})"
                )
                print(f"    Excerpt: {r['content'][:110]}...")

    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(seed())