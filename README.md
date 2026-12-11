# Fraud Transaction Prioritisation Model – Problem Definition and Governance Proposal

## Executive Summary

This proposal outlines the business case, governance requirements, and proposed approach for developing a machine learning model to support fraud detection activities. The purpose of the model is to assist Fraud Analysts in prioritising potentially fraudulent transactions for investigation, enabling available resources to be focused on the highest-risk cases while maintaining appropriate human oversight and regulatory compliance.

The proposed solution will not make final decisions regarding customers or transactions. Instead, it will provide risk-based recommendations to support the decision-making process of authorised Fraud Analysts.

---

## 1. Business Problem

The volume of transactions requiring review can exceed the operational capacity of Fraud Analysts, creating a risk that genuine fraud cases may not be identified and investigated in a timely manner.

The current process relies primarily on rule-based alerts, such as flagging transactions above a predefined monetary threshold. Whilst effective in some circumstances, this approach may generate a significant number of false positives and may fail to identify more sophisticated fraud patterns.

The proposed machine learning model seeks to improve the prioritisation of alerts by estimating the likelihood that a transaction is fraudulent and presenting this information to investigators in an explainable and transparent manner.

---

## 2. Project Objective

To develop and evaluate a fraud scoring model that assigns a risk score to each transaction at the point of submission, allowing Fraud Analysts to prioritise investigations based on risk.

The model's purpose is to:

- Support fraud detection and prevention activities.
- Improve allocation of analyst resources.
- Increase the value of fraud identified per investigation.
- Reduce investigation turnaround times.
- Enhance consistency in transaction prioritisation decisions.

---

## 3. Scope of the Proposed Solution

### Users

The intended users of the model are:

- Fraud Analysts
- Fraud Team Leaders
- Fraud Operations Managers

### Unit of Prediction

The model will assess individual transactions.

### Prediction Timing

Scores will be generated when a transaction is submitted and before funds have been fully settled.

### Model Outputs

For each transaction, the system will provide:

- A fraud probability score.
- A risk classification (e.g. Low, Medium, High).
- The top contributing factors influencing the score.

### Human Oversight

The model will function as a decision-support tool only.

Final investigation decisions, account actions, and customer outcomes will remain the responsibility of authorised Fraud Analysts.

---

## 4. Success Criteria

### Operational Success Measures

The model will be considered successful if it demonstrates:

- Improved identification of fraudulent transactions within existing analyst capacity.
- Reduced investigation time per case.
- Improved prioritisation of high-risk transactions.
- Reduced volume of low-value alerts requiring review.

### Technical Success Measures

Performance will be evaluated using:

- Recall of known fraud cases within daily review capacity.
- Precision-Recall Area Under Curve (PR-AUC).
- False Positive Rate.
- Model response time.

### Business Success Measures

Key business outcomes include:

- Increased value of fraud losses prevented.
- Improved analyst productivity.
- Reduction in fraud losses.
- More effective utilisation of investigation resources.

### Baseline Comparison

Model performance will be benchmarked against the existing rule-based process currently used to identify potentially fraudulent transactions.

---

## 5. Data Protection and Governance Considerations

### Data Protection Impact Assessment (DPIA)

Although development and testing may utilise synthetic or anonymised datasets, the intended production use of the solution will involve personal and transactional data.

A formal Data Protection Impact Assessment (DPIA) should therefore be completed before implementation to ensure compliance with UK GDPR and Data Protection Act 2018 requirements.

### Lawful Basis

Potential lawful bases for processing include:

- Legitimate Interests (fraud prevention and detection).
- Legal Obligation (Anti-Money Laundering and financial crime compliance requirements).

Confirmation should be obtained from the organisation's Information Governance and Compliance teams.

### Data Minimisation

Only information necessary for fraud detection should be processed.

Where appropriate:

- Account identifiers should be pseudonymised.
- Unnecessary personal information should be excluded.
- Access to data should be restricted to authorised personnel.

### Fairness and Bias

The development approach will include consideration of fairness, transparency, and explainability.

Any limitations arising from the available data should be documented and reviewed during model validation.

### Security and Access Controls

The following controls are recommended:

- Role-based access management.
- Encryption at rest and in transit.
- Audit logging and monitoring.
- Defined data retention and disposal schedules.

---

## 6. Risks and Mitigations

| Risk | Mitigation |
|--------|----------|
| High false positive rates increase analyst workload | Continuous monitoring and threshold optimisation |
| Model recommendations misunderstood as automated decisions | Clear governance and user guidance |
| Data privacy concerns | DPIA completion and data minimisation controls |
| Model performance deteriorates over time | Regular performance monitoring and retraining strategy |
| Regulatory compliance risks | Early engagement with Compliance, Information Governance, and Risk teams |

---

## 7. Governance and Approval Requirements

Prior to development and implementation, approval should be obtained from the following stakeholders:

- Business Sponsor
- Fraud Operations Lead
- Information Governance/Data Protection Lead
- Information Security Representative
- Compliance and Regulatory Team
- Model Risk or Assurance Function (where applicable)

All approvals and governance decisions should be documented and retained as part of the project record.

---

## 8. Recommendation
It is recommended that the project proceeds to the discovery and development phase subject to completion of the required governance reviews and stakeholder approvals.

The proposed approach aligns with the organisation's objectives of strengthening fraud prevention capabilities whilst maintaining appropriate human oversight, regulatory compliance, transparency, and accountability.

Approval of this proposal will allow the project team to proceed with detailed data assessment, model development, and validation activities.