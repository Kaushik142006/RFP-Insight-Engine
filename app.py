from flask import Flask, render_template, request, send_file
import pandas as pd
import time as t
from datetime import datetime, date
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
import tabula


app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        rfp_file = request.files['rfp_file']
        inventory_file = request.files['inventory_file']
        form = request.form.get('output_format')

        # === File reading logic (same as your original code) ===
        if rfp_file.filename[-5:].lower() == ".xlsx" and inventory_file.filename[-5:].lower() == ".xlsx":
            df1 = pd.read_excel(rfp_file)
            df2 = pd.read_excel(inventory_file)
        elif rfp_file.filename[-5:].lower() == ".xlsx" and inventory_file.filename[-4:].lower() == ".csv":
            df1 = pd.read_excel(rfp_file)
            df2 = pd.read_csv(inventory_file)
        elif rfp_file.filename[-5:].lower() == ".xlsx" and inventory_file.filename[-4:].lower() == ".pdf":
            df1 = pd.read_excel(rfp_file)
            dfs_inv = tabula.read_pdf(inventory_file, pages='all', multiple_tables=False)
            df2 = dfs_inv[0] if isinstance(dfs_inv, list) else dfs_inv
        elif rfp_file.filename[-4:].lower() == ".csv" and inventory_file.filename[-5:].lower() == ".xlsx":
            df1 = pd.read_csv(rfp_file)
            df2 = pd.read_excel(inventory_file)
        elif rfp_file.filename[-4:].lower() == ".csv" and inventory_file.filename[-4:].lower() == ".csv":
            df1 = pd.read_csv(rfp_file)
            df2 = pd.read_csv(inventory_file)
        elif rfp_file.filename[-4:].lower() == ".csv" and inventory_file.filename[-4:].lower() == ".pdf":
            df1 = pd.read_csv(rfp_file)
            dfs_inv = tabula.read_pdf(inventory_file, pages='all', multiple_tables=False)
            df2 = dfs_inv[0] if isinstance(dfs_inv, list) else dfs_inv
        elif rfp_file.filename[-4:].lower() == ".pdf" and inventory_file.filename[-5:].lower() == ".xlsx":
            dfs_rfp = tabula.read_pdf(rfp_file, pages='all', multiple_tables=False)
            df1 = dfs_rfp[0] if isinstance(dfs_rfp, list) else dfs_rfp
            df2 = pd.read_excel(inventory_file)
        elif rfp_file.filename[-4:].lower() == ".pdf" and inventory_file.filename[-4:].lower() == ".csv":
            dfs_rfp = tabula.read_pdf(rfp_file, pages='all', multiple_tables=False)
            df1 = dfs_rfp[0] if isinstance(dfs_rfp, list) else dfs_rfp
            df2 = pd.read_csv(inventory_file)
        elif rfp_file.filename[-4:].lower() == ".pdf" and inventory_file.filename[-4:].lower() == ".pdf":
            dfs_rfp = tabula.read_pdf(rfp_file, pages='all', multiple_tables=False)
            df1 = dfs_rfp[0] if isinstance(dfs_rfp, list) else dfs_rfp
            dfs_inv = tabula.read_pdf(inventory_file, pages='all', multiple_tables=False)
            df2 = dfs_inv[0] if isinstance(dfs_inv, list) else dfs_inv
        else:
            return "Unsupported file type combination! Only CSV, Excel, and PDF are allowed."

        # === Original processing logic ===
        r_inventory=[] 
        r_stock=[]  
        r_price=[]  
        r_test_cost=[]  
        r_date=[]  
        r_id=[]  
        r_sku=[] 
        r_t_price=[] 
        r_specs_match = []

        for i in df1['Product_Name'].values:
            if i in df2['Product_Name'].values:
                r_inventory.append(i)
                rfp_id=df1[df1['Product_Name'] == i]['RFP_ID'].item()
                r_id.append(rfp_id)
                sku=df2[df2['Product_Name']==i]['SKU_ID'].item()
                r_sku.append(sku)
                qty_needed = df1[df1['Product_Name'] == i]['Quantity'].item()
                stock_qty = df2[df2['Product_Name'] == i]['Stock_Qty'].item()
                test_cost=df2[df2['Product_Name']==i]['Test_Cost'].item()
                r_test_cost.append(test_cost)
                price = df2[df2['Product_Name'] == i]['Unit_Price'].item()
                r_price.append(price)
                today = date.today()
                future_date_str = df1[df1['Product_Name'] == i]['Due_Date'].item()  
                try:
                    future_date = datetime.strptime(future_date_str, "%d-%m-%Y")
                except ValueError:
                    future_date = datetime.strptime(future_date_str, "%Y-%m-%d")
                months_left = (future_date.year - today.year) * 12 + (future_date.month - today.month)
                r_date.append(months_left)
                total_price=df2[df2['Product_Name']==i]['Test_Cost'].item()+df2[df2['Product_Name'] == i]['Unit_Price'].item()
                r_t_price.append(total_price)
                if qty_needed <= stock_qty:
                    r_stock.append("Available")
                else:
                    r_stock.append("Not Available")
                specs_rfp = str(df1[df1['Product_Name'] == i]['Requested_Specs'].item()).lower().split()
                specs_inv = str(df2[df2['Product_Name'] == i]['Specs'].item()).lower().split()
                matches = sum(1 for s in specs_rfp if s in specs_inv)
                match_percentage = (matches / len(specs_rfp) * 100) if len(specs_rfp) > 0 else 0.0
                r_specs_match.append(round(match_percentage, 2))

        results = pd.DataFrame({
            'RFP_ID': r_id,
            'SKU_ID': r_sku,
            'Product_Name': r_inventory,
            'Stock_Status': r_stock,
            'Months_Left': r_date,
            'Unit_Price': r_price,
            'Specs_Match_%': r_specs_match,
            'Test_Cost': r_test_cost,
            'Total_Price': r_t_price
        })

        # === Generate output file ===
        output_file = f"Final_RFP_Response.{form}"
        if form == "pdf":
            doc = SimpleDocTemplate(output_file, pagesize=letter)
            data = [results.columns.tolist()] + results.values.tolist()
            table = Table(data)
            style = TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
                ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
                ("GRID", (0, 0), (-1, -1), 1, colors.black)
            ])
            table.setStyle(style)
            elements = []
            styles = getSampleStyleSheet()
            elements.append(Paragraph("Final RFP Response Report", styles['Heading1']))
            elements.append(Spacer(1, 12))
            elements.append(table)
            doc.build(elements)
        elif form == "csv":
            results.to_csv(output_file, index=False)
        elif form in ["excel", "xlsx"]:
            results.to_excel(output_file, index=False)
        else:
            return "INVALID FORMAT ENTERED"

        return send_file(output_file, as_attachment=True)

    return render_template("form.html")

if __name__ == '__main__':
    app.run(debug=True)
