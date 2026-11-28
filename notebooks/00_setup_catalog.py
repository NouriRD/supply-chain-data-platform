# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS supply_chain;
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS supply_chain.landing;
# MAGIC CREATE SCHEMA IF NOT EXISTS supply_chain.bronze;
# MAGIC CREATE SCHEMA IF NOT EXISTS supply_chain.silver;
# MAGIC CREATE SCHEMA IF NOT EXISTS supply_chain.gold;
# MAGIC
# MAGIC CREATE VOLUME IF NOT EXISTS supply_chain.landing.raw_files;