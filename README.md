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
* **AD users and groups synced to Okta (Lab 1):** Joiner and mover verified by Python API.
* **OIDC SSO OIDC app integrated with Okta SSO (Lab 2):** Group-based assignment.Login verified in logs. 
* **MFA Policy Enrollment policy + authentication policy (Lab 3):** Okta Verify required.
* **Leaver Audit Logging Leaver deactivated by API (Lab 4):** Sessions revoked, 204. ACTIVE → DEPROVISIONED.
---

### 🛠️ Key Skills Demonstrated
* AD to Okta identity sync, group-based provisioning, API verification.
* OIDC SSO integration, OAuth 2.0 private-key JWT, group app assignment.
* MFA enrollment policy, app sign-in policy, Okta Verify enforcement.
* Leaver deactivation, session revocation, System Log audit evidence.
  
### 🧰 Technologies Used
| Category | Technologies |
|-----------|-------------|
| Identity Provider | Okta Workforce Identity Cloud |
| Directory | Microsoft Active Directory, Okta AD Agent |
| Authentication | OIDC, OAuth 2.0, MFA, Okta Verify |
| Automation | Python, REST APIs, Private-key JWT |
| AI-Assisted Engineering | Claude, ChatGPT, Copilot |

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
* Token proves it: ID token shows iss, aud, exp, sub, groups.
##### 💡 Python-Scripts-Used-In-Lab03:    
   - get_authenticators.py
   - get_mfa_group.py
   - get_mfa_enrollment_policy.py
   - get_access_policy.py
   - create_mfa_test_user.py
   - get_mfa_logs_factors.py
   - rescue_remove_me_from_mfa_group.py
   - get_embed_link.py
   - get_oidc_login_url.py
   - get_embed_link.py
     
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
<details>
<summary>🖼️ <strong>CLICK HERE To View LAB 4 Diagrams And Screenshots ➡️</strong></summary>

<br>

#### Architecture Diagram
![Architecture Diagram](Lab04-Leaver-Audit-Logging-Automation/Screenshots/Architecture-Diagram.png)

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

---
**🌐 Connect with me on LinkedIn:** 🔗 www.linkedin.com/in/sanjeev-shrestha-iam
