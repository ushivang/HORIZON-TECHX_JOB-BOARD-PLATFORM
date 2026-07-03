from flask import Flask,render_template,request,redirect
import sqlite3

app=Flask(__name__)

def connect():
    conn=sqlite3.connect("database.db")
    conn.row_factory=sqlite3.Row
    return conn