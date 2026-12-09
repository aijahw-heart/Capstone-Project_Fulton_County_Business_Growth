# Data Flow Diagram

```mermaid
flowchart TD
    A[Excel Dataset] --> B[Clean Data with Pandas]
    B --> C[Cleaned CSV]
    C --> D[SQLite Database via seed script]
    C --> E[Optional CSV upload through FastAPI]
    E --> F[Private Google Cloud Storage bucket]
    D --> G[FastAPI]
    G --> H[Streamlit Dashboard]
    H --> I[Charts, filters, ethics summary, and CSV export]
```
