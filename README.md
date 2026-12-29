## 📦 Okta: API-Driven SSO/MFA Automation    
[![Okta](https://img.shields.io/badge/Okta-Workforce-00297A?style=flat-square)](https://github.com/sanjeev0276)
[![SSO](https://img.shields.io/badge/SSO-OIDC-007DC1?style=flat-square)](https://github.com/sanjeev0276)
[![MFA](https://img.shields.io/badge/MFA-Policies-1A5D1A?style=flat-square)](https://github.com/sanjeev0276)
[![API](https://img.shields.io/badge/API--Driven-REST-6C3483?style=flat-square)](https://github.com/sanjeev0276)
[![Python](https://img.shields.io/badge/Python-Automation-3776AB?style=flat-square)](https://github.com/sanjeev0276)
[![Terraform](https://img.shields.io/badge/Terraform-IaC-844FBA?style=flat-square)](https://github.com/sanjeev0276)
**• Author:** Sanjeev Shrestha | DFW, TX  
**• Target Roles:** IAM/IGA Engineer | Entra ID | Okta | SailPoint | Active Directory <br>
**• Environment:** Okta Workforce, REST API, GitHub | <small><i>Original project. Fictional data. No affiliation.</i></small> <br>
**• LinkedIn**: www.linkedin.com/in/sanjeev-shrestha-iam
### 🗺️ Overall Architecture Overview 
 ![Architecture_Overview](Overall-Architecture-Diagram-V2.png)
- **AD Agent:** directory integration and synchronization.
- **Python/REST:** API-based verification and automation.
- **Terraform:** AD-synced groups referenced as data sources.
- **GitHub Actions:** Python syntax check on every push.
--- 
### 🧭 Quick Navigation and Status
<a id="lab-execution-status"></a>
|Lab|Key Area|Done|
|-|-|-|
|[**Go to Lab01➡️**](#lab-1-RBAC-Model)|AD-Okta Sync API Automation|✅|
|[**Go to Lab02➡️**](#lab-2-SAML-SSO-Integration)|OIDC-SSO App Integration|✅|
|[**Go to Lab03➡️**](#lab-3-MFA-Policy)|MFA Authentication Policy Automation|✅|
|[**Go to Lab04➡️**](#lab-4-JML-Lifecycle)|Leaver Audit Logging Automation|✅|

---
### 📈 Summary and Business Impact
* **Lab 1 | Identity Integration:** AD → Okta sync; Python API verified joiner/mover.
* **Lab 2 | SSO:** OIDC integration; group-based app access and login verified. 
* **Lab 3 | MFA:** Enrollment and authentication policies; Okta Verify enforcement tested.
* **Lab 4 | Leaver:** API deactivation, session revocation and denied login verified in System Logs.
---

### 🛠️ Key Skills Demonstrated
* AD to Okta identity sync, group-based provisioning, API verification.
* OIDC SSO integration, OAuth 2.0 private-key JWT, group app assignment.
* MFA enrollment policy, app sign-in policy, Okta Verify enforcement.
* Leaver deactivation, session revocation, System Log audit evidence.
  
### 🧰 Technologies Used
| Category | Technologies |
|-----------|-------------|
| Identity | Okta Workforce, AD, AD Agent |
| Authentication | OIDC, OAuth 2.0, MFA, Okta Verify |
| Automation | Python, REST, Private-key JWT |
| IaC / CI | Terraform, GitHub Actions |
| AI-Assisted | Claude, ChatGPT, Copilot |

 ##### 💡 Python-Scripts-Used-In-All-Labs:
    - get_okta_token.py
    - generate_key.py
    
<a id="lab-1-RBAC-Model"></a>
### 🔍 Lab 1: AD-Okta Sync API Automation
**🔑 Key Learnings and Takeaways:**
* OAuth > SSWS: Private Key JWT gets Bearer token. No shared secret.
* Group = Access: Asha in SSO group. Ravi in MFA group.
* API proves it: GET group + members = 200 Success.
 ##### 💡 Python-Scripts-Used-In-Lab01:    
    - verify_user_group.py
    - verify_mover.py
**💡 Okta-APIs-Used-In-Lab01:**  
  ![Okta-APIs-Used-In-Lab01](Lab01-AD-Okta-Sync-API-Automation/Screenshots/Okta-APIs-Used-In-Lab01.png)       
<details>
<summary>🖼️ <strong>CLICK HERE To View LAB 1 Diagrams And Screenshots ➡️</strong></summary>
 
 #### Architecture Diagram
![Architecture-Diagram](Lab01-AD-Okta-Sync-API-Automation/Screenshots/Architecture-Diagram.png)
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
##### 💡 Python-Scripts-Used-In-Lab02:    
    - verify_oidc_app.py
    - get_system_logs.py
**💡 Okta-APIs-Used-In-Lab02:**  
  ![Okta-APIs-Used-In-Lab02](Lab02-OIDC-SSO-App-Integration/Screenshots/Okta-APIs-Used-In-Lab02.png)  
<details>
<summary>🖼️ <strong>CLICK HERE To View LAB 2 Diagrams And Screenshots ➡️</strong></summary>
<br>
 
#### Architecture Diagram
![Architecture-Diagram](Lab02-OIDC-SSO-App-Integration/Screenshots/Architecture-Diagram.png)   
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
### 🔍 Lab 3: MFA-Authentication-Policy-Automation
**🔑 Key Learnings and Takeaways:**
* Group = Who needs MFA AD group SG-Okta-MFA-Required syncs to Okta.
* 2 Policies, 2 Jobs Enrollment = who must enroll. App sign-in = when MFA is asked.
* Proof in Logs MFA success/failure shown in System Log + user factors API.
##### 💡 Python-Scripts-Used-In-Lab03:    
   - get_authenticators.py
   - get_mfa_group.py
   - get_mfa_enrollment_policy.py
   - get_access_policy.py
   - ..rest in Python-Scripts folder
     
**💡 Okta-APIs-Used-In-Lab03:**  
  ![Okta-APIs-Used-In-Lab03](Lab03-MFA-Authentication-Policy-Automation/Screenshots/Okta-APIs-Used-In-Lab03.png)  
<details>
<summary>🖼️ <strong>CLICK HERE To View LAB 3 Diagrams And Screenshots ➡️</strong></summary>

 #### Architecture Diagram 
![Architecture Diagram](Lab03-MFA-Authentication-Policy-Automation/Screenshots/Architecture-Diagram.png)
 * **Authenticators-API:**  
  ![Authenticators-API](Lab03-MFA-Authentication-Policy-Automation/Screenshots/Authenticators-API.png)
* **MFA-Enrollment-Policy-UI:**  
  ![MFA-Enrollment-Policy-UI](Lab03-MFA-Authentication-Policy-Automation/Screenshots/MFA-Enrollment-Policy-UI.png)
* **MFA-Enrollment-Policy-API:**  
  ![MFA-Enrollment-Policy-API](Lab03-MFA-Authentication-Policy-Automation/Screenshots/MFA-Enrollment-Policy-API.png)
* **MFA-Authentication-Policy-App-UI:**  
  ![MFA-Authentication-Policy-App-UI](Lab03-MFA-Authentication-Policy-Automation/Screenshots/MFA-Authentication-Policy-App-UI.png)
* **MFA-Authentication-Policy-UI:**  
  ![MFA-Authentication-Policy-UI](Lab03-MFA-Authentication-Policy-Automation/Screenshots/MFA-Authentication-Policy-UI.png)
* **MFA-Authentication-Policy-API:**  
  ![MFA-Authentication-Policy-API](Lab03-MFA-Authentication-Policy-Automation/Screenshots/MFA-Authentication-Policy-API.png)
* **MFA-Logs-Factors-API:**  
  ![MFA-Logs-Factors-API](Lab03-MFA-Authentication-Policy-Automation/Screenshots/MFA-Logs-Factors-API.png)
</details>

---
### [↑ Back to Lab Execution Status](#lab-execution-status)
<a id="lab-4-JML-Lifecycle"></a>
### 🔍 Lab 4: Leaver Audit Logging Automation
**🔑 Key Learnings and Takeaways:**
* Leaver disabled in AD, deactivated in Okta by API. ACTIVE → DEPROVISIONED.
* Deactivate is not enough. Revoke Okta sessions too. DELETE sessions = 204.
* System Log proves it all. Deactivate, revoke, denied login. Audit evidence for SOC 2 mapping.
##### 💡 Python-Scripts-Used-In-Lab04:    
    - leaver_after.py
    - leaver_audit_logs.py
    - leaver_before.py
    - leaver_deactivate.py
**💡 Okta-APIs-Used-In-Lab04:**  
  ![Okta-APIs-Used-In-Lab04](Lab04-Leaver-Audit-Logging-Automation/Screenshots/Okta-APIs-Used-In-Lab04.png)  
<details>
<summary>🖼️ <strong>CLICK HERE To View LAB 4 Diagrams And Screenshots ➡️</strong></summary>
 
 #### Architecture Diagram
![Architecture Diagram](Lab04-Leaver-Audit-Logging-Automation/Screenshots/Architecture-Diagram.png)
* **Leaver-After-API:**  
  ![Leaver-After-API](Lab04-Leaver-Audit-Logging-Automation/Screenshots/Leaver-After-API.png)  
* **Leaver-Audit-Log-API:**  
 ![Leaver-Audit-Log-API](Lab04-Leaver-Audit-Logging-Automation/Screenshots/Leaver-Audit-Log-API.png)  
* **Leaver-Before-API:**  
  ![Leaver-Before-API](Lab04-Leaver-Audit-Logging-Automation/Screenshots/Leaver-Before-API.png)  
* **Leaver-Deactivate-Revoke-API:**  
  ![Leaver-Deactivate-Revoke-API](Lab04-Leaver-Audit-Logging-Automation/Screenshots/Leaver-Deactivate-Revoke-API.png)
* **SOC 2 Mapping:** CC6.1 Logical Access, CC6.2 Provisioning/Deprovisioning, CC6.3 Access Removal, CC7.2 System Monitoring
</details>

---
### [↑ Back to Lab Execution Status](#lab-execution-status)

### 📊 Project Metrics
**Scope:** Lab demo with 2 fictional identities and 2 AD groups. Built to show full Okta SSO/MFA lifecycle, not production scale.
| Metric | Count |
| --- | --- |
| Distinct Okta APIs | 16 |
| OAuth 2.0 Scopes | 6 |
| SOC 2 Controls Mapped | 4 |
| AD Groups | 2 |

---
**🌐 Connect with me on LinkedIn:** 🔗 www.linkedin.com/in/sanjeev-shrestha-iam
