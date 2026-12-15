# GS Petrol Pump Payment

**A Django-based QR Fuel Payment System with secure, single-use QR vouchers.**

## 📖 Overview

GS Petrol Pump Payment is a QR-based fuel payment application developed using **Python and Django**.

The system allows users to generate QR vouchers by entering their mobile number and payment amount. These vouchers can then be uploaded and scanned at the petrol pump to verify the payment.

Each QR voucher is designed for single use. Once successfully verified and redeemed, it is deleted to prevent reuse and reduce the risk of fraudulent transactions.

## 📸 Project Screenshots

### 🏠 1. Home Page

The main page introduces the application and provides options to generate or scan QR vouchers.

<p align="center">
  <img src="project-screenshots/home.png" width="900" alt="GS Petrol Pump Payment Home Page">
</p>

---

### ➕ 2. Generate QR Voucher

Users enter their 10-digit mobile number and payment amount to generate a QR voucher.

<p align="center">
  <img src="project-screenshots/generate.png" width="900" alt="Generate QR Form">
</p>

### ⚠️ 3. Generate Form Validation

Displays validation errors when the user enters invalid or incomplete information.

<p align="center">
  <img src="project-screenshots/generate_validation.png" width="900" alt="Generate Form Validation">
</p>

### ✅ 4. QR Code Generated Successfully

Displays the generated QR voucher after successful form submission.

<p align="center">
  <img src="project-screenshots/generate_qrcode.png" width="900" alt="QR Code Generated Successfully">
</p>

---

### 📷 5. Scan QR Voucher

Users upload their QR voucher image and enter their mobile number for verification.

<p align="center">
  <img src="project-screenshots/scan.png" width="900" alt="Scan QR Form">
</p>

### ⚠️ 6. Scan Form Validation

Shows validation errors when the uploaded file or mobile number is invalid or incomplete.

<p align="center">
  <img src="project-screenshots/scan_validation.png" width="900" alt="Scan Form Validation">
</p>

### 🎉 7. Payment Verified Successfully

After successful QR verification and mobile number matching, the voucher is redeemed and cannot be reused.

<p align="center">
  <img src="project-screenshots/scan_successful.png" width="900" alt="Payment Verified and Redeemed">
</p>

---

### 🗄️ 8. Django Admin — Database Records

The Django Admin interface allows administrators to view stored QR voucher records.

<p align="center">
  <img src="project-screenshots/admin.PNG" width="900" alt="Django Admin QR Code Records">
</p>

### 💻 9. Project Structure & File Handling

A look at the Django project structure and QR image upload handling.

<p align="center">
  <img src="project-screenshots/user_upload_handle.PNG" width="900" alt="Django Project Structure and File Handling">
</p>

---

## ✨ Features

- QR Voucher Generation
- Mobile Number and Amount Input
- 10-Digit Mobile Number Validation
- QR Code Image Generation
- QR Voucher Image Upload
- QR Code Scanning and Decoding
- Mobile Number Verification
- Database-Based QR Voucher Records
- Single-Use QR Voucher System
- Automatic QR Voucher Deletion After Successful Redemption
- Form Validation and Error Handling
- Django Admin Integration
- Secure Voucher Verification Workflow

## ⚙️ How It Works

1. **Generate Voucher:** The user enters a mobile number and payment amount.
2. **Create QR Code:** Django generates a QR code containing the voucher information.
3. **Store Record:** The voucher information and mobile number are stored in the database.
4. **Upload QR:** At the petrol pump, the user uploads the generated QR image.
5. **Verify Details:** The application decodes the QR code and checks the stored voucher information against the submitted mobile number.
6. **Redeem Voucher:** If verification succeeds, the voucher is redeemed and its database record is deleted.
7. **Prevent Reuse:** The same voucher cannot be redeemed again because its record no longer exists.


## 🛠️ Tech Stack

### Backend
- Python
- Django

### Frontend
- HTML5
- CSS3

### QR Code Processing
- Python QR Code Library
- Pillow (Image Processing)

### Database
- Django ORM
- SQLite (if using the default Django database)

### Tools
- VS Code
- Git
- GitHub

## 🏗️ Project Workflow & Structure

The application follows Django's Model-View-Template (MVT) architecture.

- **Models:** Define and manage QR voucher records in the database.
- **Views:** Handle QR generation, image uploading, scanning, verification, and redemption.
- **Templates:** Display the home page, QR generation form, scanning form, and results.
- **Forms:** Handle user input and validation.
- **Media Files:** Store uploaded or generated QR images.
- **Django Admin:** Provides an interface to manage and inspect database records.

## 🚀 Run Locally

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd GS-Petrol-Pump-Payment
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

If your repository contains a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## 🎯 What I Learned

- Django MVT Architecture
- Django Models and ORM
- Database Record Management
- Django Views and URL Routing
- Form Handling and Validation
- GET and POST Requests
- QR Code Generation
- QR Code Image Uploading
- Image Processing and QR Decoding
- Database-Based Verification
- Single-Use Voucher Logic
- Django Admin Customization
- File Handling in Django

## 👨‍💻 Author

**Muhammad Sulman**

BSIT Student | Django Backend Developer

- **GitHub:** [muhammadsulmanofficial](https://github.com/muhammadsulmanofficial)
- **Email:** [muhammadsulmanofficial99@gmail.com](mailto:muhammadsulmanofficial99@gmail.com)

---

⭐ If you like this project, don't forget to give it a star!
