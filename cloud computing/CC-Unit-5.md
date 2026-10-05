# UNIT-5: Cloud Security

> *Syllabus: 6 Hrs.* · Source: `pdf notes/CC-Unit-5.pdf` (6 pages, handwritten pages 31–36)

---

## # Cloud Security — Introduction

Cloud security refers to the **set of measures and practices designed to protect data, applications, and infrastructure in cloud computing environments**. As organizations increasingly adopt cloud services, ensuring the security and privacy of their data becomes a critical concern, because the **cloud is a shared resource**. Cloud security involves a comprehensive range of rules, technologies, and procedures used to safeguard data, applications, and the related computing infrastructure. Cloud security is a subdomain of computer security, network security, and information security in general.

---

## # Cloud Security Issues *[Imp]*

1. **Data breaches:** Unauthorized access to sensitive data stored in the cloud is a significant concern. Breaches can occur due to weak access controls, inadequate encryption, or insider threats.
2. **Insecure interfaces and APIs:** Cloud services often provide interfaces and APIs to interact with their platform. If these interfaces and APIs are not properly secured, they can be exploited by attackers to gain unauthorized access or manipulate data.
3. **Insider threats:** While cloud providers invest heavily in security measures, the actions of authorized users within an organization can still pose a risk. Insiders may intentionally or accidentally expose sensitive information or compromise the security of cloud resources.
4. **Data loss:** Cloud service providers can experience data loss due to factors such as hardware failures, natural disasters, or software bugs. Organizations should have proper backup and disaster recovery strategies to mitigate the risk of permanent data loss.
5. **Inadequate identity and access management:** Weak identity and access management practices can lead to unauthorized access to cloud resources. This includes issues like poor password policies, insufficient authentication mechanisms, etc.
6. **Shared infrastructure vulnerabilities:** Cloud computing environments are built on shared infrastructure, which means that vulnerabilities affecting one customer's data or application can potentially impact others.

---

## # Cloud Security Challenges and Risks *[Imp]*

> **# Challenges and issues are the same**, so if asked "cloud security challenges" we will write the points of cloud security issues that we just studied before this topic.

### # Cloud Security Risks
1. **The effect on company's ROI:** A security breach or data loss can have a significant impact on a company's return on investment (ROI). These losses can include direct costs such as legal fees, potential regulatory fines etc. Indirect costs may arise from reputational damage, customer churn etc.
2. **Compatibility:** Going to cloud may not be compatible with the organization's current technology. It should be studied properly.
3. **Trust:** Customers entrust their sensitive data to businesses that utilize cloud services. If a company experiences a data breach or security incident, it can erode customer trust.
4. **Reputation:** A security breach or data loss can damage a company's reputation in the market.
5. **Account hijacking:** If an attacker gains control over a user's cloud account credentials, they can misuse the account to manipulate resources, access sensitive data, or launch further attacks.

---

## # Software-as-a-Service Security

Software-as-a-Service (SaaS) security refers to the **measures and practices implemented to protect the security and privacy of data and applications in a SaaS environment**. SaaS is a cloud computing environment or model where software applications are hosted and provided to customers over the internet, eliminating the need for on-premises infrastructure and software installation.

Future cloud computing models will most likely integrate the usage of SaaS. As a result of the shift to cloud computing, new business models emerge, and then there will be need for new security requirements and concerns. To avoid losing their data, companies or end-users will need to examine vendor rules on data security. The security risks to be discussed with cloud computing vendors are:

1. **Compatibility:** Migration to the cloud may cause compatibility issues with an existing IT infrastructure, as well as with a company's security needs and organizational regulations.
2. **Trust:** Not all service providers are created equal. Unforeseen incidents may cause disruptions to cloud computing services.
3. **Security:** The entire structure should be evaluated. Where will your data be stored? Who will have access to data? What security and protection does the cloud provider provide? etc.
4. **Lack of control over performance:** There is always the possibility that the system quality is unable to deliver excellent services at all times.
5. **Lack of control over the quality:** A company must have faith in the quality standards that a provider can supply over time.

---

## # Security Monitoring *[Imp]*

Security monitoring is the **process of actively monitoring systems to detect and respond to security events and incidents**. The goal of security monitoring is to identify potential security threats, breaches, or suspicious activities in real-time, allowing timely investigation and response to mitigate the impact of an incident.

**Centralized security information management systems** should be utilized to offer security vulnerability verification and to continuously monitor systems using automated methods to identify possible concerns. Some of the key aspects of security monitoring are as follows:

1. **Log monitoring:** Security monitoring involves analyzing logs generated by various systems and devices, such as servers, firewalls, intrusion detection systems, and antivirus software.
2. **Intrusion Detection and Prevention Systems:** IDS/IPS solutions monitor network traffic in real-time, searching for patterns or signatures that indicate potential attacks or security breaches.
3. **Threat Intelligence:** Threat intelligence feeds and databases help security teams identify and respond to emerging threats more effectively.
4. **Continuous Monitoring:** Security monitoring should be done continuously. It is an ongoing process, not a one-time activity.
5. **User Behaviour Analytics (UBA):** UBA focuses on analyzing user behaviour patterns to identify anomalous activities that may indicate insider threats or compromised accounts.

---

## # Security Architecture Design *[Imp]*

A security architecture design in cloud should be established with consideration of processes such as **enterprise authentication and authorization, access control, confidentiality, integrity, accountability, privacy, availability** etc.

The development of a secure architecture gives engineers, data center operations staff, and network operations staff a **standardized blueprint for designing, building, and testing the security of applications and systems**. Following are the principles to be ensured during cloud security architecture design:

1. **Vulnerability Assessment:** Vulnerability assessment categorizes network assets to better prioritize vulnerability-mitigation initiatives such as patching and system upgrades. It assesses the success of risk mitigation by establishing objectives such as reduced vulnerability exposure and faster mitigation.
2. **Data Privacy:** A risk assessment, as well as a gap analysis of controls and processes, must be conducted. Formal privacy processes and activities must be defined and maintained based on this data. Privacy controls and protection, like security, must be incorporated into the secure architectural design.
3. **Data Security:** Enterprises will need to bring security to the data level to ensure that their data is secure wherever it travels. It can also compel the encryption of particular types of data and restrict access to the data to only specific people.
4. **Application Security:** The security features and requirements are defined here, and the application security test results are examined. Application security methods, secure coding rules, training etc. are often developed together by the security and development teams.
5. **Virtual Machine Security:** Firewalls, intrusion detection and prevention, integrity monitoring, and log inspection may all be implemented as software on virtual machines to boost server and application protection. By applying this conventional line of protection to the virtual machine itself, we can safeguard the migration of essential programs and data to the cloud.

*Side note (Nepali, translated): "For **Data, Application & Virtual Machine Security** in detail, this (the points above) is better."* — i.e. the syllabus topics "Data and application security" and "Virtual machine security" are answered with points 3, 4 and 5 above.

---

## # Legal Issues and Aspects

1. **Data Privacy and Security:** When storing data in the cloud, organizations must ensure compliance with applicable data protection laws and regulations.
2. **Jurisdictional Issues:** The global nature of cloud services can raise jurisdictional issues. Data stored in the cloud may be subject to the laws and regulations of multiple countries, which can conflict with one another.
3. **Cross-border transfer of data:** Before doing cross-border transfer of data, the user should be notified, provided choice, and confirmed safety, data integrity, access etc.
4. **Data Ownership and Control:** Determining ownership and control of data stored in the cloud can be complex. Organizations should carefully review their agreements with cloud service providers to understand rights and responsibilities regarding data ownership and control.
5. **Compliance and Regulatory Requirements:** Organizations operating in specific industries or regions may have industry-specific or regulatory compliance requirements that must be met when using cloud services.

*(A short Nepali margin note next to point 1 is not legible.)*

---

## # Multi-tenancy Issues

**Multi-tenancy** means **multiple customers of a cloud vendor are using the same computing resources**. Despite the fact that they share resources, cloud customers aren't aware of each other and their data is kept totally separate. It helps to better use of resources and lower costs. But it has the following issues:

1. **Security:** There is always a risk of data loss, data theft, and hacking.
2. **Performance:** SaaS applications are at different places, and it affects the response time. It usually takes longer to respond and is much slower than server applications.
3. **Less powerful:** It lacks many essential computing features, which makes it less powerful.
4. **Noisy neighbour effect:** If a tenant uses a lot of computing resources, other tenants may suffer because of their lowered computing power.
5. **Monitoring:** Constant monitoring is vital for the cloud service provider to check if there is an issue in the multi-tenancy system. If any problem arises, it must get solved immediately without disturbing system efficiency.

<!-- past-questions-auto-section -->

---

## Past Exam Questions

_Every past question (new course 2079–2082 + Model Set, and on-syllabus old-course 2069–2081) that maps to Unit 5: Cloud Security._  
_Repeated questions are listed once. Each ★ = one extra time it was asked. "(old)" = old-course paper. Exact wordings are listed under each one._

### Primary (this unit is the main topic)

- ★×6 **Network intrusion detection in the cloud: how intrusions are detected (anomaly vs signature based).** — _asked 7×: 2081 (old), 2078 (old), 2075 (old), 2073 (old), 2072 (old), 2071 (old), 2069 (old)_
    - [2081 (old)] Write short notes on (any two): Network Intrusion detection
    - [2078 (old) [1+5]] What is intrusion detection? How are network intrusion detection systems implemented in cloud networks?
    - [2075 (old) [3+3]] Why intrusion detection systems are implemented in cloud networks? How anomaly based intrusion detection system differs from signature based?
    - [2073 (old) [2+4]] What do you mean by an intrusion in a cloud network? How intrusions in cloud networks are detected?
    - [2072 (old) [6]] What do you mean by network intrusion detection?
    - [2071 (old) [6]] Explain the different types of implementing Network Intrusion Detection Systems in cloud.
    - [2069 (old) [6]] Explain the process of implementation of Network Intrusion detection.
- ★★★★ **Describe the security architecture design in cloud (guidelines and principles).** — _asked 5×: 2079 B, 2082 B, 2076 (old), 2071 (old), 2069 (old)_
    - [2079 Section B [5]] Describe the guidelines and principles to be followed while designing cloud security architecture ?
    - [2082 Section B [5]] Describe the security architecture design in cloud.
    - [2076 (old) [6]] Discuss the security architecture, trust architecture and governance framework for ensuring cloud security controls.
    - [2071 (old) [6]] Discuss how security architecture and trust architecture ensure security of cloud service networks.
    - [2069 (old) [6]] How can you design the security architecture in cloud? Explain.
- ★★★★ **Discuss the cloud security issues / threats / challenges and risks.** — _asked 5×: 2080 B, 2081 B, Model Set B, 2081 (old), 2072 (old)_
    - [2080 Section B] What are the challenges and risk in cloud security?
    - [2081 Section B [5]] Describe the cloud security threat issues.
    - [Model Set Section B] Discuss the cloud security issues.
    - [2081 (old)] Write short notes on (any two): Security threats in cloud
    - [2072 (old) [6]] Explain the cloud security challenges.
- ★★★ **How is security monitoring done in the cloud (Monitoring-as-a-Service: early detection, log centralization)?** — _asked 4×: 2081 B, 2076 (old), 2074 (old), 2071-II (old)_
    - [2081 Section B [5]] How is security monitoring done in the cloud?
    - [2076 (old) [6]] Describe the cloud services provided under Monitoring-as-a-Service.
    - [2074 (old) [6]] Explain how services like early detection, log centralization and continuous system patching are provided under Monitoring-as-a-Service?
    - [2071-II (old) [6]] What is the role of Early Detection and Intelligent Log Centralization and Analysis services in Monitoring-as-a-Service (MaaS) Model?
- ★★★ **How is virtual machine (host) security enforced in the cloud?** — _asked 4×: Model Set B, 2076 (old), 2074 (old), 2071-II (old)_
    - [Model Set Section B] How is virtual machine security enforced ?
    - [2076 (old) [6]] Discuss different approaches used for ensuring host security in cloud networks.
    - [2074 (old) [6]] What is host security? Discuss various approaches for ensuring host security in cloud networks.
    - [2071-II (old) [6]] Explain the different approaches for enforcing host security in a cloud environment.
- ★ **What security mechanisms are implemented to secure a cloud environment?** — _asked 2×: 2081 B, 2082 B_
    - [2081 Section B [5]] What are the various security mechanisms adapted to secure cloud environment?
    - [2082 Section B [5]] Discuss the various security mechanisms that are implemented to secure a cloud.
- ★ **Data segmentation and credential management for host security.** — _asked 2×: 2073 (old), 2071-II (old)_
    - [2073 (old) [6]] How data segmentation and credential management ensures host security in a cloud? Explain with suitable example.
    - [2071-II (old)] Write short notes on (any two): Data Segmentation and Credential Management
- **Discuss the features provided under Security-as-a-service in the cloud?** — _asked 1×: 2079 B_
- **How data and application security is enforced in cloud?** — _asked 1×: 2080 B_
- **Write short notes on (any two): Risk Assessment in Cloud** — _asked 1×: 2073 (old)_

<!-- past-questions-auto-section -->
