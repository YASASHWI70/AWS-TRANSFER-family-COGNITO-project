# 🚀 AWS Transfer Family Server with Amazon Cognito as a Custom Identity Provider

This project demonstrates how to configure **AWS Transfer Family** to authenticate users using **Amazon Cognito**, with **AWS Lambda** and **DynamoDB** providing additional identity logic.  
This architecture enables secure, serverless SFTP/FTPS/FTP access backed by Amazon S3.

---

## 🏗 Architecture Overview

The solution uses these AWS components:

- **AWS Transfer Family** – SFTP/FTPS/FTP server
- **Amazon S3** – File storage for each authenticated user
- **Amazon Cognito User Pool** – Authentication (username/password, MFA, etc.)
- **AWS Lambda** – Custom identity integration logic
- **Amazon DynamoDB** – Stores user directory mappings + metadata
- **IAM Roles & Policies** – Fine-grained access control

See the architecture diagram in `/architecture/architecture.png`.

---

## 🔄 Authentication Flow

1. User connects to AWS Transfer Family server (SFTP/FTPS/FTP).
2. Transfer Family calls a **Lambda function** to validate the user.
3. Lambda queries **Cognito User Pool** to authenticate username/password.
4. Lambda reads **user metadata** from DynamoDB (home directory, role).
5. Lambda returns authorization details to Transfer Family.
6. Transfer Family grants access to the appropriate **S3 folder**.

This architecture is modular, secure, and scalable.

---

## 📦 Services Used

|      Service        |      Purpose                        |
|---------------------|-------------------------------------|
| Amazon Cognito      | User authentication                 |
| AWS Transfer Family | SFTP/FTPS/FTP endpoint              |
| Amazon S3           | Backend file storage                |
| DynamoDB            | User metadata (home folders, roles) |
| Lambda              | Custom identity logic               |
| IAM                 | Permissions + Role management       |

---

## 🧪 Steps to Deploy (Summary)

1. Create an S3 bucket for user files.  
2. Set up a Cognito User Pool and create a test user.  
3. Create a DynamoDB table with primary key `Username`.  
4. Deploy the Lambda authentication function.  
5. Configure AWS Transfer Family server to use your Lambda function as the identity provider.  
6. Test the login using SFTP client / AWS console.  
7. Upload or download files through the mapped S3 directory.

Detailed screenshots are available in `/screenshots`.

---


## 🔐 IAM Policies
###Lambda Execution Role (lambda-execution-role.json)
### Transfer Family Access Policy (transfer-family-access-policy.json)

---

## 🗂 Sample DynamoDB Record (`sample-user-record.json`)

---

## 🖼 Screenshots

Screenshots of:
- Cognito User Pool  
- DynamoDB table  
- Lambda function  
- Transfer Family server  
- Login test  

are included in `/screenshots`.

---

## 🧹 Cleanup Instructions (## Important to Avoid Charges)

After testing, delete:

- Transfer Family server (main cost)
- Lambda function
- DynamoDB table
- Cognito User Pool
- S3 files (optional)
- IAM roles created

Total cost during testing: **₹12–₹25**.

---

## 🎓 What I Learned

- How AWS authentication works end-to-end  
- How to integrate Cognito, DynamoDB, and Lambda  
- How AWS Transfer Family manages identity  
- IAM roles, least privilege, and access control  
- Real-world serverless authentication architecture  

---

## 📌 Suitable For

- Cloud Practitioner students  
- Cloud/DevOps engineers  
- AWS beginners building portfolio projects  

---

## 👤 Author  
*Yasashwi S G*  
LinkedIn: www.linkedin.com/in/yasashwi-s-g-9ba868272

