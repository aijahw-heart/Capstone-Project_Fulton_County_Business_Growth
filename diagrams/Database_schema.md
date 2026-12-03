# Database Schema

```mermaid
erDiagram
    DATASETS ||--o{ ECONOMY : contains

    DATASETS {
        int dataset_id PK
        string filename
        string source
    }

    ECONOMY {
        int id PK
        int dataset_id FK
        string tract_id
        string county
        string state
        int year
        float loans_growth
        float business_growth
    }
```