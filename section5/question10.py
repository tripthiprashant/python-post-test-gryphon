import requests
import json

url="https://jsonplaceholder.typicode.com/users"

try:
  resopne=requests.get(url)

  if resopne.status_code==200:
    users=resopne.json()

    print("user Detail:\n")

    for user in users:
      print("Name :",user["name"])
      print("Email :",user["email"])
      print("Phone :",user["phone"])
      print("------------------------")

    else:
      print("failed ",resopne.status_code)
except requests.exceptions.RequestException as e:
  print("API Error")

finally:
  print("operation complete")