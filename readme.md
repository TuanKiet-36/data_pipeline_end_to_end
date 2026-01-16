# 🚀 Real-time Data Pipeline & Data Warehouse for E-commerce Platform

This project simulates an **end-to-end Data Pipeline** for an e-commerce platform, including:

- Synthetic OLTP data generation  
- Real-time processing with Kafka (Producers & Consumers)  
- Multi-layer Data Lake architecture  
- ETL/ELT using Apache Spark  
- Pipeline orchestration with Airflow (daily schedule)  
- Loading data into ClickHouse Data Warehouse (Star Schema)  
- Fully containerized using Docker Compose

---
## 1. Fake_orders
- Generates synthetic OLTP-style transaction data.  
- A sample fake order looks like:
```json
{
   "order_id": "...",
   "order_time": "...",
   "user_name": "...",
   "user_phone": "...",
   "products": [...],
   "device": "..."
}
```
## 2. Kafka Streaming Layer
- The kafka_app/ directory contains 3 producers and 7 consumers, each responsible for a specific part of the streaming workflow.
### Producer
#### 1. Send RAW Data producer
- Sends the original event from fake_order.
- Sends to consumer_write_raw_jsonl to write raw/date/raw.jsonl.
- Sends to consumer_transform_data_raw_to_oltp to transform data raw to OLTP .
#### 2. Send Transformed OLTP Data producer
- Sends the transformed OLTP data when consumer_transform_data_raw_to_oltp completely transforms raw to OLTP data.
- Sends to consumer_transform_data_oltp_to_ods to transform data OLTP to ODS.
- Sends to consumer_write_oltp_jsonl to write transformed/OLTP/date/*.jsonl.
- Sends to consumer_load_OLTP to load the OLTP data to OLTP database.
#### 3. Send Transformed ODS Data producer
- Sends the transformed ODS data when consumer_transform_data_oltp_ods completely transform OLTP to ODS data.
- Sends to consumer_write_ods_jsonl to write transformed/ODS/date/*.jsonl.
- Sends to consumer_load_ODS to load the ODS data to ODS database.
### Consumer
#### 1. Write Jsonl Data Raw consumer
- Gets data from "Send RAW Data producer".
- Write file raw/date/raw.jsonl.
#### 2. Transform Raw Data To OLTP Data consumer
- Gets data from "Send RAW Data producer".
- Transforms data Raw to OLTP and then send data by "Send Transformed OLTP Data producer".
#### 3. Load OLTP consumer
- Get data from "Send Transformed OLTP Data producer".
- Load data OLTP to OLTP database.
#### 4. Write Jsonl Data OLTP consumer
- Get data from "Send Transformed OLTP Data producer".
- Write file transformed/OLTP/date/*.jsonl.
#### 5. Transform OLTP Data to ODS Data
- Get data from "Send Transformed OLTP Data producer".
- Transforms data OLTP to ODS and then send data by "Send Transformed ODS Data producer".
#### 6. Load ODS consumer
- Get data from "Send Transformed ODS Data producer".
- Load data ODS to ODS database.
#### 7. Write Jsol Data ODS consumer
- Get data from "Send Transformed ODS Data producer".
- Write file transformed/ODS/date/*.jsonl.

## 3. Data Lake Structure
```text
data/
├── raw/
│     └── YYYY-MM-DD/*.jsonl
│
└── transformed/
      ├── OLTP/YYYY-MM-DD/
      │      ├── users.jsonl
      │      ├── orders.jsonl
      │      └── ordered_products.jsonl
      │
      └── ODS/YYYY-MM-DD/
             ├── fact_orders.jsonl
             ├── fact_ordered_products.jsonl
             ├── dim_users.jsonl
             ├── dim_products.jsonl
             ├── dim_device.jsonl
             └── dim_date.jsonl
```
## 4. OLTP Schema (3NF)
The OLTP layer contains 4 normalized tables:

- products
- users
- orders
- ordered_products

This represents a typical transactional database structure used in real e-commerce systems.


## 5. ODS Schema (Star Schema – Data Warehouse)
### Dimension Tables:

- dim_users
- dim_products
- dim_device
- dim_date

### Fact Tables:
- fact_orders
- fact_ordered_products
This schema is optimized for analytics workloads in ClickHouse.

## 6. Airflow Orchestration (Daily at 0h AM)

### Airflow DAGs:

- load_to_ClickHouse.py

### Daily workflow:

- Retrieve ODS data from the previous day

- Trigger Spark job to load data into ClickHouse


## 7. Spark → ClickHouse Loading
### Apache Spark is used to:
- Read ODS database
- Map schema into DataFrames
- Batch insert data into ClickHouse via JDBC

## 8. Docker Compose Setup
### The project is fully containerized with Docker:
- Kafka + Zookeeper
- Airflow (webserver + scheduler)
- Python ETL container
- OLTP and ODS SQL Database

## 9. Project Outcomes
- Complete real-time + batch data pipeline
- Multi-layer Data Lake (Raw → OLTP → ODS)
- Proper data modeling: 3NF OLTP + Star Schema ODS
- Automated workflow using Airflow
- High-performance analytics on ClickHouse
- End-to-end simulation of a real Data Engineering workflow
- 
## 10. Tech Stack
| Layer          | Technologies      |
|----------------|------------------|
| Streaming      | Apache Kafka     |
| Orchestration  | Apache Airflow   |
| ETL/ELT        | Apache Spark     |
| Data Warehouse | ClickHouse       |
| Programming    | Python, SQL      |
| Infrastructure | Docker Compose   |
| Data Formats   | JSONL            |

## 11. How To Run
- Create your ClickHouse and create schema likes ODS in file ODS/init/init.sql
- Access file /airflow/plugins/config.py and set your JDBC, User, PassWord of ClickHouse
### Fisrt Run:
```text
docker compose -f docker-compose-sql.yaml up -d
```
### Then run
```text
docker compose -f docker-compose.yaml up -d
```



