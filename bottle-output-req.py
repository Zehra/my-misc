import os
import sys
import requests
from bottle import Bottle, run, get, post, request#, response # or route

app = Bottle()

@app.route('')
def basiclist():
  print("GET: Begin")
  print(request.body.readlines())
  print("GET: End")
  #response.content_type = 'text/text; charset=UTF8' 
  return "ok"

@app.route('', method='POST')
def proxylist():
  print("Post: Begin")
  print(request.body.readlines())
  print("Post: End")
  if request.forms:
    print("Form Data: Start")
    for key, value in request.forms.items():
      print(f"  {key}: {value}")
    print("Form Data: End")
  return "OK"

run(app, host='localhost', port=3000)

