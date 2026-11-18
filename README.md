
# RFP-Insight-Engine
### Intelligent RFP Analysis & Inventory Matching Platform

RFP-Insight-Engine is a Python-based web application designed to automate the analysis of Request for Proposal (RFP) documents and match requested products against available inventory.

The platform processes RFP and inventory files, evaluates product specifications, checks stock availability, calculates pricing information, and generates structured reports in PDF, Excel, or CSV formats.

## Key Features

- **Multi-Format File Upload:** Supports PDF, Excel (.xlsx), and CSV files for both RFP and inventory data.
- **Automated Product Matching:** Matches requested products with corresponding inventory records.
- **Stock Availability Verification:** Compares requested quantities against available inventory.
- **Specification Matching:** Evaluates product specifications using text-based matching and calculates a match percentage.
- **Pricing Analysis:** Extracts unit prices and testing costs and calculates combined pricing information.
- **Due-Date Analysis:** Calculates the number of months remaining until the specified delivery due date.
- **Automated Report Generation:** Generates structured reports in PDF, Excel, or CSV formats.
- **Web-Based Interface:** Provides a simple Flask interface for uploading documents and selecting the desired report format.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Data Processing | Pandas |
| PDF Extraction | Tabula-py |
| PDF Report Generation | ReportLab |
| Data Formats | PDF, Excel, CSV |
| Frontend | HTML, CSS |

## Application Workflow

1. Upload the RFP document.
2. Upload the corresponding inventory file.
3. Select the required output format.
4. The application extracts and processes the input data.
5. Requested products are matched against inventory records.
6. Stock availability, specification matching, pricing, and due-date information are evaluated.
7. A structured report is generated for download.

## Input Data Requirements

The application expects the following columns in the uploaded files.

### RFP File

| Column | Description |
|---|---|
| RFP_ID | Unique RFP identifier |
| Product_Name | Requested product name |
| Quantity | Required quantity |
| Due_Date | Expected delivery date |
| Requested_Specs | Required product specifications |

### Inventory File

| Column | Description |
|---|---|
| SKU_ID | Inventory product identifier |
| Product_Name | Product name |
| Stock_Qty | Available stock quantity |
| Unit_Price | Product unit price |
| Test_Cost | Product testing cost |
| Specs | Available product specifications |

**Note:** The application currently uses exact product-name matching and token-based specification comparison. Uploaded files should follow the expected column names and data formats.

## Generated Reports

The application generates reports containing:

- RFP and SKU identifiers
- Product names
- Stock availability status
- Months remaining until the due date
- Unit price
- Specification matching percentage
- Testing cost
- Combined price information

Supported export formats:

- PDF
- Excel (.xlsx)
- CSV

## Project Structure

```text
RFP-Insight-Engine/
│
├── app.py
│
├── templates/
│   └── form.html
│
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Kaushik142006/RFP-Insight-Engine.git

cd RFP-Insight-Engine
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install Flask pandas openpyxl reportlab tabula-py
```

**Additional requirement:** Java must be installed and available in PATH for Tabula-based PDF extraction.

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

```text
http://127.0.0.1:5000
```

Upload your RFP and inventory files, choose an output format, and generate your report.

## Future Enhancements

- Advanced NLP-based requirement extraction.
- Semantic similarity-based product matching.
- Intelligent specification comparison.
- Automated supplier recommendations.
- Database integration for inventory management.
- Enhanced reporting and analytics dashboards.

## Author

**Kaushik Sathyanarayana**

Machine Learning Engineer | AI Application Developer | Data Scientist

- GitHub: https://github.com/Kaushik142006
- LinkedIn: https://www.linkedin.com/in/kaushik-sathyanarayana-6ab49432b/

---

*RFP-Insight-Engine — Simplifying RFP analysis through intelligent document processing and automated inventory matching.*
