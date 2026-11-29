# AquaMatch AI system workflow

```mermaid
flowchart TD
 A[Factory laboratory report] --> B[Validate date, units, sample type and flow]
 B --> C{Factory-specific data verified?}
 C -- No --> D[Flag missing evidence; no confirmed match]
 C -- Yes --> E[Compare with facility acceptance criteria]
 E --> F{Facility limits, technology and capacity verified?}
 F -- No --> D
 F -- Yes --> G[AI-assisted explanation + human technical review]
 G --> H[Treated-water laboratory result]
 H --> I[Compare with buyer's written quality requirements]
 I --> J{Buyer specification met and approved?}
 J -- No --> K[Do not recommend reuse; request further treatment/review]
 J -- Yes --> L[Preliminary reuse option for authorised approval]
```
