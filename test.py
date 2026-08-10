from app.task import say_hello

print("Normal Function")
say_hello("Admin")          # Direct call

print("----------------")

print("Celery Task")

say_hello.delay("Jenny")


print("Finish Task")
