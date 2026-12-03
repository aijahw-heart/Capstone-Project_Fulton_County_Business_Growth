# Data Flow Diagram

```mermaid
flowchart TD
    A[Excel Dataset] --> B[Clean Data with Pandas]
    B --> C[SQLite Database]
    B --> D[Google Cloud Storage]
    C --> E[FastAPI]
    E --> F[Streamlit Dashboard]
    F --> G[Charts and Insights]
```