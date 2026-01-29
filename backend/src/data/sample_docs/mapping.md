# Mapping: Legacy → ERP System
## Hướng dẫn chuyển đổi từ hệ thống cũ sang ERP mới

| Legacy Feature | Legacy Path | ERP Feature | ERP Path | Module | Status |
|---|---|---|---|---|---|
| Export Invoice | Tools → Accounting → Export Invoice | Sales Invoice Export | `/finance/sales-invoices` → Export | FI | Active |
| Sales Summary Report | Report → Sales → Sales Summary | Revenue Report | `/analytics/sales-dashboard` | SD + Analytics | Active |
| Manual Goods Receipt | Warehouse → Inbound → Manual Entry | Goods Receipt | `/warehouse/goods-receipt` | MM | Active |
| Inventory Report | Warehouse → Reports → Stock Report | Stock Valuation Report | `/warehouse/reports/stock-valuation` | WM | Active |
| Create Payment Voucher | Finance → Payments → Create Voucher | Create Payment | `/finance/accounts-payable/payments` | AP | Active |
| Daily Sales Report | Report → Daily Sales | Sales Dashboard | `/analytics/sales-dashboard` | SD | Active |
| Customer Ledger | Finance → Customers → Ledger | AR Subledger | `/finance/accounts-receivable` | AR | Active |
| Vendor Report | Finance → Vendors → Report | AP Subledger | `/finance/accounts-payable` | AP | Active |

## Key Differences
1. **Navigation:** Hệ thống cũ dùng Menu Trees, ERP mới dùng URL-based paths
2. **Real-time:** ERP cung cấp real-time updates vs. Legacy là batch processing
3. **Workflows:** Hệ thống mới có auto-routing workflows, Legacy là manual
4. **Mobile:** ERP hỗ trợ Mobile App, Legacy là Desktop only
