from graph.workflow import app

response=app.invoke({"query":"write python code for fast API"
                     })

print(response)
print("sucessfull")