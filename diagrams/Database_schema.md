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



Explanation of the database tables 

Column 

Description 

dataset_id 

Unique dataset identification number 

filename 

Name of the dataset file 

source 

Where the dataset came from 

id 

Unique record identification number 

tract_id 

Census tract identification number 

county 

County name 

state 

State name 

year 

Dataset year 

loans_growth 

Small business loan growth percentage 

business_growth 

New business growth percentage 

PK: Primary Key — uniquely identifies a record. 

FK: Foreign Key — connects one table to another. 

Relationship: One dataset can contain multiple economy records (one-to-many relationship). 

 
