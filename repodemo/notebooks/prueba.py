#Databricks notebook source

from commons import print_demo

print_demo()

rule_id = dbutils.widgets.get("rule_id")

spark.sql("select 1 as prueba_notebook"). \
    createOrReplaceGlobalTempView(rule_id)
