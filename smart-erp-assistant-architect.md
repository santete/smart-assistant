# ARCHITECT.MD: AI-POWERED ERP ECOSYSTEM & SMART ASSISTANT

## 1. Problem Statement (Pain Points)
* **User Disorientation:** Người dùng bị lạc lối, không tìm thấy tính năng cũ trên hệ thống ERP mới.
* **Knowledge Fragmentation:** Tài liệu hướng dẫn (Manual) bị phân tán giữa file PDF, Wiki và kinh nghiệm cá nhân.
* **High Migration Cost:** Chi phí đào tạo lại nhân sự quá lớn; người dùng có xu hướng quay lại dùng tool legacy hoặc Excel.
* **Semantic Gap:** Thuật ngữ giữa hệ thống cũ (Legacy) và mới (ERP) không đồng nhất.

---

## 2. Solution: The AI Knowledge Layer
Giải pháp tập trung vào việc xây dựng một lớp **AI Copilot** dựa trên kiến trúc **RAG (Retrieval-Augmented Generation)**. Hệ thống này không chỉ trả lời câu hỏi mà còn đóng vai trò "người dẫn đường" (Navigator) kết nối quá khứ (Legacy) và hiện tại (ERP).



---

## 3. Technology Stack

### 3.1 AI & Knowledge Base
* **LLM:** GPT-4o hoặc Claude 3.5 Sonnet (Ưu tiên khả năng suy luận logic và xử lý ngôn ngữ tự nhiên Tiếng Việt).
* **Vector Database:** **Qdrant** (Hỗ trợ lọc Metadata phức tạp) hoặc **pgvector** (Nếu muốn tích hợp trực tiếp vào PostgreSQL hiện có).
* **Embedding Model:** `text-embedding-3-small` (OpenAI) hoặc `bge-m3` (Hỗ trợ đa ngôn ngữ cực tốt).
* **Framework:** **LangChain** hoặc **Semantic Kernel** (.NET).

### 3.2 Backend & Orchestration
* **Gateway Service:** **.NET 9 Web API** (Quản lý Authen, Authorization và tích hợp với ERP hiện tại).
* **AI Engine:** **Python (FastAPI)** (Xử lý tác vụ nặng về AI: Chunking, Embedding, Agent Logic).
* **Communication:** **gRPC** để đảm bảo tốc độ phản hồi giữa .NET và Python nhanh nhất.

### 3.3 Frontend Integration
* **UI/UX:** **Angular/React** (Tùy theo techstack ERP hiện tại).
* **Component:** AI Chat Widget (Sidebar) và Tooltip Overlay (Hướng dẫn trực tiếp trên UI).

---

## 4. Vector Database Schema Design

Để AI hiểu được mối quan hệ giữa "Cũ" và "Mới", Schema trong Vector DB (ví dụ Qdrant) được thiết kế như sau:

| Field | Type | Description |
| :--- | :--- | :--- |
| **`id`** | UUID | Định danh duy nhất cho mỗi đoạn tri thức. |
| **`content`** | String | Nội dung hướng dẫn hoặc mô tả tính năng. |
| **`vector`** | Array | Vector 1536-dim (nếu dùng OpenAI). |
| **`metadata.source`** | String | `legacy_docs`, `erp_manual`, `release_note`. |
| **`metadata.legacy_name`** | String | Tên chức năng cũ (Ví dụ: "Sổ cái Fast"). |
| **`metadata.erp_path`** | String | URL hoặc Menu Path trên ERP mới (Ví dụ: `/finance/general-ledger`). |
| **`metadata.category`** | String | `accounting`, `hr`, `warehouse`, `sales`. |
| **`metadata.version`** | String | Version của tài liệu để cập nhật khi ERP update. |

---

## 5. System Workflow

1.  **Ingestion Phase:** * AI quét các file hướng dẫn cũ/mới.
    * Tách nhỏ (Chunking) theo ngữ cảnh.
    * Tạo vector và lưu kèm Metadata mapping.
2.  **Retrieval Phase:** * Người dùng hỏi: *"Làm sao để xuất hóa đơn như bên tool cũ?"*
    * Hệ thống thực hiện **Hybrid Search** (Tìm từ khóa "hóa đơn" + Tìm ý nghĩa "xuất hóa đơn").
3.  **Generation Phase:** * LLM nhận ngữ cảnh: *"Trong tool cũ tính năng là X, trong ERP mới tính năng là Y tại link Z"*.
    * LLM trả lời: *"Chào bạn, tính năng bạn cần hiện nằm ở mục [Kế toán > Hóa đơn]. Bạn nhấn vào đây [Link] để mở nhanh."*

---

## 6. Roadmap triển khai (PoC)

* **Tuần 1:** Cài đặt Qdrant và viết script Python để nạp dữ liệu (Data Ingestion).
* **Tuần 2:** Xây dựng RAG API (FastAPI) thực hiện tìm kiếm ngữ nghĩa.
* **Tuần 3:** Tích hợp Chat Widget vào giao diện ERP hiện tại qua .NET Gateway.
* **Tuần 4:** Đánh giá độ chính xác và tinh chỉnh Prompt (Prompt Engineering).

---

## 7. Security & Compliance
* **Data Privacy:** Dữ liệu nhạy cảm của doanh nghiệp được xử lý qua Azure OpenAI (Private Instance).
* **RBAC Integration:** AI chỉ trả lời những thông tin mà User có quyền truy cập dựa trên Role của ERP.