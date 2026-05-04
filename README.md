# Apache Iceberg + MiniIO Data Lakehouse

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.14+](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/)
[![Spark 3.5.1](https://img.shields.io/badge/Spark-3.5.1-orange.svg)](https://spark.apache.org/)

## Overview

Data lakehouse implementation using **Apache Iceberg** table format on **S3-compatible storage** (MiniIO), powered by **PySpark**. This project demonstrates modern data engineering patterns used by Netflix, Apple, and LinkedIn.

## Features Implemented

_ **ACID Transactions** - Atomic, consistent, isolated operations on object storage
- **Time Travel** - Query data as it existed at any previous snapshot
- **Schema Evolution** - Add, rename, or delete columns without rewriting data
- **S3 Compatibility** - Works with any S3-compatible storage (AWS, MinIO, GCS)
- **Parquet Format** - Columnar storage for efficient analytics

## Technical Stack

| Component | Technology | Version |
|-----------|------------|---------|
| Storage | MiniIO (S3-compatible) | Latest |
| Table Format | Apache Iceberg | 1.5.0 |
| Processing | Apache Spark | 3.5.1 |
| Language | Python | 3.14+ |
| Data Format | Apache Parquet | - |
| OS | Arch Linux | Rolling |

## Quick Start

### Prerequisites
# Java 11 (required for Iceberg)
archlinux-java set java-11-openjdk

# Python dependencies
pip install pyspark==3.5.1 boto3

Made and Tested in Arch Linux
