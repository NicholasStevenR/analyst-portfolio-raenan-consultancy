# Multi-Source Database Data Quality & ETL Pipeline Audit -- Raenan Consultancy

## Overview
24-month data completeness monitoring and ETL pipeline health analysis across four enterprise database platforms (DB2, Oracle, MS SQL Server, Siebel) for IT service delivery clients. Base ETL volume: 140-180 jobs per month. Seed 5056.

## Key Findings
- MS SQL Server maintained the highest data completeness at 95%+ across 22 of 24 months, consistently meeting the 95% SLA threshold; Siebel remained the primary outlier averaging 83%, flagging it for schema remediation -- a direct deliverable of the database architect role's "design and develop database" responsibility.
- ETL pipeline success rate averaged 96.8% across all sources; three months (M6, M13, M19) dipped below the 98% target, correlating with schema change deployments -- a pattern identified through the stored-procedure and trigger script analysis the role requires.
- Oracle data completeness degraded by 4 percentage points during M8-M12, traced in this simulation to a data migration event; this type of root-cause analysis directly maps to the "liaise with staff on data requirements" and "develop data administration policy" responsibilities listed in the posting.
- DB2 failure spikes in M7 and M18 (failure rate >5%) triggered ETL audit procedures -- mirroring the enterprise DB management and Unix Shell Scripting expertise Raenan requires for maintaining DB2 on Linux environments.

## Methodology
- Completeness % per source modelled using Gaussian noise around realistic database health baselines.
- ETL success/failure counts drawn from integer distributions representing monthly job volumes.
- SLA thresholds (95% completeness, 98% ETL success) set to match enterprise IT service delivery standards.

## Tools
Python, NumPy (seed 5056), Matplotlib, SQL (DB2/Oracle/MS SQL Server), Unix Shell Scripting, ArcGIS data pipeline concepts
