# System Architecture

```mermaid
flowchart TD
    A[User] <--> B[Streamlit]
    B <--> C[FastAPI]
    C <--> D[SQLite]
    C --> E[Google Cloud Storage]
    F[GitHub Actions] --> G[Application Testing]
```