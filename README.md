## 📦 Okta: API-Driven SSO/MFA Automation    
[![Okta](https://img.shields.io/badge/Okta-Workforce-00297A?style=flat-square)](https://github.com/sanjeev0276)
[![SSO](https://img.shields.io/badge/SSO-SAML_OIDC-007DC1?style=flat-square)](https://github.com/sanjeev0276)
[![MFA](https://img.shields.io/badge/MFA-Policies-1A5D1A?style=flat-square)](https://github.com/sanjeev0276)
[![API](https://img.shields.io/badge/API--Driven-REST-6C3483?style=flat-square)](https://github.com/sanjeev0276)
[![Terraform](https://img.shields.io/badge/Terraform-SOC_2-844FBA?style=flat-square)](https://github.com/sanjeev0276)

**• Author:** Sanjeev Shrestha | DFW, TX  
**• Target Roles:** IAM/IGA Engineer | Entra ID | Okta | SailPoint | Active Directory | Engineer <br>
**• Environment:** Okta Workforce, REST API, Terraform, GitHub | <small><i>Original project. Fictional data. No affiliation.</i></small> <br>
**• LinkedIn**: www.linkedin.com/in/sanjeev-shrestha-iam
### 🗺️ Overall Architecture Overview 
 ![Architecture_Overview](Overall-Architecture-Diagram-V2.png)
 
--- 
### 🧭 Quick Navigation and Status
<a id="lab-execution-status"></a>
|Lab|Key Area|Done|
|-|-|-|
|[**Go to Lab01  ➡️**](#lab-1-RBAC-Model)|AD-Okta Sync API Automation|✅|
|[**Go to Lab02  ➡️**](#lab-2-SAML-SSO-Integration)|OIDC-SSO App Integration|✅|
|[**Go to Lab03  ➡️**](#lab-3-MFA-Policy)|MFA Authentication Policy Automation|✅|
|[**Go to Lab04  ➡️**](#lab-4-JML-Lifecycle)|Leaver Audit Logging Automation|✅|

---
### 📈 Summary and Business Impact
* **One trusted source for every identity (Lab 1):** HR feed becomes the single truth. No manual accounts, no duplicate identities.
* **Movers get the right access automatically (Lab 1 and Lab 2):** When Ravi moved Finance → IT, he lost Finance access and gained IT access. No leftover access.
* **Leavers lose access fast (Lab 1 and Lab 4):** Contractor was marked Terminated, then all remaining access was revoked and verified gone. No orphan accounts.
* **Fraud risk is caught and fixed (Lab 3):** No one can both create and approve a payment. The violation was found (1), fixed, and re-checked (0).
* **Every recorded access decision is traceable (Lab 4):** Managers reviewed access, approved or revoked it. Full history saved — who, what, when. 
---
### 🛠️ Key Skills Demonstrated
* Identity Foundation , SailPoint IIQ , Identity Cube , Aggregation & Correlation
* RBAC , Entitlements , HR Source , File Connector , Roles
* SoD , Policy Violations , Remediation
* Access Certification , Requests , JML Lifecycle
  
### 🧰 Technologies Used
| Category | Technologies |
|-----------|-------------|
| IGA Platform | SailPoint IdentityIQ (IIQ) |
| Identity Source | HR system via Delimited File Connector (HR_Feed.csv) |
| Access Model | RBAC, Roles, Entitlements |
| Governance | SoD Policy, Access Certification |
| AI-Assisted Engineering | Claude, ChatGPT, Copilot, Grok, Gemini |

<a id="lab-1-RBAC-Model"></a>
### 🔍 Lab 1: AD-Okta Sync API Automation
**🔑 Key Learnings and Takeaways:**
* OAuth > SSWS: Private Key JWT gets Bearer token. No shared secret.
* Group = Access: Asha in SSO group. Ravi in MFA group.
* API proves it: GET group + members = 200 Success.
* 💡 **Python-Scripts-Used-In-Lab01:**
    - ► `generate_key.py`
    - ► `get_okta_token.py`
    - ► `verify_user_group.py`
    - ► `verify_mover.py`
      
<details>
<summary>🖼️ <strong>CLICK HERE To View LAB 1 Diagrams And Screenshots ➡️</strong></summary>
 
 #### Architecture Diagram
![Architecture-Diagram](Lab01-AD-Okta-Sync-API-Automation/Screenshots/Architecture-Diagram.png)
* **Okta-APIs-Used-In-Lab01:**  
  ![Okta-APIs-Used-In-Lab01](Lab01-AD-Okta-Sync-API-Automation/Screenshots/Okta-APIs-Used-In-Lab01.png)  
* **SSWS-First-API-Success: PostMan**   
  ![SSWS-First-API-Success](Lab01-AD-Okta-Sync-API-Automation/Screenshots/SSWS-First-API-Success.png)
* **OAuth-Service-App-Scopes:**  
  ![OAuth-Service-App-Scopes](Lab01-AD-Okta-Sync-API-Automation/Screenshots/OAuth-Service-App-Scopes.png)
* **Okta-Api-Automation:**  
  ![okta-api-automation](Lab01-AD-Okta-Sync-API-Automation/Screenshots/okta-api-automation.png)
* **Okta-Joiner-Active-Profile:**  
  ![Okta-Joiner-Active-Profile](Lab01-AD-Okta-Sync-API-Automation/Screenshots/Okta-Joiner-Active-Profile.png)
* **API-Verify-User-Group:**  
  ![API-Verify-User-Group](Lab01-AD-Okta-Sync-API-Automation/Screenshots/API-Verify-User-Group.png)
* **Okta-Mover-API-Verified:**  
  ![Okta-Mover-API-Verified](Lab01-AD-Okta-Sync-API-Automation/Screenshots/Okta-Mover-API-Verified.png)

      
</details>

---
### [↑ Back to Lab Execution Status](#lab-execution-status)

<a id="lab-2-SAML-SSO-Integration"></a>
### 🔍 Lab 2: OIDC-SSO App Integration
**🔑 Key Learnings and Takeaways:**
* OIDC + PKCE: Auth Code flow. Secure SSO login.
* Group = App Access: AD SSO group assigned to app. 
* Token proves it: ID token shows iss, aud, exp, sub, groups.
* **💡 Python-Scripts-Used-In-Lab02:**
  1) get_okta_token.py 2) verify_oidc_app.py 3) get_system_logs.py
     
<details>
<summary>🖼️ <strong>CLICK HERE To View LAB 2 Diagrams And Screenshots ➡️</strong></summary>
<br>
 
#### Architecture Diagram
![Architecture-Diagram](Lab02-OIDC-SSO-App-Integration/Screenshots/Architecture-Diagram.png)
* **Okta-APIs-Used-In-Lab02:**  
  ![Okta-APIs-Used-In-Lab02](Lab02-OIDC-SSO-App-Integration/Screenshots/Okta-APIs-Used-In-Lab02.png)     
* **OIDC-App-PKCE:**  
  ![OIDC-App-PKCE](Lab02-OIDC-SSO-App-Integration/Screenshots/OIDC-App-PKCE.png)
* **OIDC-App-Group-Assignment:**  
  ![OIDC-App-Group-Assignment](Lab02-OIDC-SSO-App-Integration/Screenshots/OIDC-App-Group-Assignment.png)
* **OIDC-SSO-Login-Success:**  
  ![OIDC-SSO-Login-Success](Lab02-OIDC-SSO-App-Integration/Screenshots/OIDC-SSO-Login-Success.png)
* **OIDC-ID-Token-Claims:**  
  ![OIDC-ID-Token-Claims](Lab02-OIDC-SSO-App-Integration/Screenshots/OIDC-ID-Token-Claims.png)
* **OIDC-Wrong-Redirect-Blocked:**  
  ![OIDC-Wrong-Redirect-Blocked](Lab02-OIDC-SSO-App-Integration/Screenshots/OIDC-Wrong-Redirect-Blocked.png)

</details>

---
### [↑ Back to Lab Execution Status](#lab-execution-status)
<a id="lab-3-MFA-Policy"></a>
### 🔍 Lab 3: SoD and Policy Violations
**🔑 Key Learnings and Takeaways:**
* Don't let one person do both jobs. Asha could make a payment and approve it herself. That's fraud. SoD says no
* A violation is a warning, not an error. It flagged Asha's risky setup before it became real fraud. It shows where to look.
* Find it, fix it, prove it. SoD sets the rule. Violation proves it works. Remove the extra access, re-check clean, loop closed.
<details>
<summary>🖼️ <strong>CLICK HERE To View LAB 3 Diagrams And Screenshots ➡️</strong></summary>

<br>

#### Architecture Diagram
![Architecture Diagram](Lab03-SoD-Policy-Violations/Screenshots/Architecture-Diagram.png)

* **Entitlements-Created:**  
  ![Entitlements-Created](Lab03-SoD-Policy-Violations/Screenshots/Entitlements-Created.png)
* **SoD-Policy-List:**  
  ![SoD-Policy-List](Lab03-SoD-Policy-Violations/Screenshots/SoD-Policy-List.png)
* **SoD-Policy:**  
  ![SoD-Policy](Lab03-SoD-Policy-Violations/Screenshots/SoD-Policy.png)
* **Asha-Violation-Found:**  
  ![Asha-Violation-Found](Lab03-SoD-Policy-Violations/Screenshots/Asha-Violation-Found.png)
* **Asha-Violation-Fixed:**  
  ![Asha-Violation-Fixed](Lab03-SoD-Policy-Violations/Screenshots/Asha-Violation-Fixed.png)

</details>

---
### [↑ Back to Lab Execution Status](#lab-execution-status)

<a id="lab-4-JML-Lifecycle"></a>
### 🔍 Lab 4: Access Certification and Requests
**🔑 Key Learnings and Takeaways:**
* A review is a check-up. Manager asks: Do they still need this? Yes — approve. No — revoke.
* Leavers must lose access fast. Contractor terminated, had still IT access. Review caught it and Revoked it. Old access left alone is breach.
* Access should be asked for. Asha asked for Finance-Reports-Read. Manager approved/granted it. Auditors check: who asked, approved, when.
<details>
<summary>🖼️ <strong>CLICK HERE To View LAB 4 Diagrams And Screenshots ➡️</strong></summary>

<br>

#### Architecture Diagram
![Architecture Diagram](Lab04-Access-Certification-And-Requests/Screenshots/Architecture-Diagram.png)

* **Identity-Warehouse-Managers:**  
  ![Identity-Warehouse-Managers](Lab04-Access-Certification-And-Requests/Screenshots/Identity-Warehouse-Managers.png)  

* **Certification-Campaign:**  
 ![Certification-Campaign](Lab04-Access-Certification-And-Requests/Screenshots/Certification-Campaign.png)  

* **Manager-Decision:**  
  ![Manager-Decision](Lab04-Access-Certification-And-Requests/Screenshots/Manager-Decision.png)
  
* **Contractor-Revoked-Zero-ActiveRoles-And-ZeroEntitlements:**  
  ![Contractor-Revoked-Zero-ActiveRoles-And-ZeroEntitlements](Lab04-Access-Certification-And-Requests/Screenshots/Contractor-Revoked-Zero-ActiveRoles-And-ZeroEntitlements.png)

* **Access-Request-Approved:**  
  ![Access-Request-Approved](Lab04-Access-Certification-And-Requests/Screenshots/Access-Request-Approved.png)
</details>

---
### [↑ Back to Lab Execution Status](#lab-execution-status)

### 📊 Project Metrics
**Scope:**  Lab demo with 4 fictional identities.Built to show full IGA lifecycle, not production scale.
| Metric | Count |
| --- | --- |
| Identities Managed | 4 |
| Roles Created | 2 |
| Entitlements Created | 5+ |
| SoD Violations Found | 1 |
| Certification Completed | 1 |

### 🏢 Real-World Enterprise Mapping
| Lab | Enterprise Use Case |
|------|------|
| 👥 Lab 1 | HR Authoritative Source |
| 🔑 Lab 2 | Birthright Access |
| ⚖️ Lab 3 | Compliance Controls |
| ✍️ Lab 4 | Quarterly Access Reviews |

---
**🌐 Connect with me on LinkedIn:** 🔗 www.linkedin.com/in/sanjeev-shrestha-iam
