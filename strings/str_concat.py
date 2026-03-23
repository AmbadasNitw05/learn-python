fname="Ambadas"
lname="Kota"
name=f"{fname} {lname}"
print(f"using f: {name}")
name=fname+","+lname
print(f"Using +: {name}")

print("Avoid + in loop instead use join")
words=["Ambadas", "Kota"]
name=":".join(words)
print(f"using join for list: {name}")