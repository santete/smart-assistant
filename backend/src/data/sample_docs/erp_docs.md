# ERP System Documentation
## Tài liệu hệ thống mới - SAP/Oracle ERP

### 1. Xuất hóa đơn (Sales Invoice Export)
**Vị trí:** `/finance/sales-invoices` → Menu: Invoices → Export
**Module:** Financial Management (FI)
**Bước thực hiện:**
1. Đăng nhập vào Finance Module
2. Vào Sales Invoices
3. Chọn các hóa đơn cần xuất
4. Action: Export → Chọn format (PDF, Excel, XML)
5. Nhấn "Generate Report"

**API Endpoint:** POST `/api/invoices/export`

### 2. Báo cáo doanh số (Revenue Report)
**Vị trí:** `/analytics/sales-dashboard` → Reports
**Module:** Sales & Distribution (SD) + Analytics
**Tính năng:**
- Real-time Dashboard với KPI
- Phân tích theo khách hàng, sản phẩm, khu vực
- Xuất dữ liệu: Excel, PDF, PowerPoint
- Filter: Date Range, Region, Product Category

**API Endpoint:** GET `/api/analytics/revenue?start_date=&end_date=`

### 3. Nhập hàng vào kho (Goods Receipt)
**Vị trí:** `/warehouse/goods-receipt` → Create Receipt
**Module:** Materials Management (MM)
**Quy trình (Workflow):**
1. Purchase Order (PO) → Goods Receipt (GR)
2. Scan barcode hoặc nhập SKU
3. Confirm Quality Check
4. Post Receipt → Update Inventory

**Form Fields:** 
- PO Number, Vendor, SKU, Quantity, UOM, Batch, Expiry Date
- Quality Status: OK, Hold, Reject

**API Endpoint:** POST `/api/warehouse/goods-receipt`

### 4. Báo cáo tồn kho (Stock Valuation Report)
**Vị trí:** `/warehouse/reports/stock-valuation`
**Module:** Warehouse Management (WM)
**Chứa:**
- Real-time Stock Level
- Stock Aging Report
- Slow-moving Items
- Valuation Method: FIFO, LIFO, Weighted Average

**Export Options:** Excel, PDF, CSV, Direct to SAP Analytics Cloud

**API Endpoint:** GET `/api/warehouse/stock-report`

### 5. Lập phiếu thanh toán (Create Payment)
**Vị trí:** `/finance/accounts-payable/payments`
**Module:** Accounts Payable (AP)
**Workflow:**
1. Create Payment Request
2. Attach supporting docs (invoices, receipts)
3. Submit for Approval (Auto-routing based on amount)
4. Approve/Reject
5. Process Payment (Bank transfer, Check)

**Payment Methods:** Bank Transfer, Check, Card, Cash
**Approval Rules:** Amount-based routing

**API Endpoint:** POST `/api/payments/create`
