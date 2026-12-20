# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "0517b67a-2840-4831-bb20-69a608d094fa",
# META       "default_lakehouse_name": "FieldService_TGO",
# META       "default_lakehouse_workspace_id": "d2632795-afe9-4fa9-8900-ecec4b2f7503",
# META       "known_lakehouses": [
# META         {
# META           "id": "0517b67a-2840-4831-bb20-69a608d094fa"
# META         }
# META       ]
# META     },
# META     "warehouse": {
# META       "default_warehouse": "805298ca-62d6-49a2-a193-1be37c659a7c",
# META       "known_warehouses": [
# META         {
# META           "id": "805298ca-62d6-49a2-a193-1be37c659a7c",
# META           "type": "Lakewarehouse"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW Raw_cases
# MAGIC USING csv OPTIONS (path 'Files/Raw/cases.csv', header 'true', inferSchema 'false');
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW Raw_cases_incremental
# MAGIC USING csv OPTIONS (path 'Files/Raw/cases_incremental.csv', header 'true', inferSchema 'false');
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW Raw_cases_incremental_october
# MAGIC USING csv OPTIONS (path 'Files/Raw/cases_incremental_october.csv', header 'true', inferSchema 'false');
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW Raw_cases_incremental_november
# MAGIC USING csv OPTIONS (path 'Files/Raw/cases_incremental_november.csv', header 'true', inferSchema 'false');
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW Raw_machines
# MAGIC USING csv OPTIONS (path 'Files/Raw/machines.csv', header 'true', inferSchema 'false');
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW Raw_technicians
# MAGIC USING csv OPTIONS (path 'Files/Raw/technicians.csv', header 'true', inferSchema 'false');
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW typed_cases AS
# MAGIC SELECT
# MAGIC     CAST(case_id          AS STRING) AS case_id,
# MAGIC     CAST(machine_id       AS STRING) AS machine_id,
# MAGIC     CAST(case_type        AS STRING) AS case_type,
# MAGIC     CAST(created_date     AS DATE)   AS created_date,      
# MAGIC     CAST(sla_hours        AS INT)    AS sla_hours,
# MAGIC     CAST(technician_id    AS STRING) AS technician_id,
# MAGIC     CAST(appointment_date AS DATE)   AS appointment_date,  
# MAGIC     CAST(status           AS STRING) AS status
# MAGIC FROM Raw_cases;
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW typed_cases_incremental AS
# MAGIC SELECT
# MAGIC     CAST(case_id          AS STRING)    AS case_id,
# MAGIC     CAST(machine_id       AS STRING)    AS machine_id,
# MAGIC     CAST(case_type        AS STRING)    AS case_type,
# MAGIC     CAST(created_date     AS DATE)      AS created_date,
# MAGIC     CAST(sla_hours        AS INT)       AS sla_hours,
# MAGIC     CAST(technician_id    AS STRING)    AS technician_id,
# MAGIC     CAST(appointment_date AS DATE)      AS appointment_date,
# MAGIC     CAST(status           AS STRING)    AS status,
# MAGIC     CAST(last_updated     AS TIMESTAMP) AS last_updated
# MAGIC FROM Raw_cases_incremental;
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW typed_cases_incremental_october AS
# MAGIC SELECT
# MAGIC     CAST(case_id          AS STRING) AS case_id,
# MAGIC     CAST(machine_id       AS STRING) AS machine_id,
# MAGIC     CAST(case_type        AS STRING) AS case_type,
# MAGIC     CAST(created_date     AS DATE)   AS created_date,
# MAGIC     CAST(sla_hours        AS INT)    AS sla_hours,
# MAGIC     CAST(technician_id    AS STRING) AS technician_id,
# MAGIC     CAST(appointment_date AS DATE)   AS appointment_date,
# MAGIC     CAST(status           AS STRING) AS status
# MAGIC FROM Raw_cases_incremental_october;
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW typed_cases_incremental_november AS
# MAGIC SELECT * FROM Raw_cases_incremental_november;
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW typed_machines AS
# MAGIC SELECT * FROM Raw_machines;
# MAGIC 
# MAGIC CREATE OR REPLACE TEMPORARY VIEW typed_technicians AS
# MAGIC SELECT * FROM Raw_technicians;
# MAGIC 
# MAGIC CREATE OR REPLACE TABLE machines AS SELECT * FROM typed_machines;
# MAGIC CREATE OR REPLACE TABLE technicians AS SELECT * FROM typed_technicians;
# MAGIC 
# MAGIC CREATE OR REPLACE TABLE cases AS SELECT * FROM typed_cases; 
# MAGIC 
# MAGIC MERGE INTO cases AS t
# MAGIC USING typed_cases_incremental AS s
# MAGIC   ON t.case_id = s.case_id
# MAGIC WHEN MATCHED THEN UPDATE SET
# MAGIC   t.case_id          = s.case_id,
# MAGIC   t.machine_id       = s.machine_id,
# MAGIC   t.case_type        = s.case_type,
# MAGIC   t.created_date     = s.created_date,
# MAGIC   t.sla_hours        = s.sla_hours,
# MAGIC   t.technician_id    = s.technician_id,
# MAGIC   t.appointment_date = s.appointment_date,
# MAGIC   t.status           = s.status
# MAGIC WHEN NOT MATCHED THEN INSERT
# MAGIC   (case_id, machine_id, case_type, created_date, sla_hours, technician_id, appointment_date, status)
# MAGIC VALUES
# MAGIC   (s.case_id, s.machine_id, s.case_type, s.created_date, s.sla_hours, s.technician_id, s.appointment_date, s.status);
# MAGIC 
# MAGIC CREATE OR REPLACE TABLE cases_incremental USING DELTA AS SELECT * FROM typed_cases_incremental;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql   
# MAGIC select * from typed_cases;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
