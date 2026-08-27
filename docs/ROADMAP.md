# Roadmap to 100%

## Phase 1 (done ~60%)
- [x] Governed semantic layer with 30+ metric definitions
- [x] Rule-based NL → metric resolver (demo without API key)
- [x] Guardrails: SQL validation, confidence scoring, RBAC stub
- [x] Streamlit UI for self-service queries
- [x] Audit trail logging

## Phase 2 (70-85%)
- [ ] Wire OpenAI / AWS Bedrock function calling
- [ ] Deploy semantic layer on Redshift with S3 staging
- [ ] User-group permission architecture (IAM-style policies)
- [ ] Source-of-truth query diff validation

## Phase 3 (85-100%)
- [ ] Feedback loop: flag low-confidence answers for analyst review
- [ ] CI/CD with GitHub Actions + dbt tests on semantic layer
- [ ] CloudWatch / structured logging for production observability
- [ ] Load testing and latency SLAs for concurrent business users
