# Database Schema

```mermaid
erDiagram
    ECONOMY {
        int id PK
        string tract_id
        string county
        string state
        int year
        float loans_growth
        float business_growth
    }
```



The SQLite database currently contains one `economy` table. `id` is its
primary key; each row stores a census tract, county, state, year, and the two
growth measures. The `tract_id` and `year` columns are indexed for lookups.

 
